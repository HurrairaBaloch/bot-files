#!/usr/bin/env python3
"""build_reel_v4 — MULTI-FORMAT Reel builder with enforced rotation (user request 2026-09-29).

Why: every v2 Reel looked and sounded the same (near-black BG, small centred card, numbered step bar, 2/3 empty
space, AndrewNeural, one music loop, one SFX set). v4 builds each Reel in one of several genuinely different FORMATS
(layout, background brightness, motion language, typography scale), and rotates format + music bed + SFX set + (voice is FIXED: en-US-AndrewNeural, never rotated)
cover style so NONE of them repeats back to back (pipeline/v4/rotation.py, asserted before rendering).

Formats (pipeline/v4/formats/):  meme (bright BG, 140-260 px words, slam cuts)  ·  ide (full-screen editor, camera
zoom/pan to the bug line, big red/green overlays)  ·  whiteboard (paper, hand-drawn strokes animate the concept)  ·
versus (split screen A/B, "YOU vs SENIOR DEV", quiz buttons)  ·  news (photo-gradient + screenshot/headline card).
No numbered step bar, no progress bar, content fills the frame; frame 0 shows the payoff at giant size.

A Reel = segments of (spoken text, ONE visual element from pipeline/v4/elements.py). Element fields named *_at are
spoken words -> voice-synced reveals (checked ±0.1 s). Template: pipeline/templates/reel_v4_example/.

Kept from v2 (imported, same numbers): edge-tts word timings + silence trimming, beat plan (<= 2.8 s), safe zone
(SAFE_TOP 400 / bottom 1540 / sides 70 / lower-right 940, every text box on every frame), voice-sync check, pacing
check (voice track), caption_seo.txt (5 hashtags), hook.txt / topic_score.txt / sources.txt, QA frames.

    python build.py --plan               voice + timing + beat plan + rotation pick (no files committed)
    python build.py --preview 0,2.5,6    stills -> out/qa/preview_*.png
    python build.py                      full build (commits rotation + font history, logs rotation-log.md)
    python build.py --sample             full render but does NOT touch rotation/font history (demo / QA)
"""
from __future__ import annotations

import json
import math
import os
import shutil
import subprocess
import sys
import wave
from dataclasses import dataclass, field
from multiprocessing import Pool
from pathlib import Path
from typing import Optional

import numpy as np
from PIL import Image

PIPELINE = Path("/workspace/youtube/bytecodemedia_yt/shorts_original/cors-postman-vs-browser/pipeline_local")
sys.path.insert(0, str(PIPELINE))
import build_reel_v2 as V2  # noqa: E402  (shared voice / safe-zone / sync / caption machinery)
from fonts import get_pair, pick_font_pair  # noqa: E402
from v4 import elements as E  # noqa: E402
from v4 import rotation as ROT  # noqa: E402
from v4.formats import REGISTRY  # noqa: E402
from v4.formats.base import Ctx  # noqa: E402

W, H, FPS = V2.W, V2.H, V2.FPS
ASSETS = PIPELINE / "assets"
MIX_SR = V2.MIX_SR
Big, Code, Flow, Versus, Steps, Cta = E.Big, E.Code, E.Flow, E.Versus, E.Steps, E.Cta

SFX_LEVEL_DB = {"cut": -12.0, "pop": -15.0, "stamp": -8.0, "reveal": -12.0, "typing": -16.0, "tick": -16.0,
                "good": -11.0, "bad": -12.0}
SFX_LEAD = {"classic": {"cut": 0.17}, "paper": {"cut": 0.15}, "gameshow": {"cut": 0.12}, "digital": {"cut": 0.02},
            "punchy": {}}
SFX_MIN_GAP = 0.22


# ---------------- spec ----------------
@dataclass
class Segment:
    id: str
    text: str                      # spoken line (segment 1 = the chosen hook's spoken line, word for word)
    visual: object                 # ONE element: Big / Code / Flow / Versus / Steps / Cta
    extra_beats: list = field(default_factory=list)

    @property
    def beats(self):               # word refs -> v2 beat plan + sync check
        out = []
        for ref, _ in self.visual.refs():
            if ref is not None and ref not in out:
                out.append(ref)
        return out + [b for b in self.extra_beats if b not in out]

    @property
    def scene(self):               # v2 compatibility (unused by v4 rendering)
        return None


@dataclass
class CodeCheck:
    """Run the code shown on screen and assert its output (rule: run any code shown)."""
    cmd: list                      # e.g. ["node", "assets/stampede.js"]
    expect: list                   # substrings that must appear in stdout
    source: str = ""               # file whose lines are shown (every Code line must appear in it)


@dataclass
class ReelSpec:
    folder: Path
    title: str
    segments: list
    cover_title: str               # 2-4 words, huge on the cover (grid-readable)
    seo_topic: str
    caption_line1: str
    caption_cta: str
    alt_text: str
    hook: dict
    topic_score: dict
    sources: list
    cover_kicker: str = ""         # tiny line above/below the cover title (optional)
    topic_type: str = "general"    # code | ai_news | vs | backend | mistakes | general
    slot_note: str = ""
    format: Optional[str] = None   # preferred format (must still differ from the previous Reel)
    allowed_formats: Optional[list] = None   # formats this content fits (None = all that fit topic_type)
    voice: Optional[str] = None    # IGNORED: voice is FIXED (en-US-AndrewNeural) for every Reel
    music: Optional[str] = None    # preferred bed (must differ from previous)
    code_checks: list = field(default_factory=list)
    hashtags: list = field(default_factory=list)   # exactly 5 TOPIC-MATCHED tags (calendar); empty = seo_tags picks 5 topic tags
    music_db: float = -23.0
    music_gap_db: float = -19.0
    sfx_db: float = 0.0
    rate: str = "+6%"              # set from the rotation pick
    # v2 compatibility (write_caption / validate_spec / sync_check / resolve_beats read these)
    caption_line2: str = ""
    caption_body: str = ""
    stickers: list = field(default_factory=list)
    dock: object = None
    cover_topic_key: str = ""
    cover_subline: str = ""


# ---------------- validation ----------------
def validate(spec: ReelSpec):
    V2.validate_spec(spec)
    errs = []
    for s in spec.segments:
        if not isinstance(s.visual, E.ELEMENT_TYPES):
            errs.append(f"segment {s.id}: visual must be one of Big/Code/Flow/Versus/Steps/Cta")
    n = len(spec.cover_title.split())
    if not 1 <= n <= 4:
        errs.append(f"cover_title must be 1-4 words (grid-readable), got {n}: {spec.cover_title!r}")
    has_code = any(isinstance(s.visual, E.Code) for s in spec.segments)
    if has_code and not spec.code_checks:
        errs.append("Code on screen but no code_checks: run the snippet and assert its output")
    first = spec.segments[0].visual
    if isinstance(first, (E.Big, E.Cta)) and getattr(first, "text_at", None) is not None:
        errs.append("hook scene: the giant payoff text must be visible on frame 0 (text_at=None)")
    if errs:
        raise SystemExit("SPEC INVALID (v4):\n  " + "\n  ".join(errs))


def write_caption(spec: ReelSpec):
    """Short caption (hook line, CTA, blank, exactly 5 topic-matched hashtags, @bytecodemedia).
    Rule 2026-10-02: no generic #coding/#programming/#tech fillers (seo_tags.validate_hashtags / pick_hashtags)."""
    from seo_tags import seo_for, build_short_caption, HARD_GENERIC
    seo = seo_for(spec.seo_topic, hashtags=spec.hashtags or None)
    tags = seo["hashtags"][:5]
    if len(tags) != 5 or any(t in HARD_GENERIC for t in tags):
        raise SystemExit(f"hashtag problem (need 5 topic-matched, no generic): {tags}")
    text = build_short_caption(spec.seo_topic, line1=spec.caption_line1, cta=spec.caption_cta, seo=seo)
    out = Path(spec.folder) / "out"
    (out / "caption_seo.txt").write_text(text)
    (out / "caption.txt").write_text(text)
    (out / "alt_text.txt").write_text(spec.alt_text.strip() + "\n")
    return tags, seo


def run_code_checks(spec: ReelSpec):
    folder = Path(spec.folder)
    lines = []
    for ck in spec.code_checks:
        r = subprocess.run(ck.cmd, cwd=folder, capture_output=True, text=True, timeout=120)
        out = r.stdout
        miss = [e for e in ck.expect if e not in out]
        lines.append(f"$ {' '.join(ck.cmd)}  (exit {r.returncode})\n{out.strip()}\n")
        if r.returncode != 0 or miss:
            raise SystemExit(f"CODE CHECK FAIL: {ck.cmd} exit={r.returncode} missing={miss}\n{out}\n{r.stderr}")
        if ck.source:
            src = (folder / ck.source).read_text()
            srcl = {ln.strip() for ln in src.splitlines()}
            for s in spec.segments:
                if isinstance(s.visual, E.Code):
                    for ln in s.visual.lines:
                        if ln.strip() and ln.strip() not in srcl and ln.strip() != "...":
                            raise SystemExit(f"CODE CHECK FAIL: line shown in {s.id} is not in {ck.source}: {ln!r}")
    (folder / "out" / "code_check.txt").write_text("\n".join(lines) + ("\nRESULT: PASS\n" if lines else "no code\n"))
    return lines


# ---------------- rotation ----------------
def load_rotation(spec: ReelSpec, sample: bool, dry: bool, force_format: Optional[str]):
    folder = str(Path(spec.folder).relative_to("/workspace/instagram")) if str(spec.folder).startswith(
        "/workspace/instagram") else str(spec.folder)
    rj = Path(spec.folder) / "out" / "rotation.json"
    prev = ROT.previous(exclude_folder=folder)
    if rj.exists() and not sample and not force_format:
        ch = json.loads(rj.read_text())
        ROT.enforce(prev, ch)
        return ch, prev, folder
    ch = ROT.pick(REGISTRY, spec.topic_type, prefer_format=force_format or spec.format,
                  allowed_formats=spec.allowed_formats, prefer_voice=spec.voice, prefer_music=spec.music,
                  exclude_folder=folder, ignore_history=sample)
    if force_format and ch["format"] != force_format:
        raise SystemExit(f"--format {force_format} is the previous Reel's format; rotation forbids it")
    if not dry and not sample:
        rj.parent.mkdir(parents=True, exist_ok=True)
        rj.write_text(json.dumps(ch, indent=1) + "\n")
    return ch, prev, folder


def load_fonts(spec, fmt_id, commit):
    fj = Path(spec.folder) / "out" / "fonts.json"
    if fj.exists():
        d = json.loads(fj.read_text())
        if d.get("format") == fmt_id:
            p = get_pair(d["id"]); p["topic_type"] = d.get("topic_type")
            return p
    pair = pick_font_pair(spec.topic_type, prefer=None, commit=commit, format_id=fmt_id)
    if commit:
        fj.write_text(json.dumps({"id": pair["id"], "label": pair["label"], "topic_type": pair["topic_type"],
                                  "format": fmt_id, "why": pair["why"], "mono": "JetBrains Mono"}, indent=2) + "\n")
    return pair


# ---------------- audio ----------------
def sfx_events(spec, tl, sfx_set):
    ev = []
    for i, seg in enumerate(spec.segments):
        st = tl["segments"][i]["start"]
        if i > 0:
            ev.append((st, "cut", 0.0, f"cut:{seg.id}"))
        for ref, role in seg.visual.refs():
            if ref is None or role is None:
                continue
            w = ref if isinstance(ref, str) else ref[0]
            n = 0 if isinstance(ref, str) else (ref[1] if len(ref) > 1 else 0)
            t = st + V2.word_local(tl, i, w, n)
            ev.append((t, role, 0.0, f"{role}:{seg.id}:{w}"))
    ev.sort()
    out = []
    for e in ev:        # keep cuts/stamps; drop soft pops that collide with another event
        if e[1] in ("pop", "tick") and any(abs(e[0] - o[0]) < SFX_MIN_GAP for o in out):
            continue
        out.append(e)
    return out


def build_mix(spec, tl, choice):
    folder = Path(spec.folder)
    v = V2._load_audio(folder / "audio" / "voice_v2.wav")
    n = len(v)
    mask = V2._speech_mask(v)
    speech = v[mask] if mask.any() else v
    v_rms_db = V2._db(np.sqrt((speech ** 2).mean()))
    v_peak_db = V2._db(np.abs(v).max())
    mixv = v.astype(np.float64).copy()
    rep = {"voice": {"name": choice["voice"], "rate": choice["rate"], "speech_rms_dbfs": round(v_rms_db, 2)},
           "sr": MIX_SR, "assets_license": "CC0 1.0, self-generated (pipeline/assets/LICENSES.md)"}
    mp = ASSETS / "music" / f"{choice['music']}.wav"
    m = V2._load_audio(mp).astype(np.float64)
    m = np.tile(m, int(math.ceil(n / len(m))))[:n]
    m_rms_db = V2._db(np.sqrt((m ** 2).mean()))
    tgt = np.where(mask, spec.music_db, spec.music_gap_db) + v_rms_db - m_rms_db
    g = 10 ** (V2._smooth_gain(tgt) / 20)
    fade = int(0.15 * MIX_SR)
    g[-fade:] *= np.linspace(1, 0, fade)
    bed = m * g
    mixv += bed
    under = bed[mask] if mask.any() else bed
    rep["music"] = {"file": str(mp.relative_to(PIPELINE)),
                    "measured_under_speech_rel_db": round(V2._db(np.sqrt((under ** 2).mean())) - v_rms_db, 2)}
    placed = []
    leads = SFX_LEAD.get(choice["sfx_set"], {})
    for t, role, gdb, why in sfx_events(spec, tl, choice["sfx_set"]):
        p = ASSETS / "sfx_v4" / choice["sfx_set"] / f"{role}.wav"
        x = V2._load_audio(p).astype(np.float64)
        lvl = v_peak_db + SFX_LEVEL_DB.get(role, -14.0) + spec.sfx_db + gdb
        x = x / (np.abs(x).max() or 1) * 10 ** (lvl / 20)
        t_on = max(0.0, t - leads.get(role, 0.0))
        i0 = int(t_on * MIX_SR)
        if i0 >= n:
            continue
        seg = x[:n - i0]
        mixv[i0:i0 + len(seg)] += seg
        placed.append({"t": round(t, 3), "sfx": f"{choice['sfx_set']}/{role}", "level_dbfs": round(lvl, 1), "why": why})
    rep["sfx"] = placed
    pk = float(np.abs(mixv).max())
    if pk > 0.95:
        mixv *= 0.95 / pk
    out = folder / "audio" / "mix_v4.wav"
    with wave.open(str(out), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(MIX_SR)
        wf.writeframes((np.clip(mixv, -1, 1) * 32767).astype("<i2").tobytes())
    (folder / "out" / "audio_mix_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    return rep


# ---------------- rendering ----------------
_G: dict = {}


def render_at(t):
    """(final image, pre-zoom image, text boxes, zoom) at time t."""
    spec, tl, fmt = _G["spec"], _G["tl"], _G["fmt"]
    idx = V2.scene_index(t, tl)
    img = Image.new("RGB", (W, H), fmt.P["bg"])
    if idx is None:                                   # loop tail = hook frame
        idx, lt, tt = 0, 0.0, 0.0
    else:
        st = 0.0 if idx == 0 else tl["segments"][idx]["start"]
        lt, tt = t - st, t
    sg = tl["segments"][idx]
    c = Ctx(img, tt, lt, idx, tl, spec, fmt, spec.segments[idx].visual, dur=sg["end"] - (0 if idx == 0 else sg["start"]))
    fmt.background(c)
    fmt.render(c, spec.segments[idx].visual)
    if idx > 0:
        fmt.scene_in(c)
    fmt.overlay(c)
    raw = img
    z = c.zoom
    if abs(z - 1) > 1e-3:
        cw, ch = W / z, H / z
        x0, y0 = (W - cw) / 2, (H - ch) / 2
        img = img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))
    return img, raw, c.rec, z


def frame_zone(t, rec, z):
    idx = V2.scene_index(t, _G["tl"])
    sid = "tail" if idx is None else _G["spec"].segments[idx].id
    ext = {"top": 9e9, "bottom": -9e9, "left": 9e9, "right": -9e9, "right_lower": -9e9, "head_top": 9e9,
           "head_bottom": -9e9}
    viol = []
    for bb, label, kind, role in rec:
        v, (x0, y0, x1, y1) = V2.zone_violations(bb, role, z)
        ext["top"] = min(ext["top"], y0); ext["bottom"] = max(ext["bottom"], y1)
        ext["left"] = min(ext["left"], x0); ext["right"] = max(ext["right"], x1)
        if y1 > H / 2:
            ext["right_lower"] = max(ext["right_lower"], x1)
        for rule, val, lim in v:
            viol.append({"t": round(t, 3), "scene": sid, "label": label[:60], "kind": kind, "role": role, "rule": rule,
                         "value": val, "limit": lim, "punch_scale": round(z, 4),
                         "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)]})
    return {"n": len(rec), "ext": ext, "viol": viol}


def _render_frame(i):
    t = i / FPS
    img, raw, rec, z = render_at(t)
    fz = frame_zone(t, rec, z)
    sig = raw.convert("L").resize((V2.SIG_W, V2.SIG_H), Image.BILINEAR).tobytes()
    if i in _G["qa_idx"]:
        img.save(_G["qa_dir"] / f"{_G['qa_idx'][i]}.png")
    return img.tobytes(), sig, fz


def render_video(spec, tl, fmt, audio_path):
    out = Path(spec.folder) / "out"
    qa = out / "qa"
    if qa.exists():
        shutil.rmtree(qa)
    qa.mkdir(parents=True)
    n = int(math.ceil(tl["total"] * FPS))
    _G.update(qa_idx=V2.qa_frames(tl, n), qa_dir=qa)
    mp4 = out / "reel.mp4"
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", str(audio_path), "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
           "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart",
           str(mp4)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    change, prev, zones = [0.0], None, []
    with Pool(8) as pool:
        for k, (buf, sig, fz) in enumerate(pool.imap(_render_frame, range(n), chunksize=4)):
            ff.stdin.write(buf)
            zones.append(fz)
            cur = np.frombuffer(sig, dtype=np.uint8).astype(np.int16)
            if prev is not None:
                change.append(float((np.abs(cur - prev) > 12).mean() * 100))
            prev = cur
            if k % 300 == 0:
                print(f"frames {k}/{n}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError("ffmpeg failed")
    return mp4, change, zones


def luma_report(folder):
    qa = Path(folder) / "out" / "qa"
    vals = {}
    for p in sorted(qa.glob("*.png")):
        vals[p.stem] = round(float(np.asarray(Image.open(p).convert("L")).mean()), 1)
    return vals


def main(spec: ReelSpec):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--preview", default=None)
    ap.add_argument("--sample", action="store_true", help="render, but do not commit rotation / font history")
    ap.add_argument("--format", default=None, help="force a format (must differ from the previous Reel)")
    ap.add_argument("--force-tts", action="store_true")
    a = ap.parse_args()
    spec.folder = Path(spec.folder)
    for d in ("assets", "audio", "out"):
        (spec.folder / d).mkdir(parents=True, exist_ok=True)
    validate(spec)
    dry = bool(a.plan or a.preview)
    choice, prev, rel = load_rotation(spec, a.sample, dry, a.format)
    print(f"ROTATION previous: format={prev['format']} voice={prev['voice']} music={prev['music']} "
          f"sfx={prev['sfx_set']} cover={prev['cover_style']}  ({prev.get('source') or prev.get('folder')})")
    print(f"ROTATION chosen:   format={choice['format']} voice={choice['voice']} ({choice['rate']}) "
          f"music={choice['music']} sfx={choice['sfx_set']} cover={choice['cover_style']}")
    V2.VOICE = choice["voice"]
    spec.rate = choice["rate"]
    tl = V2.build_voice(spec, force=a.force_tts)
    beats, worst = V2.resolve_beats(tl, spec)
    print(f"voice_end={tl['voice_end']:.2f}s total={tl['total']:.2f}s first_word={tl['first_word']:.3f}s")
    for s in tl["segments"]:
        print(f"  {s['id']:12s} {s['start']:6.2f} -> {s['end']:6.2f}")
    print(f"planned beats={len(beats)} worst gap={worst[0]:.2f}s at {worst[1]:.2f}s (limit {V2.MAX_BEAT_GAP})")
    if worst[0] > V2.MAX_BEAT_GAP:
        raise SystemExit(f"PLAN FAIL: no beat for {worst[0]:.2f}s from {worst[1]:.2f}s — add a reveal word")
    if tl["first_word"] is not None and tl["first_word"] > 0.2:
        raise SystemExit(f"PLAN FAIL: first word at {tl['first_word']:.3f}s")
    early = []
    for i, seg in enumerate(spec.segments):
        if i == 0:
            continue
        for ref in seg.beats:
            w, nn = (ref, 0) if isinstance(ref, str) else (ref[0], ref[1] if len(ref) > 1 else 0)
            lt = V2.word_local(tl, i, w, nn)
            if lt < 0.40:
                early.append(f"{seg.id}:{w} at +{lt:.2f}s")
    if early:
        raise SystemExit("PLAN FAIL: reveal words < 0.40 s after their scene cut can't be told apart from the cut "
                         "(voice-sync check): " + ", ".join(early) + " — reword the line or key a later word")
    commit = not dry and not a.sample
    pair = load_fonts(spec, choice["format"], commit=commit)
    fmt = REGISTRY[choice["format"]](choice["variant"], pair)
    print(f"format={fmt.id} ({fmt.label}) variant={fmt.variant} fonts={pair['id']} ({pair['label']})")
    _G.update(spec=spec, tl=tl, fmt=fmt)
    if a.plan:
        return
    if a.preview:
        qa = spec.folder / "out" / "qa"
        qa.mkdir(parents=True, exist_ok=True)
        for s in [float(x) for x in a.preview.split(",")]:
            img, _, rec, z = render_at(s)
            img.save(qa / f"preview_{s:06.2f}.png")
            fz = frame_zone(s, rec, z)
            print("preview", s, "safe zone OK" if not fz["viol"] else "SAFE ZONE FAIL:")
            for v in fz["viol"]:
                print(f"   {v['label']!r} {v['rule']} {v['value']} vs {v['limit']} bbox={v['bbox']}")
        return
    run_code_checks(spec)
    mixrep = build_mix(spec, tl, choice)
    print(f"audio: voice {choice['voice']} {choice['rate']} | music {choice['music']} "
          f"({mixrep['music']['measured_under_speech_rel_db']} dB under speech) | {len(mixrep['sfx'])} SFX from "
          f"set '{choice['sfx_set']}'")
    mp4, change, zones = render_video(spec, tl, fmt, spec.folder / "audio" / "mix_v4.wav")
    sync_ok, sync_rep, sync_txt = V2.sync_check(tl, spec, change, spec.folder / "out" / "sync_report.json")
    print(sync_txt)
    zone_ok, zone_rep, zone_txt = V2.safe_zone_summary(zones, spec.folder / "out" / "safe_zone_report.json")
    cover_chk = fmt.cover(spec, spec.folder / "out" / "cover.png", choice["variant"])
    zone_rep["cover"] = cover_chk
    (spec.folder / "out" / "safe_zone_report.json").write_text(json.dumps(zone_rep, indent=1) + "\n")
    print(zone_txt)
    print(f"COVER SAFE ZONE: {cover_chk['result']}  (title width {cover_chk['title_width_frac']:.0%} of frame, "
          f"text y {cover_chk['text_top']}..{cover_chk['text_bottom']}, style {choice['cover_style']})")
    zone_ok = zone_ok and cover_chk["result"] == "PASS"
    tags, _ = write_caption(spec)
    V2.write_meta(spec)
    r = subprocess.run([sys.executable, str(V2.PACING_SCRIPT), str(mp4), "--json",
                        str(spec.folder / "out" / "pacing_report.json"), "--voice",
                        str(spec.folder / "audio" / "voice_v2.wav")], capture_output=True, text=True)
    print(r.stdout)
    pacing_ok = r.returncode == 0
    lum = luma_report(spec.folder)
    rot_out = dict(choice, font_pair=pair["id"], previous={k: prev.get(k) for k in ROT.KEYS})
    (spec.folder / "out" / "rotation_used.json").write_text(json.dumps(rot_out, indent=1) + "\n")
    summary = {"builder": "build_reel_v4", "title": spec.title, "format": fmt.id, "variant": fmt.variant,
               "voice": choice["voice"], "rate": choice["rate"], "music": choice["music"], "sfx_set": choice["sfx_set"],
               "cover_style": choice["cover_style"], "font_pair": pair["id"], "duration": tl["total"],
               "first_word": tl["first_word"], "planned_worst_beat_gap": worst[0], "hashtags": tags,
               "pacing_pass": pacing_ok, "sync_pass": sync_ok, "sync_max_abs_offset_s": sync_rep["max_abs_offset_s"],
               "safe_zone_pass": zone_ok, "cover_check": cover_chk, "mean_luma_qa_frames": lum,
               "sample_only": a.sample, "slot": spec.slot_note}
    (spec.folder / "out" / "build_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print("PACING", "PASS" if pacing_ok else "FAIL")
    print("SYNC", "PASS" if sync_ok else "FAIL")
    print("SAFE ZONE", "PASS" if zone_ok else "FAIL")
    ok = pacing_ok and sync_ok and zone_ok
    if ok and commit:
        ROT.commit(choice, rel, pair["id"], spec.title)
        print(f"ROTATION committed -> v4-rotation.json + rotation-log.md (format={fmt.id})")
    if not ok:
        sys.exit(1)
