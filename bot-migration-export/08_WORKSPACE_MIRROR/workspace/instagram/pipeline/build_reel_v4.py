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

2026-10-06 STYLE MODE (user rule: only 3 Reel styles, all with the Kokoro af_heart female voice):
    python reels/<slug>/build.py --style whiteboard --platform instagram   (hand-drawn doodle explainer, ref: reel-what-happens-when-you-type-a-url)
    python reels/<slug>/build.py --style quiz --platform facebook          (red/green split-screen quiz, ref: reel-401-vs-403)
  --voice kokoro is the DEFAULT for every v4 build: Kokoro-82M af_heart, speed 0.82 (pipeline/v5/audio.py), voice FIRST per
  segment, scene = lead + voice + tail (scene length follows the voice), word times from faster-whisper, 3-word captions in
  the style's look, QA summary (qa_pass) + PREBUILT_READY.md with a PLATFORM line. en-US-AndrewNeural / any male voice is
  never used (--voice edge is only for byte-identical legacy rebuilds and is refused in style mode). See pipeline/STYLES.md.

2026-10-06 VIRAL PLAYBOOK checks (style mode; pipeline/viral_checks.py): spoken hook (segment 1 text) 9-24 words with
"you/your" in the first 6 words · opening on-screen text (hook visual + kicker) uses different words from the spoken hook ·
cover_title + cover_kicker <= 3 words and no word shared with the caption · caption = line 1 main search phrase
(ReelSpec.search_phrase, checked when set), ONE CTA (caption_cta; caption_question only if caption_cta is empty), blank,
exactly 5 hashtags, @bytecodemedia mention · no hype words · <= 2 ALL-CAPS words in caption and in the spoken script.
Run before TTS (full builds stop on FAIL; --plan/--preview only warn) and ANDed into qa_pass (checks.viral).
"""
from __future__ import annotations

import json
import re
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

PIPELINE = Path("/workspace/instagram/pipeline")
sys.path.insert(0, str(PIPELINE))
import build_reel_v2 as V2  # noqa: E402  (shared voice / safe-zone / sync / caption machinery)
from fonts import get_pair, pick_font_pair  # noqa: E402
from v4 import elements as E  # noqa: E402
from v4 import rotation as ROT  # noqa: E402
from v4.formats import REGISTRY  # noqa: E402
from v4.formats.base import Ctx  # noqa: E402
import viral_checks as VC  # noqa: E402  (2026-10-06 viral playbook text checks)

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
    hashtags: list = field(default_factory=list)   # exactly 5 VIRAL-POOL tags (calendar); empty = seo_tags.pick_hashtags from VIRAL_HASHTAG_POOL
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
    # 2026-10-06 style mode
    caption_question: str = ""     # one comment question (caption line 3)
    platform: str = ""             # instagram | facebook (PREBUILT_READY.md PLATFORM line); --platform overrides
    style: str = ""                # whiteboard | quiz (or pass --style)
    # 2026-10-06 viral playbook (viral_checks.py; LATEST OVERRIDE in the docs)
    search_phrase: str = ""        # main search phrase; must appear in caption_line1 (checked when set)
    onscreen_hook: str = ""        # optional: opening on-screen text if it isn't the hook visual's text


# ---------------- validation ----------------
def validate(spec: ReelSpec):
    V2.validate_spec(spec)
    errs = []
    for s in spec.segments:
        if not isinstance(s.visual, E.ELEMENT_TYPES):
            errs.append(f"segment {s.id}: visual must be one of Big/Code/Flow/Versus/Steps/Cta")
    n = len(spec.cover_title.split())
    if not 3 <= n <= 5:
        errs.append(f"cover_title must be 3-5 words naming the topic (no off-topic icons), got {n}: {spec.cover_title!r}")
    # Cover topic icon must match the Reel topic (no off-topic icons)
    if spec.cover_topic_key:
        key = spec.cover_topic_key.lower().strip()
        blob = f"{spec.title} {spec.seo_topic} {spec.search_phrase} {spec.cover_title}".lower()
        # accept if any token of the key appears in topic blob, or key is a known generic
        tokens = [t for t in re.split(r"[^a-z0-9]+", key) if len(t) >= 2]
        if tokens and not any(t in blob for t in tokens):
            errs.append(f"cover_topic_key {spec.cover_topic_key!r} looks off-topic for title/seo {spec.title!r}")
    has_code = any(isinstance(s.visual, E.Code) for s in spec.segments)
    if has_code and not spec.code_checks:
        errs.append("Code on screen but no code_checks: run the snippet and assert its output")
    first = spec.segments[0].visual
    # 2026-10-18 CD hard rule: frame 0 = big topic+problem title card, no fade-in, no dense terminal
    if isinstance(first, E.Code):
        errs.append("hook scene: dense terminal/code opener banned — open on E.Big topic+problem title (e.g. 'JAVA == BUG')")
    if isinstance(first, (E.Big, E.Cta)) and getattr(first, "text_at", None) is not None:
        errs.append("hook scene: the giant payoff text must be visible on frame 0 (text_at=None, no fade-in)")
    if isinstance(first, E.Big):
        try:
            from growth import first_frame_title_ok
            errs += [f"hook scene: {e}" for e in first_frame_title_ok(first.text)]
        except Exception as e:
            errs.append(f"hook scene: first_frame_title_ok failed: {e}")
    elif not isinstance(first, E.Code):
        # Versus/Flow/Steps as opener: require a short onscreen_hook that names topic+problem
        ons = (spec.onscreen_hook or "").strip()
        if not ons:
            errs.append("hook scene: first visual is not E.Big — set onscreen_hook to a 2-8 word topic+problem title, or use E.Big")
        else:
            try:
                from growth import first_frame_title_ok
                errs += [f"hook scene/onscreen_hook: {e}" for e in first_frame_title_ok(ons)]
            except Exception as e:
                errs.append(f"hook scene: first_frame_title_ok failed: {e}")
    if errs:
        raise SystemExit("SPEC INVALID (v4):\n  " + "\n  ".join(errs))


def _caption_cta(spec: ReelSpec) -> str:
    """ONE call to action (viral playbook 2026-10-06): caption_cta (save OR share OR comment). caption_question is legacy:
    used as the (comment) CTA only when caption_cta is empty. Both set = 2 CTAs -> viral check FAIL."""
    cta, q = spec.caption_cta.strip(), spec.caption_question.strip()
    if q and not q.endswith("?"):
        q += "?"
    if cta and q:
        return f"{cta} {q}"
    return q or cta or "Save this for your next interview."


def compose_caption_v7(spec: ReelSpec, record_yt: bool = True):
    """Style-mode caption (viral playbook 2026-10-06 + 2026-10-16 YT deep-dive): search phrase, ONE CTA,
    Full deep dive on YouTube line, 5 viral hashtags, @bytecodemedia."""
    from seo_tags import seo_for, VIRAL_HASHTAG_SET
    seo = seo_for(spec.seo_topic, hashtags=spec.hashtags or None)
    tags = seo["hashtags"][:5]
    if len(tags) != 5 or any(t not in VIRAL_HASHTAG_SET for t in tags) or len(set(tags)) != 5:
        raise SystemExit(f"hashtag problem (need exactly 5 from viral pool): {tags}")
    return tags, VC.compose_caption(
        spec.caption_line1, _caption_cta(spec), tags,
        topic=spec.seo_topic, slug=Path(spec.folder).name, record_yt=record_yt,
    )


def viral_report(spec: ReelSpec, caption: str) -> dict:
    """Cheap viral-playbook text checks (pipeline/viral_checks.py) for a style-mode spec."""
    seg0 = spec.segments[0]
    ons = [spec.onscreen_hook] if spec.onscreen_hook else [" ".join(hook_texts(seg0.visual))]
    kick = getattr(seg0.visual, "kicker", "") or ""
    if kick and not spec.onscreen_hook:
        ons.append(kick)
    # spoken hook = the chosen option's "spoken" line (it may span the first 1-2 segments so the long 9-24-word hook
    # still gets a visual change every beat); fallback = segment 1 text
    try:
        hook_spoken = spec.hook["options"][spec.hook.get("chosen", 0)]["spoken"]
    except (KeyError, IndexError, TypeError):
        hook_spoken = seg0.text
    return VC.run_checks(hook_spoken=hook_spoken, onscreen=ons, spoken_all=" ".join(s_.text for s_ in spec.segments),
                         caption=caption, cover_title=spec.cover_title, cover_kicker=spec.cover_kicker,
                         search_phrase=spec.search_phrase)


def write_caption_v6(spec: ReelSpec):
    """Style-mode caption writer (layout: compose_caption_v7)."""
    tags, text = compose_caption_v7(spec)
    out = Path(spec.folder) / "out"
    (out / "caption_seo.txt").write_text(text)
    (out / "caption.txt").write_text(text)
    (out / "alt_text.txt").write_text(spec.alt_text.strip() + "\n")
    return tags, text


def write_caption(spec: ReelSpec):
    """Short caption (hook line, CTA, blank, exactly 5 viral-pool hashtags, @bytecodemedia).
    Rule 2026-10-11: viral high-reach pool only (seo_tags.validate_hashtags / pick_hashtags)."""
    from seo_tags import seo_for, build_short_caption, VIRAL_HASHTAG_SET
    seo = seo_for(spec.seo_topic, hashtags=spec.hashtags or None)
    tags = seo["hashtags"][:5]
    if len(tags) != 5 or any(t not in VIRAL_HASHTAG_SET for t in tags):
        raise SystemExit(f"hashtag problem (need 5 from viral pool): {tags}")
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


# ---------------- 2026-10-06: Kokoro af_heart voice-first timeline (all 3 styles use this voice) ----------------
KOK_LEAD = 0.15        # s between a scene cut and its first spoken sound (scenes 2+; the hook starts at ~0.03 s)
KOK_TAIL = 0.40        # s after a scene's last word before the next cut  -> scene = lead + voice + tail
HOOK_TAIL = 0.10       # 2026-10-18 48h review: FB Java Reel lost 73%->46% between 3s and 4s, right in the ~0.75s hook->scene-2 silence; keep the hook cut tight
END_HOLD = 0.35        # the CTA stays up this long after the last word ...
LOOP_TAIL = 0.40       # ... then the hook frame returns for the loop (silent tail = END_HOLD + LOOP_TAIL < 0.8 s)
STYLE_FORMAT = {"whiteboard": "whiteboard", "quiz": "versus", "code": "ide"}   # 2026-10-18: code style (user 2026-10-14 strict rule allows quiz/code/diagram)
STYLE_LOOK = {   # pinned to the reference Reels' look (reels/reel-what-happens-when-you-type-a-url, reels/reel-401-vs-403)
    "whiteboard": {"variant": "grid", "font_pair": "marker_board", "music": "marimba_bounce_100bpm", "sfx_set": "paper"},
    "quiz": {"variant": "redteal", "font_pair": "poppins_battle", "music": "quiz_pizzicato_96bpm", "sfx_set": "gameshow"},
    "code": {"variant": "dark", "font_pair": "bricolage_ide", "music": "synth_pulse_118bpm", "sfx_set": "digital"},
}


def _v5_audio():
    if str(PIPELINE / "v5") not in sys.path:
        sys.path.insert(0, str(PIPELINE / "v5"))
    import audio as A  # noqa: E402  (pipeline/v5/audio.py: Kokoro-82M af_heart, faster-whisper alignment)
    return A


def build_voice_kokoro(spec: ReelSpec, force=False):
    """Voice FIRST, one Kokoro af_heart clip per segment; the timeline follows the voice. Returns a v2-compatible
    timeline dict (segments[start, end, voice_start, voice_end, words[[t0, t1, word]]], voice_end, total, first_word)."""
    A = _v5_audio()
    folder = Path(spec.folder)
    adir = folder / "audio"
    adir.mkdir(parents=True, exist_ok=True)
    texts = [A.spoken(s.text) for s in spec.segments]
    meta_p = adir / "kokoro_meta.json"
    meta = {}
    if meta_p.exists() and not force:
        meta = json.loads(meta_p.read_text())
    ok = (meta.get("texts") == texts and meta.get("voice") == A.VOICE and meta.get("speed") == A.SPEED
          and all((adir / f).exists() for f in meta.get("files", [])) and meta.get("words"))
    if ok and any(w.get("fallback") for ws in meta["words"] for w in ws):     # re-time words, keep the audio
        meta["words"] = [A.align_scene(adir / f, t) for f, t in zip(meta["files"], texts)]
        meta_p.write_text(json.dumps(meta, indent=0))
    if not ok:
        try:
            A.ensure_kokoro_files()
            A._kokoro()
        except Exception as e:  # never fall back to a male / edge voice in style mode
            raise SystemExit(f"KOKORO UNAVAILABLE ({e}) — style builds must use af_heart; fix pipeline/v5/assets/kokoro")
        files, words = [], []
        for i, (seg, t) in enumerate(zip(spec.segments, texts)):
            x = A.trim(A.synth_kokoro(t))
            x = x / (np.abs(x).max() or 1) * 0.89
            f = f"kseg_{i:02d}_{seg.id}.wav"
            A.write_wav(adir / f, x)
            files.append(f)
        for f, t in zip(files, texts):
            words.append(A.align_scene(adir / f, t))
        meta = {"engine": "kokoro-onnx (Kokoro-82M v1.0)", "voice": A.VOICE, "speed": A.SPEED, "texts": texts,
                "files": files, "words": words}
        meta_p.write_text(json.dumps(meta, indent=0))
    clips = [A.read_wav(adir / f) for f in meta["files"]]
    segs, t = [], 0.0
    n = len(spec.segments)
    import tech_spelling as _TS  # 2026-10-21: auto-fix brand/tech spelling in kinetic captions before render
    for i, (seg, x, ws) in enumerate(zip(spec.segments, clips, meta["words"])):
        ws = _TS.correct_words(ws)
        start = t
        v0 = start + (0.0 if i == 0 else KOK_LEAD)
        vend = v0 + len(x) / A.SR
        segs.append({"id": seg.id, "start": round(start, 4), "voice_start": round(v0, 4), "voice_end": round(vend, 4),
                     "words": [[round(v0 + w["s"], 4), round(v0 + w["e"], 4), w["w"]] for w in ws],
                     "voice_s": round(len(x) / A.SR, 3)})
        t = vend + ((HOOK_TAIL if i == 0 else KOK_TAIL) if i < n - 1 else END_HOLD)
    content_end = t
    for i, s_ in enumerate(segs):
        s_["end"] = segs[i + 1]["start"] if i + 1 < n else round(content_end, 4)
    total = content_end + LOOP_TAIL
    audio = np.zeros(int(math.ceil(total * A.SR)) + 1, dtype=np.float32)
    for s_, x in zip(segs, clips):
        i0 = int(round(s_["voice_start"] * A.SR))
        audio[i0:i0 + len(x)] += x[:len(audio) - i0]
    with wave.open(str(adir / "voice_v2.wav"), "wb") as wf:      # name kept: build_mix / pacing_check read it
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(A.SR)
        wf.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
    tl = {"segments": segs, "voice_end": round(content_end, 4), "total": round(total, 4), "tail": LOOP_TAIL,
          "first_word": segs[0]["words"][0][0] if segs[0]["words"] else None, "fps": FPS,
          "engine": meta["engine"], "voice": meta["voice"], "speed": meta["speed"],
          "timing": {"lead_s": KOK_LEAD, "tail_s": KOK_TAIL, "end_hold_s": END_HOLD, "loop_tail_s": LOOP_TAIL}}
    (adir / "timeline.json").write_text(json.dumps(tl, indent=1))
    (folder / "script.txt").write_text("\n".join(s_.text for s_ in spec.segments) + "\n")
    return tl


# ---------------- 2026-10-06: 3-word captions in the style's own look ----------------
def caption_chunks(words, n=3):
    chunks, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == n or w[2][-1:] in ".?!":
            chunks.append(cur); cur = []
    if cur:
        chunks.append(cur)
    return chunks


def draw_captions(c, t, idx):
    """Current 3-word chunk of segment idx at global time t; the spoken word is highlighted (synced to whisper times)."""
    import v4.formats.base as B
    seg = _G["tl"]["segments"][idx]
    chunks = _G["cap_chunks"][idx]
    cur = None
    for k, ch in enumerate(chunks):
        st = ch[0][0] - 0.06
        en = chunks[k + 1][0][0] - 0.06 if k + 1 < len(chunks) else min(ch[-1][1] + 0.45, seg["end"])
        if st <= t < en:
            cur = ch
            break
    if cur is None:
        return
    hi = 0
    for i, w in enumerate(cur):
        if w[0] <= t + 0.02:
            hi = i
    style = _G["style"]
    quiz = style in ("quiz", "code")   # code (ide dark bg): white stroked captions
    words = [w[2].strip(",;:.!\"") for w in cur]
    if quiz:
        words = [w.upper() for w in words]
    maxw, size = 800, (74 if quiz else 70)
    weight = 900 if quiz else 700
    while True:
        f = c.F(size, weight)
        sp = c.draw.textlength(" ", font=f)
        widths = [c.draw.textlength(w, font=f) for w in words]
        total = sum(widths) + sp * (len(words) - 1)
        if total <= maxw or size <= 40:
            break
        size -= 4
    asc = c.tw("Hg", f)[2]
    hh = asc[3] - asc[1]
    y = (B.CAP_TOP + B.CAP_BOTTOM) / 2 - hh / 2 - asc[1]
    x = 505 - total / 2
    P = c.P
    prev_role = c.role
    c.role = "caption"
    for i, w in enumerate(words):
        if quiz:
            col = P["accent"] if i == hi else (255, 255, 255)
            c.draw.text((x, y), w, font=f, fill=col, stroke_width=7, stroke_fill=(18, 18, 24))
        else:
            if i == hi:   # yellow highlighter swipe behind the spoken word, ink turns marker-blue
                c.draw.rectangle([x - 8, y + asc[1] + hh * 0.18, x + widths[i] + 8, y + asc[1] + hh + 10],
                                 fill=(255, 226, 70))
            col = (28, 78, 200) if i == hi else (32, 32, 38)
            c.draw.text((x, y), w, font=f, fill=col)
        x += widths[i] + sp
    c.role = prev_role


def hook_texts(el):
    """On-screen hook lines that must be readable by t = 1.0 s."""
    if isinstance(el, (E.Big, E.Cta)):
        return [ln.strip() for ln in el.text.split("\n") if ln.strip()]
    if isinstance(el, E.Versus):
        return [el.question] if el.question else [el.a]
    if isinstance(el, E.Code):
        return [el.lines[0]]
    if isinstance(el, E.Steps):
        return [el.title or el.items[0]]
    if isinstance(el, E.Flow):
        return [el.nodes[0]]
    return []



def first_frame_meta(spec: ReelSpec) -> dict:
    """Metadata for growth.first_frame_check / evidence pack (CD rule 2026-10-18)."""
    el = spec.segments[0].visual
    if isinstance(el, E.Big):
        return {
            "text": el.text.replace("\n", " ").strip(),
            "text_raw": el.text,
            "kicker": el.kicker or "",
            "sub": el.sub or "",
            "sub_at": getattr(el, "sub_at", None),
            "text_at": el.text_at,
            "kind": "big",
            "no_fade": el.text_at is None,
            "dense_terminal": False,
        }
    if isinstance(el, E.Code):
        return {"text": "", "kind": "code", "dense_terminal": True, "text_at": None, "no_fade": False}
    ons = (spec.onscreen_hook or "").strip()
    return {
        "text": ons or " ".join(hook_texts(el)),
        "text_at": None,
        "kind": type(el).__name__.lower(),
        "no_fade": True,
        "dense_terminal": False,
    }

def contact_sheet(qa: Path, dest: Path, max_n=9):
    names = sorted(p.stem for p in qa.glob("*.png") if p.stem not in ("contact_sheet",))
    pick = [n for n in names if n == "frame0" or n.endswith("_b_mid") or n.endswith("_c_end")]
    if len(pick) > max_n:
        keep = ["frame0"] + [n for n in pick if n.endswith("_c_end")]
        pick = keep[:max_n]
    tw, th = 300, 533
    cols = 3
    rows = math.ceil(len(pick) / cols)
    from PIL import ImageDraw
    sheet = Image.new("RGB", (cols * (tw + 16) + 16, rows * (th + 50) + 16), (18, 18, 22))
    d = ImageDraw.Draw(sheet)
    for k, n in enumerate(pick):
        im = Image.open(qa / f"{n}.png").convert("RGB").resize((tw, th), Image.LANCZOS)
        x, y = 16 + (k % cols) * (tw + 16), 16 + (k // cols) * (th + 50)
        sheet.paste(im, (x, y))
        d.text((x, y + th + 10), n, fill=(235, 235, 235))
    sheet.save(dest)
    return pick


def ffprobe(p: Path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,sample_rate",
                        "-show_entries", "format=duration", "-of", "json", str(p)], capture_output=True, text=True)
    return json.loads(r.stdout)


# ---------------- rendering ----------------
_G: dict = {}


def render_at(t):
    """(final image, pre-zoom image, text boxes, zoom) at time t."""
    spec, tl, fmt = _G["spec"], _G["tl"], _G["fmt"]
    idx = V2.scene_index(t, tl)
    real_idx = idx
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
    if _G.get("captions") and real_idx is not None:
        draw_captions(c, t, real_idx)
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
    import v4.formats.base as B
    for bb, label, kind, role in rec:
        v, (x0, y0, x1, y1) = V2.zone_violations(bb, role, z)
        if _G.get("captions") and role != "caption" and not label.startswith("@bytecodemedia") \
                and y1 > B.CAP_TOP - 6 and y0 < B.CAP_BOTTOM:
            v.append(("caption_band_overlap", round(y1, 1), B.CAP_TOP - 6))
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


def _last_style_from_rotation_log(exclude_folder: str = "") -> str:
    """Most recent style=... from rotation-log.md (CD 2026-10-18: no whiteboard twice in a row)."""
    try:
        lines = ROT.ROTATION_LOG.read_text().splitlines()
    except Exception:
        return ""
    ex = (exclude_folder or "").rstrip("/")
    for line in reversed(lines):
        if "style=" not in line:
            continue
        if ex and f"`{ex}`" in line:
            continue
        m = re.search(r"\bstyle=([\w-]+)", line)
        if m:
            return m.group(1)
    return ""


def _style_choice(spec, style, folder_rel):
    """Style mode: the style fixes the format + reference look; voice is ALWAYS Kokoro af_heart. The old v4
    format/music/SFX/cover back-to-back rotation is replaced by the 3-style rotation (calendar-v2-progress.json
    style_rotation). CD 2026-10-18: never whiteboard twice in a row (enforced via rotation-log.md)."""
    look = STYLE_LOOK[style]
    fmt_id = STYLE_FORMAT[style]
    prev = ROT.previous(exclude_folder=folder_rel)
    last_style = _last_style_from_rotation_log(folder_rel)
    if style == "whiteboard" and last_style == "whiteboard":
        raise SystemExit(
            f"STYLE ROTATION FAIL: previous Reel was whiteboard (rotation-log.md) — cannot run whiteboard twice "
            f"in a row. Use --style quiz (or robot/infographic). last_style={last_style!r} folder={folder_rel}"
        )
    choice = {"format": fmt_id, "style": style, "voice": "af_heart", "rate": "kokoro speed 0.82",
              "music": look["music"], "sfx_set": look["sfx_set"], "cover_style": f"{fmt_id}_{look['variant']}",
              "variant": look["variant"], "previous_style": last_style}
    return choice, prev


def _log_style_build(folder_rel, spec, style, platform, dur):
    from datetime import datetime
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    line = (f"- style build {now} PKT `{folder_rel}` ({spec.title}): style={style} voice=af_heart(kokoro 0.82) "
            f"platform={platform or '-'} duration={dur:.1f}s\n")
    with ROT.ROTATION_LOG.open("a") as f:
        f.write(line)


def _prebuilt_md(spec, style, platform, summary, cap_text):
    ck = summary["checks"]
    rel = str(spec.folder).replace("/workspace/instagram/", "")
    ok = summary["qa_pass"]
    plat = {"instagram": "Instagram only", "facebook": "Facebook only"}.get(platform, platform or "UNSET")
    return f"""# PREBUILT READY — {Path(spec.folder).name}

**PLATFORM:** {plat}
**Slot:** {spec.slot_note or '-'}
**Status:** {'BUILD PASS' if ok else 'BUILD FAIL'} — not published
**Style:** {style} (`pipeline/build_reel_v4.py --style {style}`, see `pipeline/STYLES.md`)
**Topic:** {spec.title}

| Field | Value |
|---|---|
| voice | {ck['voice']['engine']} `{ck['voice']['voice']}` (speed {ck['voice']['speed']}) |
| duration | **{ck['duration_s']:.2f} s** ({len(spec.segments)} segments, voice-first: lead {KOK_LEAD}s + voice + tail {KOK_TAIL}s) |
| video | {ck['video'].get('width')}x{ck['video'].get('height')} {ck['video'].get('codec_name')} {ck['video'].get('r_frame_rate')} + {ck['audio'][0]['codec_name'] if ck['audio'] else '-'} |
| look | format {summary['format']} / {summary['variant']} · fonts {summary['font_pair']} · music {summary['music']} · sfx {summary['sfx_set']} |

## QA (qa_pass = {str(ok).lower()})
- duration 20-60 s: **{'PASS' if ck['duration_ok'] else 'FAIL'}** · H.264/AAC/30 fps: **{'PASS' if ck['spec_ok'] else 'FAIL'}**
- safe zone (+ caption band): **{ck['safe_zone']}** · cover exists + 4:5 crop: **{'PASS' if ck['cover_ok'] else 'FAIL'}**
- voice is af_heart: **{'PASS' if ck['voice_ok'] else 'FAIL'}** · hook text visible by 1.0 s: **{'PASS' if ck['hook_visible_by_1s'] else 'FAIL'}** ({', '.join(ck['hook_texts'])})
- word-synced reveals: **{ck['sync']}** (max |offset| {ck['sync_max_abs_offset_s']} s) · code checks: {ck['code_checks']}
- viral playbook text checks: **{'PASS' if ck.get('viral_ok') else 'FAIL'}** ({VC.summary_line(ck['viral']) if ck.get('viral') else '-'}){''.join(chr(10) + '  - ' + f_ for f_ in ck.get('viral', {}).get('fails', []))}
- legacy pacing_check (info only): {ck['legacy_pacing_check']}
- contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
{cap_text.rstrip()}
```

## Artifacts
- `{rel}/out/reel.mp4`
- `{rel}/out/cover.png`
- `{rel}/out/caption_seo.txt`
- `{rel}/out/alt_text.txt`
- `{rel}/build.py`
"""


def main(spec: ReelSpec):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--preview", default=None)
    ap.add_argument("--sample", action="store_true", help="render, but do not commit rotation / font history")
    ap.add_argument("--format", default=None, help="legacy: force a format (must differ from the previous Reel)")
    ap.add_argument("--style", default=None, choices=sorted(STYLE_FORMAT), help="2026-10-06 style mode")
    ap.add_argument("--voice", default="kokoro", choices=["kokoro", "edge"],
                    help="kokoro = af_heart (default, required for new Reels); edge = legacy rebuilds only")
    ap.add_argument("--platform", default=None, choices=["instagram", "facebook"])
    ap.add_argument("--no-captions", action="store_true", help="style mode: omit the 3-word captions")
    ap.add_argument("--force-tts", action="store_true")
    a = ap.parse_args()
    t_start = __import__("time").time()
    spec.folder = Path(spec.folder)
    for d in ("assets", "audio", "out"):
        (spec.folder / d).mkdir(parents=True, exist_ok=True)
    style = a.style or spec.style or None
    platform = a.platform or spec.platform or ""
    if style and a.voice != "kokoro":
        raise SystemExit("style mode always uses the Kokoro af_heart voice (--voice edge is legacy only)")
    if style and not (spec.caption_cta or spec.caption_question):
        raise SystemExit("style mode: set caption_cta (ONE call to action: save OR share OR comment)")
    validate(spec)
    if style:   # C4 variety gate (Creative Director 2026-10-16): no stock phrases, <=30% trigram overlap vs last 5 scripts
        from growth import script_variety
        var = script_variety("\n".join(s_.text for s_ in spec.segments), exclude=Path(spec.folder).name)
        print("C4 VARIETY:", var, flush=True)
        if not var["ok"]:
            raise SystemExit(f"C4 VARIETY FAIL: reword the script {var}")
    dry = bool(a.plan or a.preview)
    if style and len(spec.hook.get("options", [])) != 5:
        raise SystemExit("style mode: hook needs exactly 5 options (viral playbook: write 5 hooks, keep the best)")
    if style:   # viral playbook text checks (2026-10-06) BEFORE the slow TTS/render
        _, cap_pre = compose_caption_v7(spec, record_yt=False)
        vr0 = viral_report(spec, cap_pre)
        print(f"VIRAL CHECKS: {'PASS' if vr0['ok'] else 'FAIL'}  {VC.summary_line(vr0)}")
        for f_ in vr0["fails"]:
            print("   -", f_)
        if not vr0["ok"] and not dry:
            raise SystemExit("VIRAL CHECK FAIL (VIRAL_PLAYBOOK rules, LATEST OVERRIDE 2026-10-06): fix the hook / "
                             "on-screen text / cover / caption above, then rebuild")
    folder_rel = str(spec.folder.relative_to("/workspace/instagram")) if str(spec.folder).startswith(
        "/workspace/instagram") else str(spec.folder)
    if style:
        choice, prev = _style_choice(spec, style, folder_rel)
        print(f"STYLE {style}: format={choice['format']}/{choice['variant']} music={choice['music']} "
              f"sfx={choice['sfx_set']} voice=af_heart (Kokoro, speed 0.82) platform={platform or '-'}")
    else:
        choice, prev, folder_rel = load_rotation(spec, a.sample, dry, a.format)
        print(f"ROTATION previous: format={prev['format']} music={prev['music']} sfx={prev['sfx_set']} "
              f"cover={prev['cover_style']}  ({prev.get('source') or prev.get('folder')})")
    if a.voice == "kokoro":
        tl = build_voice_kokoro(spec, force=a.force_tts)
        choice = dict(choice, voice="af_heart", rate="kokoro speed 0.82")
    else:
        V2.VOICE = choice["voice"]
        spec.rate = choice["rate"]
        tl = V2.build_voice(spec, force=a.force_tts)
    print(f"voice: {tl.get('engine', 'edge-tts')} / {tl.get('voice', choice['voice'])}")
    beats, worst = V2.resolve_beats(tl, spec)
    print(f"voice_end={tl['voice_end']:.2f}s total={tl['total']:.2f}s first_word={tl['first_word']:.3f}s")
    for s in tl["segments"]:
        print(f"  {s['id']:12s} {s['start']:6.2f} -> {s['end']:6.2f}  (voice {s.get('voice_s', 0):.2f}s)")
    print(f"planned beats={len(beats)} worst gap={worst[0]:.2f}s at {worst[1]:.2f}s (limit {V2.MAX_BEAT_GAP})")
    fails = []
    if worst[0] > V2.MAX_BEAT_GAP:
        fails.append(f"no beat for {worst[0]:.2f}s from {worst[1]:.2f}s — add a reveal word")
    if tl["first_word"] is not None and tl["first_word"] > 0.2:
        fails.append(f"first word at {tl['first_word']:.3f}s")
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
        fails.append("reveal words < 0.40 s after their scene cut can't be told apart from the cut: "
                     + ", ".join(early) + " — reword the line or key a later word")
    if not 20 <= tl["total"] <= 60:
        fails.append(f"duration {tl['total']:.1f}s outside 20-60 s — lengthen/shorten the narration (never 15-20 s)")
    if fails:
        msg = "PLAN FAIL: " + " | ".join(fails)
        if dry:
            print("WARN (plan/preview only) " + msg)
        else:
            raise SystemExit(msg)
    commit = not dry and not a.sample
    if style:
        from fonts import get_pair
        pair = get_pair(STYLE_LOOK[style]["font_pair"])
        (spec.folder / "out" / "fonts.json").write_text(json.dumps({"id": pair["id"], "label": pair["label"],
                                                                    "format": choice["format"], "style": style}, indent=2) + "\n")
    else:
        pair = load_fonts(spec, choice["format"], commit=commit)
    fmt = REGISTRY[choice["format"]](choice["variant"], pair)
    print(f"format={fmt.id} ({fmt.label}) variant={fmt.variant} fonts={pair['id']} ({pair['label']})")
    captions = bool(style) and not a.no_captions
    import v4.formats.base as B
    B.CAPTIONS = captions
    if captions:
        B.CONTENT_BOTTOM = B.CAP_TOP - 15
        B.BOTTOM = B.CAP_TOP - 15
    _G.update(spec=spec, tl=tl, fmt=fmt, captions=captions, style=style,
              cap_chunks=[caption_chunks(s["words"]) for s in tl["segments"]])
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
    code_lines = run_code_checks(spec)
    mixrep = build_mix(spec, tl, choice)
    print(f"audio: voice {choice['voice']} | music {choice['music']} "
          f"({mixrep['music']['measured_under_speech_rel_db']} dB under speech) | {len(mixrep['sfx'])} SFX from "
          f"set '{choice['sfx_set']}'")
    mp4, change, zones = render_video(spec, tl, fmt, spec.folder / "audio" / "mix_v4.wav")
    from final_audio import final_loudnorm  # CD fix 2026-10-16: -14 LUFS / TP<=-1
    final_ln = final_loudnorm(mp4)
    if not final_ln["ok"]:
        raise SystemExit(f"FINAL LOUDNORM FAIL {final_ln}")
    sync_ok, sync_rep, sync_txt = V2.sync_check(tl, spec, change, spec.folder / "out" / "sync_report.json")
    print(sync_txt)
    zone_ok, zone_rep, zone_txt = V2.safe_zone_summary(zones, spec.folder / "out" / "safe_zone_report.json")
    cover_chk = fmt.cover(spec, spec.folder / "out" / "cover.png", choice["variant"])
    zone_rep["cover"] = cover_chk
    (spec.folder / "out" / "safe_zone_report.json").write_text(json.dumps(zone_rep, indent=1) + "\n")
    print(zone_txt)
    print(f"COVER SAFE ZONE: {cover_chk['result']}  (title width {cover_chk['title_width_frac']:.0%} of frame)")
    if style or spec.caption_question:
        tags, cap_text = write_caption_v6(spec)
    else:
        tags, _ = write_caption(spec)
        cap_text = (spec.folder / "out" / "caption_seo.txt").read_text()
    V2.write_meta(spec)
    r = subprocess.run([sys.executable, str(V2.PACING_SCRIPT), str(mp4), "--json",
                        str(spec.folder / "out" / "pacing_report.json"), "--voice",
                        str(spec.folder / "audio" / "voice_v2.wav")], capture_output=True, text=True)
    pacing_ok = r.returncode == 0
    # hook visible by 1.0 s: every hook line must be drawn (fully) on the frame at t = 1.0 s
    _, _, rec1, _ = render_at(1.0)
    labels1 = [lb for _, lb, _, role in rec1 if role != "caption"]
    hooks = hook_texts(spec.segments[0].visual)
    hook_ok = bool(hooks) and all(any(h == lb or h in lb for lb in labels1) for h in hooks)
    qa_dir = spec.folder / "out" / "qa"
    picked = contact_sheet(qa_dir, qa_dir / "contact_sheet.png")
    probe = ffprobe(mp4)
    dur = float(probe["format"]["duration"])
    vs = [s_ for s_ in probe["streams"] if s_.get("width")][0]
    au = [s_ for s_ in probe["streams"] if s_.get("sample_rate")]
    voice_ok = tl.get("voice") == "af_heart"
    cover_ok = (spec.folder / "out" / "cover.png").exists() and cover_chk["result"] == "PASS"
    checks = {
        "duration_s": round(dur, 2), "duration_ok": 20 <= dur <= 60, "video": vs, "audio": au,
        "spec_ok": vs["codec_name"] == "h264" and vs["r_frame_rate"] == "30/1" and bool(au) and au[0]["codec_name"] == "aac",
        "safe_zone": "PASS" if zone_ok else "FAIL", "cover_ok": cover_ok, "cover_check": cover_chk,
        "voice": {"engine": tl.get("engine", "edge-tts"), "voice": tl.get("voice", choice["voice"]),
                  "speed": tl.get("speed")},
        "voice_ok": voice_ok, "hook_visible_by_1s": hook_ok, "hook_texts": hooks,
        "sync": "PASS" if sync_ok else "FAIL", "sync_max_abs_offset_s": sync_rep["max_abs_offset_s"],
        "captions": captions, "code_checks": "PASS" if code_lines else "no code shown",
        "legacy_pacing_check": "PASS" if pacing_ok else "FAIL (info only; see out/pacing_report.json)",
        "hashtags": tags,
    }
    qa_pass = all([checks["duration_ok"], checks["spec_ok"], zone_ok, cover_ok, voice_ok, hook_ok, sync_ok])
    if style:          # viral playbook text checks (2026-10-06) gate style builds
        vr = viral_report(spec, cap_text)
        checks["viral"] = vr
        checks["viral_ok"] = vr["ok"]
        qa_pass = qa_pass and vr["ok"]
    if not style:      # legacy builds keep their old gate
        qa_pass = qa_pass and pacing_ok
    lum = luma_report(spec.folder)
    rot_out = dict(choice, font_pair=pair["id"], previous={k: prev.get(k) for k in ROT.KEYS})
    (spec.folder / "out" / "rotation_used.json").write_text(json.dumps(rot_out, indent=1) + "\n")
    # 2026-10-18 CD: first-frame topic+problem title card gate
    ff_meta = first_frame_meta(spec)
    try:
        from growth import first_frame_check as _ffc
        # Write meta first so the check can read it
        _tmp_sum = {"first_frame": ff_meta}
        (spec.folder / "out" / "build_summary.json").write_text(__import__("json").dumps(_tmp_sum, indent=2) + "\n")
        _ff = _ffc(str(mp4))
    except Exception as _e:
        _ff = {"fails": [f"first_frame_check error: {_e}"], "warns": [], "first_frame_ok": False}
    checks["first_frame"] = {**ff_meta, "fails": _ff.get("fails", []), "warns": _ff.get("warns", []),
                             "ok": _ff.get("first_frame_ok", False)}
    checks["first_frame_ok"] = bool(_ff.get("first_frame_ok"))
    if style:
        qa_pass = qa_pass and checks["first_frame_ok"]

    summary = {"builder": "build_reel_v4", "style": style, "platform": platform, "title": spec.title,
               "format": fmt.id, "variant": fmt.variant, "voice": checks["voice"], "music": choice["music"],
               "sfx_set": choice["sfx_set"], "cover_style": choice["cover_style"], "font_pair": pair["id"],
               "duration": round(dur, 2), "timeline": {k: tl[k] for k in ("voice_end", "total", "first_word")},
               "segments": [{k: s_[k] for k in ("id", "start", "end") if k in s_} | {"voice_s": s_.get("voice_s")}
                            for s_ in tl["segments"]],
               "planned_worst_beat_gap": worst[0], "hashtags": tags, "pacing_pass": pacing_ok, "sync_pass": sync_ok,
               "safe_zone_pass": zone_ok, "mean_luma_qa_frames": lum, "contact_sheet_frames": picked,
               "first_frame": ff_meta, "checks": checks, "qa_pass": qa_pass, "sample_only": a.sample, "slot": spec.slot_note,
               "build_seconds": round(__import__("time").time() - t_start, 1)}
    (spec.folder / "out" / "build_summary.json").write_text(json.dumps(summary, indent=2, default=str) + "\n")
    for k in ("duration_ok", "spec_ok", "voice_ok", "hook_visible_by_1s", "cover_ok", "viral_ok", "first_frame_ok"):
        if k in checks:
            print(f"QA {k}: {'PASS' if checks[k] else 'FAIL'}")
    for f_ in checks.get("viral", {}).get("fails", []):
        print("   viral -", f_)
    print("QA safe_zone:", checks["safe_zone"], "| sync:", checks["sync"], "| legacy pacing:", checks["legacy_pacing_check"])
    print(f"QA {'PASS' if qa_pass else 'FAIL'} (qa_pass={qa_pass}) duration {dur:.2f}s")
    if style:
        md = _prebuilt_md(spec, style, platform, summary, cap_text)
        out = spec.folder / "out"
        for old in ("PREBUILT_READY.md", "BUILD_FAILED.md"):
            if (out / old).exists():
                (out / old).unlink()
        (out / ("PREBUILT_READY.md" if qa_pass else "BUILD_FAILED.md")).write_text(md)
        if qa_pass and commit:
            _log_style_build(folder_rel, spec, style, platform, dur)
    elif qa_pass and commit:
        ROT.commit(choice, folder_rel, pair["id"], spec.title)
        print(f"ROTATION committed -> v4-rotation.json + rotation-log.md (format={fmt.id})")
    if not qa_pass:
        sys.exit(1)
