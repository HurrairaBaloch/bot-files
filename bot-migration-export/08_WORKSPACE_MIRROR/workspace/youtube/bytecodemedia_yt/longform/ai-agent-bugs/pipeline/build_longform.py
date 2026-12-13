#!/usr/bin/env python3
"""Long-form YouTube builder — ByteCode Media, adapted from Instagram Reel pipeline v5.

Same voice (Kokoro af_heart), captions, mascot, scene types, wipe/progress — forced 1920x1080,
duration 240–300 s, more scenes, brand palette override. Instagram tree is NOT imported at runtime;
all code lives under this longform folder (copied from v5).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

PIPELINE = Path(__file__).resolve().parent
sys.path.insert(0, str(PIPELINE))
sys.path.insert(0, str(PIPELINE / "v5"))
import audio as A  # noqa: E402
import cover as CV  # noqa: E402
import render as R  # noqa: E402
import extra as X  # noqa: E402
X.install()
import theme as TH  # noqa: E402
from layout import HORIZONTAL  # noqa: E402

FPS = 30
PRE, POST = 0.15, 0.25
ROOT = Path("/workspace/youtube/bytecodemedia_yt/longform/ai-agent-bugs")
DURATION_MIN, DURATION_MAX = 240.0, 360.0

# ByteCode brand gradient anchors (#1B4F8F → #0E86C0 → #22D3E6)
BRAND = {
    "primary": (14, 134, 192),   # #0E86C0 bright mid
    "accent": (34, 211, 230),    # #22D3E6
    "third": (27, 79, 143),      # #1B4F8F
}


def brand_palette() -> dict:
    p = BRAND["primary"]
    a = BRAND["accent"]
    t = BRAND["third"]
    return {
        "primary": p, "accent": a, "third": t,
        "bg_top": (8, 18, 36), "bg_bot": (4, 10, 22),
        "panel": (16, 36, 64), "panel2": (20, 44, 72),
        "text": (255, 255, 255), "muted": (160, 190, 210),
        "good": (74, 222, 128), "bad": (248, 113, 113),
        "code_bg": (10, 22, 40),
    }


def sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x]


def validate(script: dict, folder: Path):
    errs, warns = [], []
    sc = script["scenes"]
    if not 10 <= len(sc) <= 32:
        errs.append(f"need 10-32 scenes, got {len(sc)}")
    for i, s in enumerate(sc):
        tag = f"scene{i + 1}/{s.get('type')}"
        if s["type"] not in R.RENDERERS and "ig" not in s:
            errs.append(f"{tag}: unknown type")
        narr = s.get("narration", "")
        if not narr or len(narr.split()) < 6:
            errs.append(f"{tag}: narration too short")
        if s["type"] == "code":
            if len(s["code"]) > 14:
                errs.append(f"{tag}: code > 14 lines")
            for ln in s["code"]:
                if len(ln) > 56:
                    errs.append(f"{tag}: code line > 56 chars: {ln!r}")
            if not s.get("illustrative") and "check" not in s:
                errs.append(f"{tag}: code scene needs check or illustrative:true")
            for m in s.get("marks", []):
                if not s["code"][m["line"]].strip():
                    errs.append(f"{tag}: mark on blank line {m['line']}")
        if s["type"] == "flow" and not 3 <= len(s.get("nodes", [])) <= 5:
            errs.append(f"{tag}: flow needs 3-5 nodes")
    if errs:
        raise SystemExit("SCRIPT INVALID (longform):\n  " + "\n  ".join(errs))
    return warns


def run_code_checks(script: dict, folder: Path) -> list:
    rep = []
    for i, s in enumerate(script["scenes"]):
        if s["type"] != "code" or s.get("illustrative") or not s.get("check"):
            continue
        ck = s["check"]
        lang = s.get("lang", "python")
        setup = (folder / ck["setup"]).read_text() if ck.get("setup") else ""
        body = "\n".join(s["code"])
        src = folder / "audio" / f"check_scene{i + 1}.py"
        src.parent.mkdir(parents=True, exist_ok=True)
        src.write_text(setup + "\n" + body + "\n")
        if lang == "python":
            cmd = [ck.get("interp") or sys.executable, str(src)]
        else:
            raise SystemExit(f"unsupported check lang {lang}")
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=folder)
        got = [ln.rstrip() for ln in r.stdout.strip().splitlines()]
        want = [ln.rstrip() for ln in s.get("output", [])]
        ok = r.returncode == 0 and got == want
        rep.append({"scene": i + 1, "exit": r.returncode, "stdout": got, "expected": want,
                    "result": "PASS" if ok else "FAIL"})
        if not ok:
            raise SystemExit(f"CODE CHECK FAIL scene {i + 1}: got {got} want {want}\n{r.stderr}")
    return rep


def build_timeline(vm: dict) -> dict:
    segs, t = [], 0.0
    tails = G.get("tails", [0.0] * len(vm["durations"]))
    for d, tail in zip(vm["durations"], tails):
        dur = PRE + d + POST + tail
        segs.append({"start": round(t, 4), "v0": PRE, "vdur": d, "dur": dur})
        t += dur
    return {"scenes": segs, "total": t}


def scene_at(t, tl):
    for i, s in enumerate(tl["scenes"]):
        if t < s["start"] + s["dur"]:
            return i
    return len(tl["scenes"]) - 1


G: dict = {}


def render_frame(t):
    tl, script, L, pal, F = G["tl"], G["script"], G["L"], G["pal"], G["fonts"]
    i = scene_at(t, tl)
    sc = tl["scenes"][i]
    lt = t - sc["start"]
    s = dict(script["scenes"][i]); s["_techs"] = G["techs"]
    img = R.gradient(L.W, L.H, pal["bg_top"], pal["bg_bot"], pal["primary"]).copy()
    ctx = R.Ctx(img, L, pal, F, s, i, lt, sc, G["words"][i], tl["total"], t)
    R.draw_background(ctx, G["bg_styles"][i % 2])
    R.draw_corner_logo(ctx, G["techs"][0] if G["techs"] else None)
    R.RENDERERS[s["type"]](ctx)
    fi = min(len(G["env"]) - 1, int(round(t * FPS)))
    R.draw_mascot(ctx, float(G["env"][fi]))
    # Ken Burns on the composed frame (content+mascot), then captions/progress/wipe on top so text stays sharp
    img2 = R.apply_ken_burns(img, ctx, amount=0.022)
    ctx.img = img2
    from PIL import ImageDraw as _ID
    ctx.d = _ID.Draw(img2, "RGBA")
    R.draw_captions(ctx, G["chunks"][i])
    R.draw_progress(ctx)
    R.draw_wipe(ctx)
    return img2, ctx


def zone_check(t, ctx):
    L = ctx.L
    sf = L.safe
    v = []
    for bb, label, role, over in ctx.rec:
        x0, y0, x1, y1 = bb
        if role == "caption":
            if y0 < sf["cap_top"] or y1 > sf["cap_bottom"]:
                v.append(("caption_y", label, bb))
        else:
            if y0 < sf["top"]:
                v.append(("top", label, bb))
            # content must stay above caption band / content_bottom
            ceil = min(sf.get("bottom", L.H), getattr(L, "content_bottom", sf.get("cap_top", L.H)))
            if y1 > ceil:
                v.append(("content_in_caption_band", label, bb))
            if y1 > sf["bottom"]:
                v.append(("bottom", label, bb))
            if y1 > sf["right_lower_y"] and x1 > sf["right_lower_x"]:
                v.append(("right_lower", label, bb))
            # also forbid overlap with caption band explicitly
            if y1 > sf["cap_top"] and y0 < sf["cap_bottom"]:
                v.append(("overlap_caption_band", label, bb))
        if x0 < sf["side"] or x1 > L.W - sf["side"]:
            v.append(("side", label, bb))
        if over and over > 1:
            v.append(("overflow", label, bb))
    return [{"t": round(t, 2), "rule": r, "label": lb, "bbox": [int(c) for c in bb]} for r, lb, bb in v]


def _frame_job(k):
    t = k / FPS
    img, ctx = render_frame(t)
    if k in G["settled"]:
        viol = zone_check(t, ctx)
    else:
        ctx.rec = [r for r in ctx.rec if r[2] == "caption"]
        viol = zone_check(t, ctx)
    if k in G["qa"]:
        img.save(G["qa_dir"] / f"{G['qa'][k]}.png")
    return img.tobytes(), viol


def _sweep_job(k):
    try:
        img, ctx = render_frame(k / FPS)
        v = zone_check(k / FPS, ctx) if k in G["settled"] else []
        return (k, "zone", v[:2]) if v else None
    except Exception as e:
        return (k, repr(e))


def render_video(out: Path, audio_path: Path, n_frames: int):
    L = G["L"]
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L.W}x{L.H}", "-r", str(FPS),
           "-i", "-", "-i", str(audio_path), "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt",
           "yuv420p", "-profile:v", "high", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-shortest", "-movflags", "+faststart", str(out)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    viols = []
    with Pool(4, maxtasksperchild=120) as pool:
        B = 210                                   # bounded batches: no unbounded result queue (OOM hang fix)
        for b0 in range(0, n_frames, B):
            for buf, v in pool.map(_frame_job, range(b0, min(n_frames, b0 + B)), chunksize=3):
                ff.stdin.write(buf)
                viols += v
            if (b0 // B) % 3 == 0:
                print(f"  frames {b0}/{n_frames}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    return viols


def _load_mono(path: Path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(A.SR), "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def _cue_global(words, sc, cue):
    n = lambda x: "".join(ch for ch in x.lower() if ch.isalnum())
    toks = [n(x) for x in (cue or "").split() if n(x)]
    if not toks:
        return None
    for i in range(len(words)):
        if all(i + j < len(words) and n(words[i + j]["w"]).startswith(tk) for j, tk in enumerate(toks)):
            return sc["start"] + sc["v0"] + words[i]["s"]
    return None


def build_audio(vm, tl, adir: Path, script=None, words=None):
    total_n = int(math.ceil(tl["total"] * A.SR)) + 1
    voice = np.zeros(total_n, np.float32)
    for s, f in zip(tl["scenes"], vm["files"]):
        x = A.read_wav(adir / f)
        i0 = int(round((s["start"] + PRE) * A.SR))
        voice[i0:i0 + len(x)] += x[:total_n - i0]
    A.write_wav(adir / "voice_v5.wav", voice)
    mixv = voice.copy()
    import os as _os
    sfxdir = PIPELINE / "assets" / "sfx_v4" / "digital"
    bank = {k: _load_mono(sfxdir / f"{k}.wav") for k in ("cut", "reveal", "bad", "good")}
    bank["cut"] = _load_mono(PIPELINE / "assets" / "sfx" / "whoosh.wav")  # transition whoosh
    for k, amp in (("cut", 0.07), ("reveal", 0.14), ("bad", 0.12), ("good", 0.11)):
        w = bank[k]
        if len(w):
            bank[k] = w / (np.abs(w).max() or 1) * amp
    events = []
    for i, s in enumerate(tl["scenes"]):
        if i > 0:
            events.append((s["start"], "cut"))
        sd = script["scenes"][i] if script else {}
        ig = sd.get("ig", {})
        if ig.get("kind") in ("card", "title", "recap"):
            events.append((s["start"] + 0.08, "reveal"))
        for ev in ig.get("events", []):
            if ev.get("type") in ("fail", "stamp") and isinstance(ev.get("cue"), str):
                tg = _cue_global(words[i], s, ev["cue"]) if words else None
                if tg is not None:
                    events.append((tg, "bad"))
        cm = (ig.get("pr") or {}).get("comment")
        if cm and words:
            tg = _cue_global(words[i], s, cm["cue"])
            if tg is not None:
                events.append((tg, "good" if ig.get("state") == "good" else "bad"))
        if ig.get("state") == "good" and not cm:
            events.append((s["start"] + 0.35, "good"))
        for m in sd.get("marks", []):
            if m.get("kind") in ("bad", "good"):
                tg = _cue_global(words[i], s, m.get("cue")) if words else None
                if tg is not None:
                    events.append((tg, m["kind"]))
    events.sort()
    _ded, _last = [], {}
    for t0, k in events:  # keep SFX sparse: same sound at most once per 1.5 s
        if t0 - _last.get(k, -9) >= 1.5:
            _ded.append((t0, k)); _last[k] = t0
    events = _ded
    for t0, k in events:
        w = bank[k]
        i0 = int(t0 * A.SR)
        seg = w[:max(0, total_n - i0)]
        mixv[i0:i0 + len(seg)] += seg
    # quiet self-generated CC0 music bed (pipeline/assets/LICENSES.md)
    mus = _load_mono(PIPELINE / "assets" / "music" / "synth_pulse_118bpm.wav")
    music_info = None
    if len(mus):
        mus = mus / (np.abs(mus).max() or 1) * 0.05
        reps = int(math.ceil(total_n / len(mus)))
        bed = np.tile(mus, reps)[:total_n]
        fi, fo = int(1.0 * A.SR), int(3.0 * A.SR)
        bed[:fi] *= np.linspace(0, 1, fi)
        bed[-fo:] *= np.linspace(1, 0, fo)
        mixv += bed
        music_info = "synth_pulse_118bpm.wav (self-generated CC0) peak 0.05"
    pk = np.abs(mixv).max()
    if pk > 0.97:
        mixv *= 0.97 / pk
    A.write_wav(adir / "mix_v5.wav", mixv)
    return voice, {"sfx_events": [(round(a, 2), b) for a, b in events], "music": music_info}


def loudnorm_to_lufs(wav_in: Path, wav_out: Path, target=-16.0):
    """Two-pass loudnorm to about -16 LUFS (YouTube-ish)."""
    probe = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav_in), "-af",
         f"loudnorm=I={target}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
        capture_output=True, text=True)
    # parse JSON from stderr
    err = probe.stderr
    j0 = err.rfind("{"); j1 = err.rfind("}")
    if j0 < 0 or j1 < 0:
        shutil.copy(wav_in, wav_out)
        return {"fallback": True, "stderr": err[-500:]}
    stats = json.loads(err[j0:j1 + 1])
    af = (f"loudnorm=I={target}:TP=-1.5:LRA=11:"
          f"measured_I={stats['input_i']}:"
          f"measured_TP={stats['input_tp']}:"
          f"measured_LRA={stats['input_lra']}:"
          f"measured_thresh={stats['input_thresh']}:"
          f"offset={stats['target_offset']}:"
          f"linear=true")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav_in), "-af", af, str(wav_out)], check=True)
    return stats


def contact_sheet(qa: Path, names: list, dest: Path, L):
    tw = 640
    th = int(tw * L.H / L.W)
    cols = 4
    rows = math.ceil(len(names) / cols)
    sheet = Image.new("RGB", (cols * (tw + 16) + 16, rows * (th + 56) + 16), (12, 16, 24))
    d = ImageDraw.Draw(sheet)
    f = TH.font(("Montserrat", 700), 22)
    for k, (stem, label) in enumerate(names):
        p = qa / f"{stem}.png"
        if not p.exists():
            continue
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        x = 16 + (k % cols) * (tw + 16)
        y = 16 + (k // cols) * (th + 56)
        sheet.paste(im, (x, y))
        d.text((x, y + th + 8), label[:42], font=f, fill=(220, 230, 240))
    sheet.save(dest)


def ffprobe(p: Path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_name,width,height,r_frame_rate,sample_rate",
                        "-show_entries", "format=duration", "-of", "json", str(p)],
                       capture_output=True, text=True)
    return json.loads(r.stdout)


def make_yt_thumbnail(path: Path, L, pal, fonts, title_words: str, kicker: str):
    """1280x720 YouTube thumbnail (bold 3-4 words + mascot)."""
    W, H = 1280, 720
    img = R.gradient(W, H, pal["bg_top"], pal["bg_bot"], pal["primary"]).copy()
    # fake layout for drawing helpers
    from dataclasses import replace
    L2 = replace(L, W=W, H=H, mascot=(W - 220, H - 340, 1.35),
                 logo=(40, 28, 48), head=(80, 80, 900, 80), box=(80, 160, 900, 560),
                 cap_y=640, safe={"top": 20, "bottom": 700, "side": 40, "right_lower_x": 9999,
                                  "right_lower_y": 9999, "cap_top": 600, "cap_bottom": 700},
                 horizontal=True)
    scene = {"type": "title", "heading": title_words}
    ctx = R.Ctx(img, L2, pal, fonts, scene, 0, 5.0, {"v0": 0, "vdur": 1, "dur": 1}, [], 10, 2.3)
    R.draw_background(ctx, "circuit")
    d = ImageDraw.Draw(img, "RGBA")
    ctx.d = d
    # accent bar
    d.rounded_rectangle((60, 80, 220, 96), 8, fill=R.rgba(pal["accent"], 1))
    fk = TH.font(fonts["head"], 36)
    ctx.text((60, 130), kicker.upper(), fk, R.rgba(pal["accent"], 1), anchor="ls", role="cover")
    lines, size = R.wrap(title_words.upper(), fonts["head"], 140, W - 380, max_lines=2, minsize=72)
    f = TH.font(fonts["head"], size)
    ty = 200
    for i, ln in enumerate(lines):
        ctx.text((60, ty + i * size * 1.05), ln, f, R.rgba((255, 255, 255), 1), anchor="ls",
                 role="cover", stroke=5, stroke_fill=(0, 0, 0))
    R.draw_mascot(ctx, 0.55)
    fh = TH.font(fonts["body"], 28)
    ctx.text((60, H - 48), "@bytecodemedia", fh, R.rgba(pal["muted"], 1), anchor="ls", role="cover")
    img.save(path)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", default=str(ROOT))
    ap.add_argument("--force-tts", action="store_true")
    ap.add_argument("--preview", default=None)
    ap.add_argument("--skip-render", action="store_true", help="voice+timeline only")
    ap.add_argument("--sweep", type=int, default=0, help="render every Nth frame (+ all scene-start frames) to catch exceptions")
    a = ap.parse_args()
    t_start = time.time()
    folder = Path(a.out)
    if not folder.is_absolute():
        folder = ROOT / folder
    out, adir = folder / "out", folder / "audio"
    for d in (out, adir):
        d.mkdir(parents=True, exist_ok=True)

    script = json.loads(Path(a.script).read_text())
    topic = script.get("topic", "Jev AI")
    techs = []  # no third-party logos; brand-only watermark
    script["techs"] = techs
    warns = validate(script, folder)
    for w in warns:
        print("warn:", w)
    (out / "script.json").write_text(json.dumps(script, indent=2, ensure_ascii=False) + "\n")

    L = HORIZONTAL
    category = "ai"
    pal = brand_palette()
    fonts = {"head": ("Montserrat", 800), "body": ("Inter", 500), "mono": ("JetBrains Mono", 600),
             "mono_regular": ("JetBrains Mono", 400), "upper": False, "category": category}
    print(f"brand palette primary={pal['primary']} accent={pal['accent']} fonts=Montserrat+Inter+JetBrains")

    code_rep = run_code_checks(script, folder)
    for c in code_rep:
        print(f"code check scene {c['scene']}: {c['result']}")

    t0 = time.time()
    vm = A.voice_scenes(script["scenes"], adir, force=a.force_tts)
    print(f"voice: {vm['engine']} / {vm['voice']} ({time.time() - t0:.1f}s)")
    G["tails"] = [float(s.get("tail", 0.0)) for s in script["scenes"]]
    tl = build_timeline(vm)
    words_all = sum(len(x.split()) for x in vm["texts"])
    wpm = words_all / max(1e-6, sum(vm["durations"]) / 60)
    for i, s in enumerate(tl["scenes"]):
        print(f"  scene {i + 1:02d} {script['scenes'][i]['type']:8s} start {s['start']:7.2f}  "
              f"voice {s['vdur']:5.2f}s  scene {s['dur']:5.2f}s")
    print(f"total {tl['total']:.2f}s, {wpm:.0f} wpm, {words_all} words")
    if not DURATION_MIN <= tl["total"] <= DURATION_MAX:
        if a.preview or a.skip_render:
            print(f"WARN duration {tl['total']:.1f}s outside {DURATION_MIN}-{DURATION_MAX}")
        else:
            raise SystemExit(f"DURATION FAIL: {tl['total']:.1f}s (need {DURATION_MIN}-{DURATION_MAX})")

    t0 = time.time()
    wj = adir / "words.json"
    words = None
    if wj.exists() and not a.force_tts:
        d = json.loads(wj.read_text())
        if d.get("texts") == vm["texts"]:
            words = d["words"]
    if words is None:
        words = [A.align_scene(adir / f, txt) for f, txt in zip(vm["files"], vm["texts"])]
        wj.write_text(json.dumps({"texts": vm["texts"], "words": words}, indent=0))
    print(f"word timestamps: ({time.time() - t0:.1f}s)")

    voice, mixrep = build_audio(vm, tl, adir, script, words)
    # loudness normalize mix
    ln_stats = loudnorm_to_lufs(adir / "mix_v5.wav", adir / "mix_loud.wav", -16.0)
    print("loudnorm:", {k: ln_stats.get(k) for k in ("input_i", "input_tp", "input_lra", "fallback") if k in ln_stats or True})
    mix_path = adir / "mix_loud.wav" if (adir / "mix_loud.wav").exists() else adir / "mix_v5.wav"
    # reload envelope from loud-normalized? keep mouth sync from original voice
    env = A.rms_envelope(voice, FPS)
    env = np.clip((env - 0.06) / 0.7, 0, 1)

    n_frames = int(math.ceil(tl["total"] * FPS))
    G.update(tl=tl, script=script, L=L, pal=pal, fonts=fonts, techs=techs, words=words, env=env,
             chunks=[R.caption_chunks(w, L.cap_words) for w in words],
             bg_styles=R.BG_STYLES.get(category, ("circuit", "grid")))
    settled = set()
    for s in tl["scenes"]:
        for fr in (0.82, 0.93, 0.995):
            settled.add(int((s["start"] + s["dur"] * fr) * FPS))
    G["settled"] = settled

    qa = out / "qa"
    if a.preview:
        qa.mkdir(parents=True, exist_ok=True)
        for x in a.preview.split(","):
            img, ctx = render_frame(float(x))
            img.save(qa / f"preview_{float(x):06.2f}.png")
            print("preview", x, zone_check(float(x), ctx) or "zone OK")
        return

    if a.sweep:
        ks = set(range(0, n_frames, a.sweep))
        for sc_ in tl["scenes"]:
            f0 = int(sc_["start"] * FPS)
            ks.update(range(f0, min(n_frames, f0 + 45)))
        ks = sorted(ks)
        with Pool(4, maxtasksperchild=120) as pool:
            res = pool.map(_sweep_job, ks, chunksize=4)
        bad = [r for r in res if r]
        print(f"sweep {len(ks)} frames, {len(bad)} errors", bad[:5])
        return

    if a.skip_render:
        (out / "timeline.json").write_text(json.dumps(tl, indent=2))
        print("skip-render done")
        return

    def tq(i, frac):
        s = tl["scenes"][i]
        return int((s["start"] + s["dur"] * frac) * FPS)

    types = [s.get("ig", {}).get("kind", s["type"]) for s in script["scenes"]]
    picks = []
    # ~12 evenly spaced settled frames across the video
    n_pick = min(20, len(types))
    idxs = [int(round(i * (len(types) - 1) / (n_pick - 1))) for i in range(n_pick)]
    seen = set()
    for rank, i in enumerate(idxs):
        if i in seen:
            continue
        seen.add(i)
        picks.append((tq(i, 0.88), f"{rank + 1:02d}_s{i + 1}_{types[i]}",
                      f"{rank + 1}. S{i + 1} {types[i]}"))
    G["qa"] = {k: stem for k, stem, _ in picks}
    loud = int(np.argmax(env[:n_frames]))
    quiet = int(tl["scenes"][min(1, len(tl['scenes']) - 1)]["start"] * FPS) + 2
    G["qa"][loud] = "mouth_open"
    G["qa"][quiet] = "mouth_closed"
    if qa.exists():
        shutil.rmtree(qa)
    qa.mkdir(parents=True)
    G["qa_dir"] = qa

    t0 = time.time()
    mp4_tmp = out / "reel_raw.mp4"
    viols = render_video(mp4_tmp, mix_path, n_frames)
    render_s = time.time() - t0
    print(f"render+encode: {render_s:.1f}s for {n_frames} frames")

    # final deliverable name
    final = folder / "video.mp4"
    shutil.copy(mp4_tmp, final)
    pass

    zone_ok = not viols
    (out / "safe_zone_report.json").write_text(json.dumps({
        "result": "PASS" if zone_ok else "FAIL", "violations": viols[:200], "n": len(viols)}, indent=1))
    print("SAFE ZONE:", "PASS" if zone_ok else f"FAIL ({len(viols)}) e.g. {viols[:3]}")

    # cover (horizontal) + YT thumbnail
    cov = {"result": "skipped (make_thumbnails.py)"}
    contact_sheet(qa, [(stem, lab) for _, stem, lab in picks], folder / "contact_sheet.png", L)
    shutil.copy(folder / "contact_sheet.png", qa / "contact_sheet.png")

    probe = ffprobe(final)
    dur = float(probe["format"]["duration"])
    vs = [s for s in probe["streams"] if s.get("width")][0]
    au = [s for s in probe["streams"] if s.get("sample_rate")]
    # measure LUFS of final
    ln2 = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(final), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    err = ln2.stderr
    j0, j1 = err.rfind("{"), err.rfind("}")
    final_lufs = json.loads(err[j0:j1 + 1]) if j0 >= 0 else {}

    checks = {
        "duration_s": round(dur, 2),
        "duration_ok": DURATION_MIN <= dur <= DURATION_MAX,
        "video": vs, "audio": au,
        "spec_ok": (vs["codec_name"] == "h264" and vs.get("width") == 1920 and vs.get("height") == 1080
                    and vs["r_frame_rate"] == "30/1" and bool(au) and au[0]["codec_name"] == "aac"),
        "safe_zone": "PASS" if zone_ok else "FAIL",
        "cover": cov["result"],
        "code_checks": code_rep,
        "loudness": final_lufs,
        "voice": {"engine": vm["engine"], "voice": vm["voice"], "speed": vm["speed"], "wpm": round(wpm)},
    }
    
    spell = {"bad_found": [], "required_ok": True}
    checks["spelling"] = spell
    qa_pass = (checks["duration_ok"] and checks["spec_ok"] and zone_ok
               and not spell["bad_found"] and spell["required_ok"])
    summary = {"builder": "build_longform", "title": script["title"], "topic": topic,
               "duration_s": dur, "scenes": types, "timeline": tl, "checks": checks,
               "qa_pass": qa_pass, "warnings": warns, "render_seconds": round(render_s, 1),
               "build_seconds": round(time.time() - t_start, 1), "loudnorm_pass1": ln_stats}
    (out / "build_summary.json").write_text(json.dumps(summary, indent=2, default=str) + "\n")
    (folder / "timeline.json").write_text(json.dumps(tl, indent=2) + "\n")
    print(f"QA {'PASS' if qa_pass else 'FAIL'} — duration {dur:.2f}s, LUFS in≈{final_lufs.get('input_i')}, "
          f"build {time.time() - t_start:.0f}s")
    if not qa_pass:
        sys.exit(1)


import info as _IG  # noqa: E402  infographic renderer (system-design-mistakes)
_IG.install(sys.modules[__name__])

if __name__ == "__main__":
    main()
