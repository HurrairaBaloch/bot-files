#!/usr/bin/env python3
"""build_reel_infographic — @bytecodemedia INFOGRAPHIC Reel style, 9:16 (1080x1920). User rule 2026-10-09 20:18 PKT
(via the ByteCode YouTube agent): ALL new IG/FB Reels use this style until Waqas changes it (temporarily replaces the
whiteboard / quiz / robot rotation).

    /workspace/.venv-ig/bin/python pipeline/build_reel_infographic.py --script reels/<slug>/script.json \
        --out reels/<slug> --platform instagram|facebook [--plan | --preview 0.5,1.0,12] [--sample] [--force-tts]

Look: animated tech infographic / architecture diagram. Dark navy gradient, gradient headline, numbered point cards,
glowing self-drawn vector icons (users, server, db, cache, lb, queue, ...; NEVER vendor logos) that pop in on their
spoken word, dashed glowing arrows with flowing data packets, the WRONG design first in red (melt / overload / down:
flames, red X, 503 stamp) then the FIX in green, colored callout pills with leader lines, kinetic 3-word captions with the
active word in a gradient pill, cheat-sheet recap card at the end.
Renderer: pipeline/infographic/info_v.py (COPIED + adapted from the ByteCode YouTube long video
/workspace/youtube/bytecodemedia_yt/longform/system-design-mistakes/pipeline/v5/info.py; the original is never edited).
Script spec + template: pipeline/infographic/SPEC.md, pipeline/templates/style_infographic_example/script.json.

Unchanged rules: Kokoro af_heart speed 0.82, voice FIRST per scene (pipeline/v5/audio.py) + faster-whisper word times;
1-s hook naming a concrete mistake/bug/interview question; 30-60 s; safe zone + caption band; custom cover.png (<= 3 words);
caption_seo.txt (search phrase line 1, ONE CTA, exactly 5 hashtags, @bytecodemedia); viral checks
(pipeline/viral_checks.py) BEFORE the TTS (a full build stops on FAIL); any shown code is RUN and its output asserted;
PREBUILT_READY.md with a PLATFORM line; build_summary.json with qa_pass AND checks.viral_ok.
Extra infographic QA: every cue phrase must be found in the spoken words of its scene (sync), no beat gap > 3.2 s,
at least one WRONG (state bad + a fail/stamp event) diagram BEFORE a FIX (state good) diagram, last scene = recap.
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
sys.path.insert(0, str(PIPELINE / "infographic"))
import audio as A  # noqa: E402
import render as R  # noqa: E402
import viral_checks as VC  # noqa: E402
import build_reel_v5 as V5B  # noqa: E402  (caption composer, contact sheet, ffprobe: shared with the robot style)
import info_v as IV  # noqa: E402
from layout import VERTICAL  # noqa: E402

FPS = 30
PRE, POST = 0.20, 0.50          # voice-first: scene = 0.20 s + voice + 0.50 s (constant motion, tight cuts)
ROOT = Path("/workspace/instagram")
BEAT_MAX = 3.2                  # max seconds without a new visual beat (cue reveal / scene cut)
CONTENT_BOTTOM = 1330           # non-caption content must end above the caption band (cap_top 1340)
CUE_KEYS = ("cue", "burst", "stop", "cut", "until", "t0", "from", "out_cue")
FAIL_STYLES = ("melt", "overload", "down")
G: dict = {}
# ByteCode brand palette (Ctx needs one; the infographic renderer uses its own navy/neon colors in info_v.py)
PAL = {"primary": (14, 134, 192), "accent": (34, 211, 230), "third": (27, 79, 143), "bg_top": (10, 15, 34),
       "bg_bot": (4, 7, 18), "text": (255, 255, 255), "muted": (148, 163, 196), "good": (74, 222, 128), "bad": (248, 81, 73)}


def sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x]


# ---------------- script validation ----------------
def expand_edges(script: dict):
    """v2: edge "b": [..] or flow_type fanout -> one edge per target."""
    for s in script.get("scenes", []):
        ig = s.get("ig") or {}
        out = []
        for e in ig.get("edges", []):
            if isinstance(e.get("b"), list):
                for b in e["b"]:
                    e2 = dict(e, b=b)
                    if e2.get("flow_type") == "fanout":
                        e2["flow_type"] = "request"
                    out.append(e2)
            else:
                out.append(e)
        if "edges" in ig:
            ig["edges"] = out


ICON_NAMES = set(re.findall(r'kind == "(\w+)"', (PIPELINE / "infographic" / "info_v.py").read_text()))


def validate(script: dict):
    expand_edges(script)
    errs, warns = [], []
    sc = script.get("scenes", [])
    if not 4 <= len(sc) <= 8:
        errs.append(f"need 4-8 scenes, got {len(sc)}")
    seen_bad = seen_good_after_bad = False
    for i, s in enumerate(sc):
        ig = s.get("ig") or {}
        tag = f"scene {i + 1} ({ig.get('kind')})"
        if ig.get("kind") not in IV.SCENES:
            errs.append(f"{tag}: ig.kind must be one of {sorted(IV.SCENES)}")
            continue
        n = s.get("narration", "")
        ns = len(sentences(n))
        if not 1 <= ns <= 4:
            errs.append(f"{tag}: narration must be 1-4 sentences, got {ns}")
        if A.EMOJI.search(n) or re.search(r"[*_`#\[\]]", n):
            errs.append(f"{tag}: no emojis/markdown in narration")
        if re.search(r"\d", n):
            warns.append(f"{tag}: digits in narration (write numbers as spoken words)")
        head = ig.get("head", "")
        if len(head.split()) > 8:
            errs.append(f"{tag}: head > 8 words: {head!r}")
        if ig["kind"] == "diagram":
            ids = [nd["id"] for nd in ig.get("nodes", [])]
            if len(set(ids)) != len(ids):
                errs.append(f"{tag}: duplicate node ids")
            if not 2 <= len(ids) <= 7:
                errs.append(f"{tag}: diagram needs 2-7 nodes (few elements on screen), got {len(ids)}")
            for nd in ig.get("nodes", []):
                if not (("x" in nd and "y" in nd) or "pos" in nd):
                    errs.append(f"{tag}: node {nd['id']} needs x,y or pos [col,row]")
                for k_ in ("icon", "label", "col"):
                    if k_ not in nd:
                        errs.append(f"{tag}: node {nd['id']} missing {k_}")
                if ICON_NAMES and nd.get("icon") not in ICON_NAMES:
                    errs.append(f"{tag}: unknown icon {nd.get('icon')!r}")
            for e in ig.get("edges", []):
                if e.get("a") not in ids or e.get("b") not in ids:
                    errs.append(f"{tag}: edge {e} refers to an unknown node")
            for ev in ig.get("events", []):
                for k_ in ("node",):
                    if k_ in ev and ev[k_] not in ids:
                        errs.append(f"{tag}: event {ev['type']} refers to unknown node {ev[k_]}")
                for nid in ev.get("nodes", []):
                    if nid not in ids:
                        errs.append(f"{tag}: event {ev['type']} refers to unknown node {nid}")
                if ev["type"] == "callout" and len(ev.get("text", "").split()) > 6:
                    errs.append(f"{tag}: callout > 6 words: {ev['text']!r}")
                if ev["type"] == "code":
                    if len(ev.get("lines", [])) > 6:
                        errs.append(f"{tag}: code card > 6 lines")
                    for ln in ev.get("lines", []):
                        if len(ln) > 40:
                            errs.append(f"{tag}: code line > 40 chars: {ln!r}")
                    if "check" not in ev and not ev.get("illustrative"):
                        errs.append(f"{tag}: code event needs a 'check' (code is run and its output asserted)")
            fails = [ev for ev in ig.get("events", []) if ev["type"] in ("fail", "stamp")]
            if ig.get("state") == "bad" and fails:
                seen_bad = True
            if ig.get("state") == "good" and seen_bad:
                seen_good_after_bad = True
    if sc and (sc[-1].get("ig") or {}).get("kind") != "recap":
        errs.append("last scene must be the cheat-sheet recap (ig.kind recap)")
    elif sc and not 2 <= len(sc[-1]["ig"].get("items", [])) <= 4:
        errs.append("recap needs 2-4 items")
    # 2026-10-18 CD: first scene head = big topic+problem title (visible from frame 0, no fade-in)
    if sc:
        ig0 = sc[0].get("ig") or {}
        head0 = (ig0.get("head") or script.get("onscreen_hook") or "").strip()
        # ban dense terminal as scene-1 kind
        if ig0.get("kind") in ("terminal", "code") or ig0.get("dense_terminal"):
            errs.append("scene 1: dense terminal opener banned — open with a big topic+problem head (e.g. '= NULL FINDS 0 ROWS')")
        # head must not use a delayed reveal for the title itself
        if ig0.get("head_at") not in (None, "", 0, 0.0):
            errs.append("scene 1: head must be visible on frame 0 (head_at unset / no fade-in)")
        try:
            from growth import first_frame_title_ok
            errs += [f"scene 1 head: {e}" for e in first_frame_title_ok(head0)]
        except Exception as e:
            errs.append(f"scene 1 head: first_frame_title_ok failed: {e}")
    if not seen_bad:
        errs.append("need a WRONG design first: a diagram with state 'bad' and a fail/stamp event")
    if not seen_good_after_bad:
        errs.append("need the FIX after the wrong design: a diagram with state 'good' after the bad one")
    tags = script.get("caption", {}).get("hashtags", [])
    if len(tags) != 5:
        errs.append(f"caption.hashtags must be exactly 5 viral-pool tags, got {len(tags)}")
    if script.get("techs"):
        warns.append("techs ignored: the infographic style uses no vendor logos")
    if errs:
        raise SystemExit("SCRIPT INVALID (infographic):\n  " + "\n  ".join(errs))
    return warns


def code_events(script):
    for i, s in enumerate(script["scenes"]):
        for j, ev in enumerate(s["ig"].get("events", [])):
            if ev["type"] == "code":
                yield i, j, ev


def run_code_checks(script: dict, folder: Path) -> list:
    """Run every shown code card (hidden setup + the exact lines shown) and assert stdout == the shown output."""
    rep = []
    for i, j, ev in code_events(script):
        ck = ev.get("check")
        if not ck:
            continue
        lang = ck.get("lang", "python")
        setup = (folder / ck["setup"]).read_text() if ck.get("setup") else ""
        body = "\n".join(ck.get("lines") or ev["lines"])
        ext = {"python": "py", "javascript": "js", "js": "js", "sql": "sql", "bash": "sh"}.get(lang, lang)
        src = folder / "audio" / f"check_scene{i + 1}_{j}.{ext}"
        src.parent.mkdir(parents=True, exist_ok=True)
        src.write_text(setup + "\n" + body + "\n")
        cmd = {"python": [sys.executable, str(src)], "javascript": ["node", str(src)], "js": ["node", str(src)],
               "sql": ["sqlite3", ":memory:", f".read {src}"], "bash": ["bash", str(src)]}.get(lang) or ck["cmd"]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=folder)
        got = [ln.rstrip() for ln in r.stdout.strip().splitlines()]
        want = [ln.rstrip() for ln in (ck.get("expect") or ev.get("output", []))]
        ok = r.returncode == 0 and got == want
        rep.append({"scene": i + 1, "cmd": " ".join(map(str, cmd)), "exit": r.returncode, "stdout": got,
                    "expected": want, "result": "PASS" if ok else "FAIL"})
        if not ok:
            raise SystemExit(f"CODE CHECK FAIL scene {i + 1}: exit {r.returncode}\n got {got}\n want {want}\n{r.stderr}")
    return rep


# ---------------- timeline + cue sync ----------------
def build_timeline(vm: dict) -> dict:
    segs, t = [], 0.0
    for d in vm["durations"]:
        dur = PRE + d + POST
        segs.append({"start": round(t, 4), "v0": PRE, "vdur": d, "dur": dur})
        t += dur
    return {"scenes": segs, "total": t}


def scene_at(t, tl):
    for i, s in enumerate(tl["scenes"]):
        if t < s["start"] + s["dur"]:
            return i
    return len(tl["scenes"]) - 1


def _n(x):
    return "".join(ch for ch in x.lower() if ch.isalnum())


def find_cue(words, phrase):
    toks = [_n(x) for x in phrase.split() if _n(x)]
    for i in range(len(words)):
        if all(i + j < len(words) and _n(words[i + j]["w"]).startswith(tk) for j, tk in enumerate(toks)):
            return words[i]["s"]
    return None


def cue_phrases(ig: dict):
    """Every spoken cue phrase used in one scene spec (strings only; numbers are narration fractions)."""
    out = []

    def add(v):
        if isinstance(v, str) and v.strip():
            out.append(v)

    def walk(o):
        if isinstance(o, dict):
            for k_, v in o.items():
                if k_ in CUE_KEYS:
                    add(v)
                elif k_ == "ramp" and isinstance(v, list):
                    for x in v:
                        add(x)
                elif k_ == "cues" and isinstance(v, list):
                    for x in v:
                        add(x)
                elif k_ in ("seq", "steps") and isinstance(v, list):
                    for x in v:
                        if isinstance(x, list) and x:
                            add(x[0])
                elif isinstance(v, (dict, list)):
                    walk(v)
        elif isinstance(o, list):
            for x in o:
                walk(x)
    walk(ig)
    return out


def sync_report(script, words, tl):
    missing, beats = [], []
    for i, s in enumerate(script["scenes"]):
        sc = tl["scenes"][i]
        times = [sc["start"]]
        for ph in cue_phrases(s["ig"]):
            t_ = find_cue(words[i], ph)
            if t_ is None:
                missing.append({"scene": i + 1, "cue": ph})
            else:
                times.append(sc["start"] + sc["v0"] + t_)
        if s["ig"]["kind"] in ("card", "recap", "panels"):        # built-in staggered reveals
            n_items = len(s["ig"].get("items", [])) or 3
            times += [sc["start"] + sc["v0"] + sc["vdur"] * f for f in np.linspace(0.05, 0.8, n_items)]
        beats += times
    last = tl["scenes"][-1]
    beats = sorted(set(round(b, 2) for b in beats)) + [round(last["start"] + last["v0"] + last["vdur"], 2)]   # end of voice
    gaps = [(round(b - a, 2), a) for a, b in zip(beats, beats[1:])]
    worst = max(gaps) if gaps else (0, 0)
    fallback = [i + 1 for i, w in enumerate(words) if any(x.get("fallback") for x in w)]
    return {"missing_cues": missing, "max_beat_gap_s": worst[0], "max_gap_at_s": worst[1],
            "beat_ok": worst[0] <= BEAT_MAX, "align_fallback_scenes": fallback,
            "ok": not missing and not fallback and worst[0] <= BEAT_MAX}


# ---------------- frames ----------------
def render_frame(t):
    return IV.render(sys.modules[__name__], t)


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
            if y1 > CONTENT_BOTTOM:
                v.append(("caption_band_overlap", label, bb))
            if y1 > sf["right_lower_y"] and x1 > sf["right_lower_x"]:
                v.append(("right_lower", label, bb))
        if x0 < sf["side"] - 1 or x1 > L.W - sf["side"] + 1:
            v.append(("side", label, bb))
    return [{"t": round(t, 2), "rule": r, "label": lb, "bbox": [int(c) for c in bb]} for r, lb, bb in v]


def _frame_job(k):
    t = k / FPS
    img, ctx = render_frame(t)
    if k not in G["settled"]:
        ctx.rec = [r for r in ctx.rec if r[2] == "caption"]
    viol = zone_check(t, ctx)
    if k in G["qa"]:
        img.save(G["qa_dir"] / f"{G['qa'][k]}.png")
    return img.tobytes(), viol


def render_video(out: Path, audio_path: Path, n_frames: int):
    L = G["L"]
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L.W}x{L.H}", "-r", str(FPS),
           "-i", "-", "-i", str(audio_path), "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt",
           "yuv420p", "-profile:v", "high", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-shortest", "-movflags", "+faststart", str(out)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    viols = []
    with Pool(6, maxtasksperchild=150) as pool:
        B = 180                                   # bounded batches (no unbounded result queue)
        for b0 in range(0, n_frames, B):
            for buf, v in pool.map(_frame_job, range(b0, min(n_frames, b0 + B)), chunksize=3):
                ff.stdin.write(buf)
                viols += v
            print(f"  frames {min(n_frames, b0 + B)}/{n_frames}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    return viols


# ---------------- audio: voice + digital SFX (cut / reveal / bad / good) + quiet self-made music bed ----------------
def _load_mono(path: Path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(A.SR), "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def build_audio(vm, tl, adir: Path, script, words):
    total_n = int(math.ceil(tl["total"] * A.SR)) + 1
    voice = np.zeros(total_n, np.float32)
    for s, f in zip(tl["scenes"], vm["files"]):
        x = A.read_wav(adir / f)
        i0 = int(round((s["start"] + PRE) * A.SR))
        voice[i0:i0 + len(x)] += x[:total_n - i0]
    A.write_wav(adir / "voice_v5.wav", voice)
    # v2 sound design (pipeline/infographic/sfx, SPEC.md "Sound design"); rebuilt 2026-10-12
    sfxdir = PIPELINE / "infographic" / "sfx"
    amps = {"whoosh": .16, "pop": .12, "tick": .07, "glitch": .2, "crash": .2, "stamp": .2, "alarm": .14, "riser": .12, "chime": .17}
    bank = {}
    for k, amp in amps.items():
        w = _load_mono(sfxdir / f"{k}.wav")
        bank[k] = w / (np.abs(w).max() or 1) * amp if len(w) else w
    events = []
    for i, s in enumerate(tl["scenes"]):
        sc = script["scenes"][i]; ig = sc["ig"]
        base = s["start"] + s["v0"]
        def at(cue):
            if isinstance(cue, str):
                t_ = find_cue(words[i], cue)
                return None if t_ is None else base + t_
            if isinstance(cue, (int, float)):
                return s["start"] + s["dur"] * float(cue)
            return None
        if not sc.get("sfx_off"):
            if i > 0:
                events.append((max(0.0, s["start"] - 0.12), "whoosh"))
            if ig["kind"] in ("card", "recap", "panels"):
                events.append((s["start"] + 0.08, "pop"))
            for k_, nd in enumerate(ig.get("nodes", [])[:7]):
                t_ = at(nd.get("cue")) if nd.get("cue") else s["start"] + 0.25 + 0.18 * k_
                if t_ is not None:
                    events.append((t_, "pop"))
            for ev in ig.get("events", []):
                t_ = at(ev.get("cue")) if "cue" in ev else s["start"] + 0.4
                if t_ is None:
                    continue
                ty = ev.get("type")
                if ty == "fail":
                    events += [(t_, "glitch"), (t_ + 0.05, "crash")]
                elif ty == "stamp":
                    events += [(t_, "stamp"), (t_ + 0.04, "alarm")]
                elif ty == "xmark":
                    events.append((t_, "glitch"))
                elif ty == "check":
                    events.append((t_, "chime"))
                elif ty in ("callout", "chip", "code", "math", "steps"):
                    events.append((t_, "pop"))
            if ig.get("state") == "good" or (ig["kind"] == "card" and ig.get("tone") == "good"):
                events += [(max(0.0, s["start"] - 0.9), "riser"), (s["start"] + 0.35, "chime")]
        for x in sc.get("sfx", []):
            t_ = at(x.get("cue"))
            if t_ is not None and x.get("sound") in bank:
                events.append((t_ + x.get("offset", 0), x["sound"]))
    bus = np.zeros(total_n, np.float32)
    for t0, k in events:
        w = bank[k]
        i0 = int(max(0.0, t0) * A.SR)
        seg = w[:max(0, total_n - i0)]
        bus[i0:i0 + len(seg)] += seg
    # duck: SFX -4 dB, music -9 dB while the voice speaks
    win = int(0.05 * A.SR)
    envv = np.convolve(np.abs(voice), np.ones(win) / win, mode="same")
    speaking = (envv > 0.01).astype(np.float32)
    sm = np.convolve(speaking, np.ones(int(0.15 * A.SR)) / int(0.15 * A.SR), mode="same")
    bus *= (1 - sm * (1 - 10 ** (-4 / 20)))
    mus = _load_mono(PIPELINE / "assets" / "music" / "synth_pulse_118bpm.wav")
    music = None
    bed = np.zeros(total_n, np.float32)
    if len(mus):
        mus = mus / (np.abs(mus).max() or 1) * 0.06
        bed = np.tile(mus, int(math.ceil(total_n / len(mus))))[:total_n].astype(np.float32)
        fi, fo = int(0.6 * A.SR), int(1.5 * A.SR)
        bed[:fi] *= np.linspace(0, 1, fi)
        bed[-fo:] *= np.linspace(1, 0, fo)
        bed *= (1 - sm * (1 - 10 ** (-9 / 20)))
        music = "synth_pulse_118bpm.wav ducked -9 dB under voice"
    mixv = voice + bus + bed
    m = speaking > 0.5
    rv = float(np.sqrt(np.mean(voice[m] ** 2))) if m.any() else 0.0
    rb = float(np.sqrt(np.mean((bus + bed)[m] ** 2))) if m.any() else 1e-9
    vob = round(20 * math.log10(max(rv, 1e-9) / max(rb, 1e-9)), 1)
    # sfx_ok: hit within 0.3 s of every fail/stamp cue, chime within 1.5 s of each good diagram start
    hits = lambda names, t, tol: any(k in names and abs(a - t) <= tol for a, k in events)
    sfx_ok = True
    for i, s in enumerate(tl["scenes"]):
        ig = script["scenes"][i]["ig"]
        for ev in ig.get("events", []):
            if ev.get("type") in ("fail", "stamp") and isinstance(ev.get("cue"), str):
                t_ = find_cue(words[i], ev["cue"])
                if t_ is not None and not hits(("glitch", "crash", "alarm", "stamp"), s["start"] + s["v0"] + t_, 0.3):
                    sfx_ok = False
        if ig.get("state") == "good" and not any(k == "chime" and 0 <= a - s["start"] <= 1.5 for a, k in events):
            sfx_ok = False
    pk = np.abs(mixv).max()
    if pk > 0.97:
        mixv *= 0.97 / pk
    A.write_wav(adir / "mix_v5.wav", mixv)
    return voice, {"sfx_events": [(round(a, 2), b) for a, b in sorted(events)], "music": music, "sfx_ok": sfx_ok,
                   "voice_over_bus_db": vob}


def loudnorm(wav_in: Path, wav_out: Path, target=-14.0):
    probe = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(wav_in), "-af",
                            f"loudnorm=I={target}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                           capture_output=True, text=True)
    err = probe.stderr
    j0, j1 = err.rfind("{"), err.rfind("}")
    if j0 < 0:
        shutil.copy(wav_in, wav_out)
        return {"fallback": True}
    st = json.loads(err[j0:j1 + 1])
    af = (f"loudnorm=I={target}:TP=-1.5:LRA=11:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
          f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(wav_in), "-af", af, "-ar", str(A.SR), str(wav_out)], check=True)
    return {"input_i": st["input_i"], "target": target}


# ---------------- cover (custom, infographic look, <= 3 words) ----------------
def make_cover(path: Path, script: dict):
    W, H = IV.W, IV.H
    big = IV.background("bad").copy()
    g = IV.G2(big)
    cov = script.get("cover", {})
    nodes = cov.get("nodes") or [{"icon": "users", "col": "cyan"}, {"icon": "server", "col": "blue", "fail": "melt"},
                                 {"icon": "db", "col": "amber"}]
    xs = [W / 2] if len(nodes) == 1 else [200 + (680 / (len(nodes) - 1)) * i for i in range(len(nodes))]
    spec = {"kind": "diagram", "state": "bad",
            "nodes": [{"id": f"n{i}", "icon": n["icon"], "col": n["col"], "x": xs[i], "y": 560, "label": ""}
                      for i, n in enumerate(nodes)],
            "edges": [{"a": f"n{i}", "b": f"n{i + 1}", "flow": 3, "col": "cyan"} for i in range(len(nodes) - 1)],
            "events": [{"type": "fail", "node": f"n{i}", "style": n["fail"], "cue": 0.0}
                       for i, n in enumerate(nodes) if n.get("fail")]}
    c = R.Ctx(big, VERTICAL, PAL, {}, {"ig": spec}, 0, 1.3, {"v0": 0, "vdur": 1, "dur": 3}, [], 10, 1.3)
    c.txt = []
    D = IV.Diagram(c, spec)
    for i, e in enumerate(spec["edges"]):
        IV.draw_edge(c, g, D, e, i, 0)
    for n in D.nodes.values():
        n["label"] = ""
        IV.draw_node(c, g, n, D)
    for i, e in enumerate(spec["edges"]):
        IV.draw_edge(c, g, D, e, i, 1)
    title = script.get("cover_title", "").strip()
    f_try = 200
    while True:
        f = IV.F(IV.JK, f_try, 800)
        lines = IV.wrap(title.upper(), f, W - 170)
        if (len(lines) <= 2 and max(IV.tw(ln, f) for ln in lines) <= W - 170) or f_try <= 96:
            break
        f_try -= 8
    lh = f_try * 1.06
    y0 = 1010 - lh * (len(lines) - 1) / 2
    img = big.reduce(IV.SS).convert("RGBA")
    c.img1 = img
    d = ImageDraw.Draw(img, "RGBA")
    for fn in c.txt:
        fn(d)
    bbs = []
    for j, ln in enumerate(lines):
        y = y0 + j * lh
        grad = j == len(lines) - 1
        if grad:
            spr, oy = IV.grad_text(ln, f_try, "fire")
            # dark halo for feed readability
            d.text((W / 2, y), ln, font=f, fill=(4, 7, 18, 255), anchor="mm", stroke_width=10, stroke_fill=(4, 7, 18, 255))
            bb = d.textbbox((W / 2, y), ln, font=f, anchor="mm")
            img.alpha_composite(spr, (int(bb[0] - 6), int(bb[1] - 6)))
        else:
            d.text((W / 2, y), ln, font=f, fill=(255, 255, 255, 255), anchor="mm", stroke_width=8, stroke_fill=(4, 7, 18, 255))
            bb = d.textbbox((W / 2, y), ln, font=f, anchor="mm")
        bbs.append(bb)
    bot = max(b[3] for b in bbs)
    fix = cov.get("fix_icon", "shield")
    tmp = Image.new("RGBA", (W * IV.SS, 360 * IV.SS), (0, 0, 0, 0))
    gt = IV.G2(tmp)
    gt.glow(W / 2, 150, 150, IV.C["green"], 0.35)
    gt.rr((W / 2 - 80, 70, W / 2 + 80, 230), 34, fill=IV.A(IV.CARD, 0.97), outline=IV.A(IV.C["green"], 1), w=4)
    IV.icon(gt, fix, W / 2, 150, 92, IV.C["green"], 1)
    gt.circ(W / 2 + 74, 76, 26, fill=IV.A(IV.C["green"], 1))
    IV.check_mark(gt, W / 2 + 74, 76, 26, (10, 30, 20), 1, 5)
    tmp = tmp.reduce(IV.SS)
    img.alpha_composite(tmp, (0, int(bot + 30)))
    d.text((W / 2, bot + 30 + 290), "@bytecodemedia", font=IV.F(IV.INTER, 40, 650), fill=(148, 163, 196, 255), anchor="mm")
    img.convert("RGB").save(path)
    top = 560 - 70 - 80
    left = min(b[0] for b in bbs); right = max(b[2] for b in bbs)
    ok = top >= 345 and bot + 30 + 320 <= 1575 and left >= 70 and right <= W - 70 and (right - left) / W > 0.5
    return {"result": "PASS" if ok else "FAIL", "title_lines": lines, "title_size": f_try,
            "text_top": int(min(b[1] for b in bbs)), "text_bottom": int(bot), "title_width_frac": round((right - left) / W, 3),
            "crop_rule": "4:5 crop y285..1635 with 60px margin, sides 70px; title width > 50%"}


# ---------------- viral checks ----------------
def onscreen_hook(script):
    if script.get("onscreen_hook"):
        return [script["onscreen_hook"]]
    ig = script["scenes"][0]["ig"]
    return [" ".join(x for x in (ig.get("tag"), ig.get("head")) if x)]


def viral_report(script, caption: str) -> dict:
    s0 = script["scenes"][0]
    return VC.run_checks(hook_spoken=script.get("hook_spoken") or s0.get("narration", ""), onscreen=onscreen_hook(script),
                         spoken_all=" ".join(sc.get("narration", "") for sc in script["scenes"]), caption=caption,
                         cover_title=script.get("cover_title", ""), cover_kicker=script.get("cover_kicker", ""),
                         search_phrase=script.get("search_phrase", ""))


def log_build(folder: Path, script, platform, dur):
    from datetime import datetime
    rel = str(folder).replace(str(ROOT) + "/", "")
    line = (f"- style build {datetime.now().strftime('%Y-%m-%d %H:%M')} PKT `{rel}` ({script['title']}): style=infographic "
            f"voice=af_heart(kokoro 0.82) platform={platform or '-'} duration={dur:.1f}s\n")
    with (ROOT / "rotation-log.md").open("a") as f:
        f.write(line)


# ---------------- main ----------------
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--script", required=True, help="reels/<slug>/script.json (spec: pipeline/infographic/SPEC.md)")
    ap.add_argument("--out", required=True, help="reel folder, e.g. reels/reel-<slug>")
    ap.add_argument("--platform", choices=["instagram", "facebook"], default=None)
    ap.add_argument("--slot", default="")
    ap.add_argument("--style", default="infographic", choices=["infographic"])
    ap.add_argument("--force-tts", action="store_true")
    ap.add_argument("--plan", action="store_true", help="voice + word timing + cue/beat check only (no render)")
    ap.add_argument("--preview", default=None, help="comma list of seconds -> out/qa/preview_*.png, no mp4")
    ap.add_argument("--sample", action="store_true", help="throwaway test: SAMPLE_PREBUILT_READY.md, not logged")
    a = ap.parse_args()
    t_start = time.time()
    folder = Path(a.out)
    if not folder.is_absolute():
        folder = ROOT / folder
    out, adir = folder / "out", folder / "audio"
    for d in (out, adir):
        d.mkdir(parents=True, exist_ok=True)
    quick = bool(a.plan or a.preview)
    platform = a.platform or ""
    script = json.loads(Path(a.script).read_text())
    platform = platform or script.get("platform", "")
    if not quick and platform not in ("instagram", "facebook"):
        raise SystemExit("--platform instagram|facebook is required for a full build (PLATFORM line)")
    topic = script.get("topic") or script["title"]
    pal_name = script.get("palette", "auto")
    pal_name = IV.auto_palette(script) if pal_name in ("", "auto") else pal_name
    IV.set_palette(pal_name)
    print("palette:", pal_name)
    warns = validate(script)
    for w in warns:
        print("warn:", w)
    cap_text, tags = V5B.compose_caption(script, topic)
    vr0 = viral_report(script, cap_text)
    print(f"VIRAL CHECKS: {'PASS' if vr0['ok'] else 'FAIL'}  {VC.summary_line(vr0)}")
    for f_ in vr0["fails"]:
        print("   -", f_)
    if not vr0["ok"] and not quick:
        raise SystemExit("VIRAL CHECK FAIL (VIRAL_PLAYBOOK rules): fix the hook / on-screen text / cover / caption, then rebuild")
    (out / "script.json").write_text(json.dumps(script, indent=2, ensure_ascii=False) + "\n")

    code_rep = run_code_checks(script, folder)
    for c in code_rep:
        print(f"code check scene {c['scene']}: {c['result']}  {c['stdout']}")

    t0 = time.time()
    vm = A.voice_scenes(script["scenes"], adir, force=a.force_tts)
    print(f"voice: {vm['engine']} / {vm['voice']} speed {vm['speed']} ({time.time() - t0:.1f}s)")
    if vm["voice"] != "af_heart" and not quick:
        raise SystemExit("VOICE FAIL: Kokoro af_heart unavailable (never ship another voice)")
    tl = build_timeline(vm)
    words_all = sum(len(x.split()) for x in vm["texts"])
    wpm = words_all / (sum(vm["durations"]) / 60)
    for i, s in enumerate(tl["scenes"]):
        print(f"  scene {i + 1} {script['scenes'][i]['ig']['kind']:8s} start {s['start']:6.2f}  voice {s['vdur']:5.2f}s  "
              f"scene {s['dur']:5.2f}s")
    print(f"total {tl['total']:.2f}s, {wpm:.0f} wpm")
    dur_ok = 30 <= tl["total"] <= 60
    if not dur_ok:
        msg = f"DURATION {'WARN' if quick else 'FAIL'}: {tl['total']:.1f}s (must be 30-60 s)"
        if not quick:
            raise SystemExit(msg)
        print(msg)

    wj = adir / "words.json"
    words = None
    if wj.exists() and not a.force_tts:
        d = json.loads(wj.read_text())
        if d.get("texts") == vm["texts"]:
            words = d["words"]
    if words is None:
        words = [A.align_scene(adir / f, txt) for f, txt in zip(vm["files"], vm["texts"])]
        wj.write_text(json.dumps({"texts": vm["texts"], "words": words}, indent=0))
    sync = sync_report(script, words, tl)
    print(f"SYNC: {'PASS' if sync['ok'] else 'FAIL'}  missing cues {sync['missing_cues'] or 'none'} · max beat gap "
          f"{sync['max_beat_gap_s']}s at {sync['max_gap_at_s']}s (max {BEAT_MAX}) · align fallback "
          f"{sync['align_fallback_scenes'] or 'none'}")
    if a.plan:
        (out / "plan.json").write_text(json.dumps({"timeline": tl, "sync": sync, "viral": vr0}, indent=1, default=str))
        print("PLAN", "PASS" if (sync["ok"] and dur_ok and vr0["ok"]) else "FAIL")
        return
    if not sync["ok"] and not quick:
        raise SystemExit("SYNC FAIL: every cue must be a phrase actually spoken in its scene, and add reveals so no "
                         f"gap exceeds {BEAT_MAX}s (see above)")

    G.update(tl=tl, script=script, L=VERTICAL, pal=PAL, fonts={}, words=words,
             chunks=[R.caption_chunks(w, VERTICAL.cap_words) for w in words])
    IV.warm()
    settled = set()
    for s in tl["scenes"]:
        for fr in (0.85, 0.95, 0.995):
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

    voice, mixrep = build_audio(vm, tl, adir, script, words)
    ln = loudnorm(adir / "mix_v5.wav", adir / "mix_loud.wav")
    n_frames = int(math.ceil(tl["total"] * FPS))

    def tq(i, frac):
        s = tl["scenes"][i]
        return int((s["start"] + s["dur"] * frac) * FPS)
    kinds = [s["ig"]["kind"] + ("/" + s["ig"]["state"] if s["ig"].get("state") else "") for s in script["scenes"]]
    picks = [(int(1.0 * FPS), "00_hook_1s", "0 hook @1.0s")]
    for i, kd in enumerate(kinds):
        picks.append((tq(i, 0.9), f"{i + 1:02d}_s{i + 1}", f"{i + 1} S{i + 1} {kd}"))
    G["qa"] = {k: stem for k, stem, _ in picks}
    if qa.exists():
        shutil.rmtree(qa)
    qa.mkdir(parents=True)
    G["qa_dir"] = qa

    t0 = time.time()
    mp4 = out / "reel.mp4"
    viols = render_video(mp4, adir / "mix_loud.wav", n_frames)
    from final_audio import final_loudnorm  # CD fix 2026-10-16: -14 LUFS / TP<=-1
    final_ln = final_loudnorm(mp4)
    if not final_ln["ok"]:
        raise SystemExit(f"FINAL LOUDNORM FAIL {final_ln}")
    render_s = time.time() - t0
    print(f"render+encode: {render_s:.1f}s for {n_frames} frames")
    zone_ok = not viols
    (out / "safe_zone_report.json").write_text(json.dumps({"result": "PASS" if zone_ok else "FAIL",
                                                           "violations": viols[:200], "n": len(viols)}, indent=1))
    print("SAFE ZONE:", "PASS" if zone_ok else f"FAIL ({len(viols)}) e.g. {viols[:3]}")

    cov = make_cover(out / "cover.png", script)
    print("COVER:", cov)
    cap_text, tags = V5B.write_caption(script, out, topic)
    V5B.contact_sheet(qa, [(stem, lab) for _, stem, lab in picks], qa / "contact_sheet.png", VERTICAL)
    probe = V5B.ffprobe(mp4)
    dur = float(probe["format"]["duration"])
    vs = [s for s in probe["streams"] if s.get("width")][0]
    au = [s for s in probe["streams"] if s.get("sample_rate")]
    _, ctx1 = render_frame(1.0)
    heads = [r for r in ctx1.rec if r[2] == "heading"]
    ig0 = script["scenes"][0]["ig"]
    need = len(IV.wrap(ig0.get("head", ""), IV.F(IV.JK, ig0.get("head_size", 72), 800), IV.W - 128)[:2]) if ig0.get("head") else 1
    hook_ok = scene_at(1.0, tl) == 0 and len(heads) >= need
    voice_ok = vm["voice"] == "af_heart" and abs(vm["speed"] - 0.82) < 1e-6
    cover_ok = (out / "cover.png").exists() and cov["result"] == "PASS"
    vr = viral_report(script, cap_text)
    spec_ok = (vs["codec_name"] == "h264" and vs.get("width") == 1080 and vs.get("height") == 1920
               and vs["r_frame_rate"] == "30/1" and bool(au) and au[0]["codec_name"] == "aac")
    checks = {"duration_s": round(dur, 2), "duration_ok": 30 <= dur <= 60, "video": vs, "audio": au, "spec_ok": spec_ok,
              "safe_zone": "PASS" if zone_ok else "FAIL", "cover": cov, "cover_ok": cover_ok, "code_checks": code_rep,
              "hashtags": tags, "voice": {"engine": vm["engine"], "voice": vm["voice"], "speed": vm["speed"], "wpm": round(wpm)},
              "voice_ok": voice_ok, "hook_visible_by_1s": hook_ok, "sync": sync, "sync_ok": sync["ok"],
              "wrong_then_fix": True, "style": "infographic", "viral": vr, "viral_ok": vr["ok"], "loudnorm": ln,
              "facts_sources": script.get("sources", [])}
    prev_pal = None
    for bs in sorted(ROOT.glob("reels/*/out/build_summary.json"), key=lambda p_: p_.stat().st_mtime):
        if bs.parent.parent == folder:
            continue
        try:
            dj = json.loads(bs.read_text())
        except Exception:
            continue
        if dj.get("platform") == platform:
            prev_pal = dj.get("palette") if dj.get("style") == "infographic" else None
    palette_ok = prev_pal is None or prev_pal != pal_name
    vob_ok = mixrep["voice_over_bus_db"] >= 8
    checks.update(sfx_ok=mixrep["sfx_ok"], palette=pal_name, prev_palette_same_platform=prev_pal, palette_ok=palette_ok,
                  voice_over_bus_db=mixrep["voice_over_bus_db"], voice_over_bus_ok=vob_ok)
    # 2026-10-18 CD: first-frame topic+problem title card
    ig0 = script["scenes"][0]["ig"]
    ff_meta = {
        "text": (ig0.get("head") or script.get("onscreen_hook") or "").strip(),
        "text_at": ig0.get("head_at"),
        "kind": ig0.get("kind"),
        "no_fade": ig0.get("head_at") in (None, "", 0, 0.0),
        "dense_terminal": ig0.get("kind") in ("terminal", "code"),
    }
    checks["first_frame"] = ff_meta
    # write meta early so first_frame_check can read it
    (out / "build_summary.json").write_text(json.dumps({"first_frame": ff_meta}, indent=2) + "\n")
    try:
        from growth import first_frame_check as _ffc
        _ff = _ffc(str(mp4))
    except Exception as _e:
        _ff = {"fails": [f"first_frame_check error: {_e}"], "warns": [], "first_frame_ok": False}
    checks["first_frame_ok"] = bool(_ff.get("first_frame_ok"))
    checks["first_frame"] = {**ff_meta, "fails": _ff.get("fails", []), "warns": _ff.get("warns", []),
                             "ok": checks["first_frame_ok"]}
    qa_pass = bool(checks["duration_ok"] and mixrep["sfx_ok"] and palette_ok and vob_ok and spec_ok and zone_ok and cover_ok and voice_ok and hook_ok and sync["ok"]
                   and vr["ok"] and all(c["result"] == "PASS" for c in code_rep) and script.get("sources")
                   and checks["first_frame_ok"])
    total_s = time.time() - t_start
    summary = {"builder": "build_reel_infographic", "style": "infographic", "platform": platform, "sample": a.sample,
               "title": script["title"], "topic": topic, "slot": script.get("slot") or a.slot,
               "scenes": kinds, "timeline": tl, "render_seconds": round(render_s, 1), "build_seconds": round(total_s, 1),
               "audio": mixrep, "first_frame": ff_meta, "checks": checks, "qa_pass": qa_pass, "viral_ok": vr["ok"],
               "palette": pal_name, "warnings": warns}
    (out / "build_summary.json").write_text(json.dumps(summary, indent=2, default=str) + "\n")
    rel = str(folder).replace(str(ROOT) + "/", "")
    pl = {"instagram": "Instagram only", "facebook": "Facebook only"}.get(platform, platform or "UNSET")
    md = f"""# {'SAMPLE (NOT FOR PUBLISHING) — ' if a.sample else ''}PREBUILT READY — {folder.name}

**PLATFORM:** {pl}
**Style:** infographic (animated architecture diagram; see `pipeline/STYLES.md`)
**Slot:** {script.get('slot') or a.slot or '-'}
**Status:** {'BUILD PASS' if qa_pass else 'BUILD FAIL'} — not published
**Topic:** {script['title']}
**Builder:** `pipeline/build_reel_infographic.py` (renderer `pipeline/infographic/info_v.py`, spec `pipeline/infographic/SPEC.md`)

| Field | Value |
|---|---|
| voice | {vm['engine']} `{vm['voice']}` (speed {vm['speed']}, ~{wpm:.0f} wpm) |
| duration | **{dur:.2f} s** ({len(tl['scenes'])} scenes: {', '.join(kinds)}) |
| video | {vs['width']}x{vs['height']} {vs['codec_name']} {vs['r_frame_rate']} fps + {au[0]['codec_name'] if au else '-'} |

## Checks
- code checks: {', '.join(f"scene {c['scene']} {c['result']} {c['stdout']}" for c in code_rep) or 'no code shown'}
- safe zone (incl. caption band, right-lower buttons): **{'PASS' if zone_ok else 'FAIL'}** · cover: **{cov['result']}** ({' / '.join(cov['title_lines'])})
- duration 30-60 s: **{'PASS' if checks['duration_ok'] else 'FAIL'}** · 1080x1920 H.264/AAC/30 fps: **{'PASS' if spec_ok else 'FAIL'}**
- voice af_heart 0.82: **{'PASS' if voice_ok else 'FAIL'}** · hook headline visible by 1.0 s: **{'PASS' if hook_ok else 'FAIL'}**
- sync (cues spoken, beat gap ≤ {BEAT_MAX}s): **{'PASS' if sync['ok'] else 'FAIL'}** (max gap {sync['max_beat_gap_s']} s)
- wrong design (red) before the fix (green): **PASS** · facts sources: {len(script.get('sources', []))}
- viral playbook text checks: **{'PASS' if vr['ok'] else 'FAIL'}** ({VC.summary_line(vr)}){''.join(chr(10) + '  - ' + f_ for f_ in vr['fails'])}
- sfx (v2 cues): **{'PASS' if mixrep['sfx_ok'] else 'FAIL'}** · palette `{pal_name}` (prev same platform `{prev_pal}`): **{'PASS' if palette_ok else 'FAIL'}** · voice over bus {mixrep['voice_over_bus_db']} dB
- qa_pass: **{str(qa_pass).lower()}** · viral_ok: **{str(vr['ok']).lower()}**
- QA contact sheet: `out/qa/contact_sheet.png`

## Caption (`out/caption_seo.txt`)
```
{cap_text.rstrip()}
```

## Artifacts
- `{rel}/out/reel.mp4`
- `{rel}/out/cover.png`
- `{rel}/out/caption_seo.txt`
- `{rel}/out/alt_text.txt`
- `{rel}/out/script.json`
"""
    for old in ("PREBUILT_READY.md", "SAMPLE_PREBUILT_READY.md", "BUILD_FAILED.md"):
        if (out / old).exists():
            (out / old).unlink()
    name = "SAMPLE_PREBUILT_READY.md" if a.sample else "PREBUILT_READY.md"
    (out / (name if qa_pass else "BUILD_FAILED.md")).write_text(md)
    (out / "sources.txt").write_text("\n".join(script.get("sources", [])) + "\n")
    if not a.sample:
        log_build(folder, script, platform, dur)
    print(f"QA {'PASS' if qa_pass else 'FAIL'} — duration {dur:.2f}s, build {total_s:.0f}s total")
    if not qa_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()
