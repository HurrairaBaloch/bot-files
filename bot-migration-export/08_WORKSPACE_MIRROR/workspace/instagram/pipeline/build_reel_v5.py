#!/usr/bin/env python3
"""build_reel_v5 — voice-first, auto-themed programming Reel builder (user spec 2026-10-04 12:57 PKT).

    /workspace/.venv-ig/bin/python pipeline/build_reel_v5.py --topic "N+1 query problem" \
        --script reels/<slug>/script.json --out reels/<slug> [--horizontal] [--force-tts] [--preview 3.2,10]

Flow: script JSON (authored by the agent; --script preferred, else a template draft) -> validate + run/assert every
code scene -> Kokoro-82M af_heart voice PER SCENE (scene = 0.25 s + voice + 0.7 s) -> faster-whisper word timestamps
-> Pillow frames (8 procs) piped to FFmpeg (H.264 + AAC, 30 fps) -> safe-zone check, cover.png, caption_seo.txt (5 tags
via seo_tags), alt_text.txt, QA contact sheet, PREBUILT_READY.md.  Spec: pipeline/v5/SPEC.md.
Output contract (unchanged for the publish routines): <out>/out/{reel.mp4, cover.png, caption_seo.txt, alt_text.txt,
PREBUILT_READY.md} (+ script.json, build_summary.json, safe_zone_report.json, qa/contact_sheet.png).
2026-10-06 VIRAL PLAYBOOK checks (pipeline/viral_checks.py), run before TTS (full builds stop on FAIL, --preview warns)
and ANDed into qa_pass (checks.viral): scene-1 narration = spoken hook, 9-24 words, "you/your" in the first 6 words ·
scene-1 headline/heading (or script "onscreen_hook") uses different words from the spoken hook · cover_title +
cover_kicker <= 3 words (kicker now defaults to empty) and shares no word with the caption · caption: line1 = main search
phrase (script "search_phrase", checked when set), ONE CTA (caption.cta; caption.question only if cta is empty), blank,
exactly 5 hashtags, @bytecodemedia mention · no hype words · <= 2 ALL-CAPS words in caption and in the narration.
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
import viral_checks as VC  # noqa: E402  (2026-10-06 viral playbook text checks)
import render as R  # noqa: E402
import theme as TH  # noqa: E402
from layout import HORIZONTAL, VERTICAL  # noqa: E402

FPS = 30
PRE, POST = 0.25, 0.70
ROOT = Path("/workspace/instagram")
EMOJI = A.EMOJI


# ---------------- script ----------------
def template_script(topic: str, techs: list) -> dict:
    """Fallback draft when no agent-authored script is given. Generic; review before publishing."""
    t = topic.strip()
    return {"title": t, "topic": t, "techs": techs, "template": True, "cover_title": t[:24].upper(),
            "cover_kicker": "Explained in 45 seconds",
            "caption": {"line1": f"{t} explained simply", "cta": "Save this and follow @bytecodemedia for daily dev tips.",
                        "question": f"Where have you used {t}?", "hashtags": []},
            "alt_text": f"{t} explained in a short animated programming Reel.",
            "scenes": [
                {"type": "title", "heading": t[:40], "headline": t, "narration": f"Here is {t}, explained in under a minute."},
                {"type": "bullets", "heading": "What it is", "items": ["The core idea", "Why it matters", "Where you see it"],
                 "narration": f"First, what {t} actually is. Then why it matters, and where you meet it in real projects."},
                {"type": "steps", "heading": "How it works", "steps": ["Input arrives", "The system processes it", "You get the result"],
                 "narration": "It works in three steps. Something comes in, the system does its work, and you get a result."},
                {"type": "compare", "heading": "Common mistake vs fix", "left": {"title": "Mistake", "points": ["Skipping the basics", "Guessing"]},
                 "right": {"title": "Better", "points": ["Read the docs", "Measure first"]},
                 "narration": "The common mistake is guessing. The better way is to read the docs and measure first."},
                {"type": "recap", "heading": "Recap", "items": ["Know the core idea", "Know why it matters", "Measure, then fix"],
                 "narration": "Quick recap. Know the idea, know why it matters, and always measure before you fix."}]}


def sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x]


def validate(script: dict, folder: Path):
    errs, warns = [], []
    sc = script["scenes"]
    if not 5 <= len(sc) <= 7:
        errs.append(f"need 5-7 scenes, got {len(sc)}")
    if sc and sc[0]["type"] in ("code", "terminal"):
        errs.append("scene 1: dense terminal/code opener banned — open with type 'title' naming topic+problem (e.g. 'JAVA == BUG')")
    elif sc and sc[0]["type"] not in ("title", "compare"):
        warns.append("scene 1 should be a strong hook (title)")
    if sc:
        h0 = (sc[0].get("heading") or sc[0].get("headline") or "").strip()
        # no fade-in on title: heading_at must be unset
        if sc[0].get("heading_at") not in (None, "", 0, 0.0):
            errs.append("scene 1: heading must be visible on frame 0 (heading_at unset / no fade-in)")
        try:
            from growth import first_frame_title_ok
            errs += [f"scene 1 heading: {e}" for e in first_frame_title_ok(h0)]
        except Exception as e:
            errs.append(f"scene 1 heading: first_frame_title_ok failed: {e}")
    if sc and sc[-1]["type"] not in ("recap", "bullets") or len(sc[-1].get("items", [])) != 3:
        errs.append("last scene must be a 3-point recap (type recap/bullets with 3 items)")
    techs = script.get("techs") or []
    for t in techs:
        if not TH.norm_tech(t):
            errs.append(f"unknown tech {t!r} (add it to pipeline/v5/theme.py TECH)")
    for i, s in enumerate(sc):
        tag = f"scene {i + 1} ({s['type']})"
        if s["type"] not in R.RENDERERS:
            errs.append(f"{tag}: unknown type")
        h = s.get("heading", "")
        if len(h.split()) > 6:
            errs.append(f"{tag}: heading > 6 words: {h!r}")
        n = s.get("narration", "")
        ns = len(sentences(n))
        if not 1 <= ns <= 3:
            errs.append(f"{tag}: narration must be 1-3 sentences, got {ns}")
        if EMOJI.search(n) or re.search(r"[*_`#\[\]]", n):
            errs.append(f"{tag}: no emojis/markdown in narration")
        if re.search(r"\d", n):
            warns.append(f"{tag}: digits in narration (write numbers as spoken words)")
        for it in s.get("items", []):
            txt = it["text"] if isinstance(it, dict) else it
            if len(txt.split()) > 7:
                errs.append(f"{tag}: bullet > 7 words: {txt!r}")
        if s["type"] in ("bullets", "recap") and len(s.get("items", [])) > 4:
            errs.append(f"{tag}: max 4 bullet cards")
        if s["type"] == "compare":
            for side in ("left", "right"):
                for p in s[side]["points"]:
                    txt = p["text"] if isinstance(p, dict) else p
                    if len(txt.split()) > 7:
                        errs.append(f"{tag}: compare point > 7 words: {txt!r}")
        if s["type"] == "flow" and not 3 <= len(s.get("nodes", [])) <= 5:
            errs.append(f"{tag}: flow needs 3-5 nodes")
        if s["type"] in ("code", "table") and s.get("code"):
            if len(s["code"]) > 8:
                errs.append(f"{tag}: code > 8 lines")
            for ln in s["code"]:
                if len(ln) > 36:
                    errs.append(f"{tag}: code line > 36 chars ({len(ln)}): {ln!r}")
        if s["type"] == "code" and "check" not in s:
            errs.append(f"{tag}: code scene needs a 'check' (code is run and its output asserted)")
    if errs:
        raise SystemExit("SCRIPT INVALID (v5):\n  " + "\n  ".join(errs))
    return warns


def run_code_checks(script: dict, folder: Path) -> list:
    """Run every code scene (hidden setup file + the exact lines shown) and assert stdout == shown OUTPUT."""
    rep = []
    for i, s in enumerate(script["scenes"]):
        ck = s.get("check")
        if s["type"] != "code" or not ck:
            continue
        lang = s.get("lang", "python")
        setup = (folder / ck["setup"]).read_text() if ck.get("setup") else ""
        body = "\n".join(s["code"])
        src = folder / "audio" / f"check_scene{i + 1}.{ 'py' if lang == 'python' else lang}"
        src.write_text(setup + "\n" + body + "\n")
        if lang == "python":
            cmd = [sys.executable, str(src)]
        elif lang in ("javascript", "js"):
            cmd = ["node", str(src)]
        elif lang == "sql":
            cmd = ["sqlite3", ":memory:", f".read {src}"]
        else:
            cmd = ck["cmd"]
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, cwd=folder)
        got = [ln.rstrip() for ln in r.stdout.strip().splitlines()]
        want = [ln.rstrip() for ln in s.get("output", [])]
        ok = r.returncode == 0 and got == want
        rep.append({"scene": i + 1, "cmd": " ".join(cmd), "exit": r.returncode, "stdout": got, "expected": want,
                    "result": "PASS" if ok else "FAIL"})
        if not ok:
            raise SystemExit(f"CODE CHECK FAIL scene {i + 1}: exit {r.returncode}\n got {got}\n want {want}\n{r.stderr}")
    return rep


# ---------------- timeline ----------------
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


# ---------------- frame rendering ----------------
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
    R.draw_captions(ctx, G["chunks"][i])
    R.draw_progress(ctx)
    R.draw_wipe(ctx)
    return img, ctx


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
            if y1 > sf["bottom"]:
                v.append(("bottom", label, bb))
            if y1 > sf["right_lower_y"] and x1 > sf["right_lower_x"]:
                v.append(("right_lower", label, bb))
        if x0 < sf["side"] or x1 > L.W - sf["side"]:
            v.append(("side", label, bb))
        if over and over > 1:
            v.append(("overflow", label, bb))
    return [{"t": round(t, 2), "rule": r, "label": lb, "bbox": [int(c) for c in bb]} for r, lb, bb in v]


def _frame_job(k):
    t = k / FPS
    img, ctx = render_frame(t)
    viol = []
    # captions checked on every frame; everything else on settled frames
    if k in G["settled"]:
        viol = zone_check(t, ctx)
    else:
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
    with Pool(8) as pool:
        for k, (buf, v) in enumerate(pool.imap(_frame_job, range(n_frames), chunksize=3)):
            ff.stdin.write(buf)
            viols += v
            if k % 300 == 0:
                print(f"  frames {k}/{n_frames}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit("ffmpeg failed")
    return viols


# ---------------- audio ----------------
def build_audio(vm, tl, adir: Path):
    total_n = int(math.ceil(tl["total"] * A.SR)) + 1
    voice = np.zeros(total_n, np.float32)
    for s, f in zip(tl["scenes"], vm["files"]):
        x = A.read_wav(adir / f)
        i0 = int(round((s["start"] + PRE) * A.SR))
        voice[i0:i0 + len(x)] += x[:total_n - i0]
    A.write_wav(adir / "voice_v5.wav", voice)
    mixv = voice.copy()
    whoosh = PIPELINE / "assets" / "sfx_v4" / "digital" / "cut.wav"
    sfx = []
    if whoosh.exists():
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(whoosh), "-f", "f32le", "-ac", "1", "-ar", str(A.SR), "-"],
                             capture_output=True).stdout
        w = np.frombuffer(raw, np.float32).copy()
        if len(w):
            w = w / (np.abs(w).max() or 1) * 0.10          # ~ -20 dB under the voice peak
            for s in tl["scenes"][1:]:
                i0 = int(s["start"] * A.SR)
                seg = w[:max(0, total_n - i0)]
                mixv[i0:i0 + len(seg)] += seg
                sfx.append(round(s["start"], 2))
    pk = np.abs(mixv).max()
    if pk > 0.97:
        mixv *= 0.97 / pk
    A.write_wav(adir / "mix_v5.wav", mixv)
    return voice, {"wipe_whoosh_at": sfx, "music": None}


# ---------------- outputs ----------------
def compose_caption(script, topic: str, record_yt: bool = True):
    """Caption (viral playbook 2026-10-06 + 2026-10-16 YT deep-dive): line 1 = search phrase, line 2 = ONE CTA,
    Full deep dive on YouTube line, blank, exactly 5 viral-pool hashtags, then @bytecodemedia."""
    from seo_tags import VIRAL_HASHTAG_SET, seo_for
    cap = script.get("caption", {})
    seo = seo_for(topic, hashtags=cap.get("hashtags") or None)
    tags = seo["hashtags"][:5]
    if len(tags) != 5 or any(t not in VIRAL_HASHTAG_SET for t in tags) or len(set(tags)) != 5:
        raise SystemExit(f"hashtag problem (need exactly 5 from viral pool): {tags}")
    line1 = cap.get("line1") or seo["line1"]
    cta = (cap.get("cta") or "").strip()
    q = (cap.get("question") or "").strip()
    if q and not q.endswith("?"):
        q += "?"
    one = f"{cta} {q}" if (cta and q) else (q or cta or "Save this for your next interview.")
    return VC.compose_caption(line1, one, tags, topic=topic, record_yt=record_yt), tags


def viral_report(script, caption: str) -> dict:
    """Cheap viral-playbook text checks (pipeline/viral_checks.py) for a v5 script."""
    s0 = script["scenes"][0]
    ons = [script["onscreen_hook"]] if script.get("onscreen_hook") else \
        [x for x in (s0.get("headline"), s0.get("heading")) if x]
    return VC.run_checks(hook_spoken=script.get("hook_spoken") or s0.get("narration", ""), onscreen=ons,
                         spoken_all=" ".join(sc.get("narration", "") for sc in script["scenes"]), caption=caption,
                         cover_title=script.get("cover_title", script.get("title", "")),
                         cover_kicker=script.get("cover_kicker", ""),
                         search_phrase=script.get("search_phrase") or script.get("caption", {}).get("search_phrase", ""))


def write_caption(script, out: Path, topic: str):
    text, tags = compose_caption(script, topic)
    line1 = text.splitlines()[0]
    (out / "caption_seo.txt").write_text(text)
    (out / "caption.txt").write_text(text)
    (out / "alt_text.txt").write_text(script.get("alt_text", line1).strip() + "\n")
    return text, tags


def contact_sheet(qa: Path, names: list, dest: Path, L):
    tw = 360 if not L.horizontal else 640
    th = int(tw * L.H / L.W)
    cols = 3
    rows = math.ceil(len(names) / cols)
    sheet = Image.new("RGB", (cols * (tw + 20) + 20, rows * (th + 70) + 20), (18, 18, 22))
    d = ImageDraw.Draw(sheet)
    f = TH.font(("Poppins", 700), 26)
    for k, (stem, label) in enumerate(names):
        p = qa / f"{stem}.png"
        if not p.exists():
            continue
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        x = 20 + (k % cols) * (tw + 20)
        y = 20 + (k // cols) * (th + 70)
        sheet.paste(im, (x, y))
        d.text((x, y + th + 12), label, font=f, fill=(240, 240, 240))
    sheet.save(dest)


def ffprobe(p: Path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,sample_rate",
                        "-show_entries", "format=duration", "-of", "json", str(p)], capture_output=True, text=True)
    return json.loads(r.stdout)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--topic", required=True)
    ap.add_argument("--script", default=None, help="agent-authored scene script JSON (preferred)")
    ap.add_argument("--out", required=True, help="reel folder, e.g. reels/reel-<slug>")
    ap.add_argument("--horizontal", action="store_true", help="1920x1080 instead of 1080x1920")
    ap.add_argument("--force-tts", action="store_true")
    ap.add_argument("--preview", default=None, help="comma list of seconds -> out/qa/preview_*.png, no mp4")
    ap.add_argument("--slot", default="")
    ap.add_argument("--style", default="robot", choices=["robot"],
                    help="2026-10-06: v5 = the ROBOT mascot style; whiteboard/quiz use build_reel_v4.py --style (STYLES.md)")
    ap.add_argument("--platform", default=None, choices=["instagram", "facebook"])
    a = ap.parse_args()
    t_start = time.time()
    folder = Path(a.out)
    if not folder.is_absolute():
        folder = ROOT / folder
    out, adir = folder / "out", folder / "audio"
    for d in (out, adir):
        d.mkdir(parents=True, exist_ok=True)

    # 1. script
    if a.script:
        script = json.loads(Path(a.script).read_text())
    elif (out / "script.json").exists():
        script = json.loads((out / "script.json").read_text())
    else:
        techs = TH.detect_techs(a.topic)
        script = template_script(a.topic, techs)
        print("WARNING: no --script given -> generic TEMPLATE draft; author a real script before publishing")
    script.setdefault("topic", a.topic)
    techs = [TH.norm_tech(t) for t in (script.get("techs") or TH.detect_techs(a.topic + " " + script.get("title", "")))][:3]
    techs = [t for t in techs if t]
    script["techs"] = techs
    warns = validate(script, folder)
    for w in warns:
        print("warn:", w)
    # viral playbook text checks (2026-10-06) BEFORE the slow TTS/render
    vr0 = viral_report(script, compose_caption(script, a.topic, record_yt=False)[0])
    print(f"VIRAL CHECKS: {'PASS' if vr0['ok'] else 'FAIL'}  {VC.summary_line(vr0)}")
    for f_ in vr0["fails"]:
        print("   -", f_)
    if not vr0["ok"] and not a.preview:
        raise SystemExit("VIRAL CHECK FAIL (VIRAL_PLAYBOOK rules, LATEST OVERRIDE 2026-10-06): fix the hook / on-screen "
                         "text / cover / caption above, then rebuild")
    (out / "script.json").write_text(json.dumps(script, indent=2, ensure_ascii=False) + "\n")
    L = HORIZONTAL if a.horizontal else VERTICAL
    category = script.get("category") or TH.detect_category(a.topic, techs)
    pal = TH.build_palette(techs, a.topic)
    fonts = TH.pick_fonts(category, a.topic)
    print(f"techs={techs} category={category} fonts={fonts['head'][0]}+{fonts['mono'][0]} "
          f"primary={pal['primary']} accent={pal['accent']} third={pal['third']}")

    # 2. code checks
    code_rep = run_code_checks(script, folder)
    for c in code_rep:
        print(f"code check scene {c['scene']}: {c['result']}  {c['stdout']}")

    # 3. voice FIRST, per scene
    t0 = time.time()
    vm = A.voice_scenes(script["scenes"], adir, force=a.force_tts)
    print(f"voice: {vm['engine']} / {vm['voice']} ({time.time() - t0:.1f}s)")
    tl = build_timeline(vm)
    words_all = sum(len(x.split()) for x in vm["texts"])
    wpm = words_all / (sum(vm["durations"]) / 60)
    for i, s in enumerate(tl["scenes"]):
        print(f"  scene {i + 1} {script['scenes'][i]['type']:8s} start {s['start']:6.2f}  voice {s['vdur']:5.2f}s  "
              f"scene {s['dur']:5.2f}s")
    print(f"total {tl['total']:.2f}s, {wpm:.0f} wpm")
    if not 30 <= tl["total"] <= 60 and a.preview:
        print(f"warn: duration {tl['total']:.1f}s outside 30-60 s (preview only)")
    elif not 30 <= tl["total"] <= 60:
        raise SystemExit(f"DURATION FAIL: {tl['total']:.1f}s (must be 30-60 s) — shorten/lengthen narration")

    # 4. word timestamps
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
    print(f"word timestamps: faster-whisper small.en ({time.time() - t0:.1f}s)")

    # 5. audio + envelope
    voice, mixrep = build_audio(vm, tl, adir)
    env = A.rms_envelope(voice, FPS)
    env = np.clip((env - 0.06) / 0.7, 0, 1)

    n_frames = int(math.ceil(tl["total"] * FPS))
    G.update(tl=tl, script=script, L=L, pal=pal, fonts=fonts, techs=techs, words=words, env=env,
             chunks=[R.caption_chunks(w, L.cap_words) for w in words], bg_styles=R.BG_STYLES[category])
    # settled frames (all reveals done) for the full safe-zone check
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

    # QA frame picks
    def tq(i, frac_of_dur):
        s = tl["scenes"][i]
        return int((s["start"] + s["dur"] * frac_of_dur) * FPS)
    types = [s["type"] for s in script["scenes"]]
    picks = [(tq(0, 0.55), "01_hook", "1 Hook / title")]
    for want in ("code", "flow", "compare", "terminal", "steps", "layers", "table", "bullets"):
        for i, ty in enumerate(types[1:-1], start=1):
            if ty == want and len(picks) < 5 and not any(p[1].endswith(f"_s{i + 1}") for p in picks):
                picks.append((tq(i, 0.9), f"{len(picks) + 1:02d}_{ty}_s{i + 1}", f"{len(picks) + 1} Scene {i + 1}: {ty}"))
    picks.append((tq(len(types) - 1, 0.9), f"{len(picks) + 1:02d}_recap", f"{len(picks) + 1} Recap"))
    # mouth open/closed probes for QA
    G["qa"] = {k: stem for k, stem, _ in picks}
    loud = int(np.argmax(env[: n_frames]))
    quiet = int(tl["scenes"][1]["start"] * FPS) + 2
    G["qa"][loud] = "mouth_open"; G["qa"][quiet] = "mouth_closed"
    if qa.exists():
        shutil.rmtree(qa)
    qa.mkdir(parents=True)
    G["qa_dir"] = qa

    # 6. render
    t0 = time.time()
    mp4 = out / "reel.mp4"
    viols = render_video(mp4, adir / "mix_v5.wav", n_frames)
    render_s = time.time() - t0
    print(f"render+encode: {render_s:.1f}s for {n_frames} frames")
    zone_ok = not viols
    (out / "safe_zone_report.json").write_text(json.dumps({"result": "PASS" if zone_ok else "FAIL",
                                                           "violations": viols[:200], "n": len(viols)}, indent=1))
    print("SAFE ZONE:", "PASS" if zone_ok else f"FAIL ({len(viols)}) e.g. {viols[:3]}")

    # 7. cover, caption, QA
    cov = CV.make_cover(out / "cover.png", L, pal, fonts, techs, script.get("cover_title", script["title"]),
                        script.get("cover_kicker", ""), category)   # 2026-10-06: no kicker by default (cover <= 3 words)
    print("COVER:", cov)
    cap_text, tags = write_caption(script, out, a.topic)
    contact_sheet(qa, [(stem, lab) for _, stem, lab in picks], qa / "contact_sheet.png", L)
    probe = ffprobe(mp4)
    dur = float(probe["format"]["duration"])
    vs = [s for s in probe["streams"] if s.get("width")][0]
    au = [s for s in probe["streams"] if s.get("sample_rate")]
    # sync: every caption chunk / highlight is derived from whisper word times; report max drift scene vs voice
    sync = []
    for i, s in enumerate(tl["scenes"]):
        last = words[i][-1]["e"] if words[i] else 0
        sync.append({"scene": i + 1, "voice_s": round(s["vdur"], 2), "scene_s": round(s["dur"], 2),
                     "last_word_end_s": round(last, 2), "tail_after_voice_s": round(s["dur"] - PRE - s["vdur"], 2)})
    mouth_corr = float(np.corrcoef(env[:n_frames], A.rms_envelope(voice, FPS)[:n_frames])[0, 1])
    checks = {
        "duration_s": round(dur, 2), "duration_ok": 30 <= dur <= 60, "video": vs, "audio": au,
        "spec_ok": vs["codec_name"] == "h264" and vs["r_frame_rate"] == "30/1" and bool(au) and au[0]["codec_name"] == "aac",
        "safe_zone": "PASS" if zone_ok else "FAIL", "cover": cov["result"], "code_checks": code_rep,
        "hashtags": tags, "scene_sync": sync, "mouth_env_corr": round(mouth_corr, 3),
        "voice": {"engine": vm["engine"], "voice": vm["voice"], "speed": vm["speed"], "wpm": round(wpm)},
    }
    # 2026-10-06 style QA: voice must be af_heart; the hook (scene 1 headline) fully drawn by t = 1.0 s
    _, ctx1 = render_frame(1.0)
    s0 = script["scenes"][0]
    heads = [r for r in ctx1.rec if r[2] == "heading"]
    if s0["type"] == "title":
        hook_ok = scene_at(1.0, tl) == 0 and len(heads) >= len((s0.get("headline") or s0.get("heading", "")).split())
    else:
        hook_ok = scene_at(1.0, tl) == 0 and len([r for r in ctx1.rec if r[2] != "caption"]) >= 2
    voice_ok = vm["voice"] == "af_heart"
    cover_ok = (out / "cover.png").exists() and cov["result"] == "PASS"
    vr = viral_report(script, cap_text)
    checks.update(voice_ok=voice_ok, hook_visible_by_1s=hook_ok, cover_ok=cover_ok, style="robot",
                  viral=vr, viral_ok=vr["ok"])
    # 2026-10-18 CD: first-frame topic+problem title card
    s0 = script["scenes"][0]
    ff_meta = {
        "text": (s0.get("headline") or s0.get("heading") or "").strip(),
        "text_at": s0.get("heading_at"),
        "kind": s0.get("type"),
        "no_fade": s0.get("heading_at") in (None, "", 0, 0.0),
        "dense_terminal": s0.get("type") in ("code", "terminal"),
    }
    (out / "build_summary.json").write_text(json.dumps({"first_frame": ff_meta}, indent=2) + "\n")
    try:
        from growth import first_frame_check as _ffc
        _ff = _ffc(str(mp4))
    except Exception as _e:
        _ff = {"fails": [f"first_frame_check error: {_e}"], "warns": [], "first_frame_ok": False}
    checks["first_frame"] = {**ff_meta, "fails": _ff.get("fails", []), "warns": _ff.get("warns", []),
                             "ok": bool(_ff.get("first_frame_ok"))}
    checks["first_frame_ok"] = bool(_ff.get("first_frame_ok"))
    qa_pass = (checks["duration_ok"] and checks["spec_ok"] and zone_ok and cover_ok and voice_ok and hook_ok
               and vr["ok"] and checks["first_frame_ok"])
    pr = subprocess.run([sys.executable, str(PIPELINE / "pacing_check.py"), str(mp4), "--json",
                         str(out / "pacing_report.json"), "--voice", str(adir / "voice_v5.wav")],
                        capture_output=True, text=True)
    checks["legacy_pacing_check"] = "PASS" if pr.returncode == 0 else "FAIL (v4 rule; v5 mandates 0.95 s scene gaps)"
    total_s = time.time() - t_start
    platform = a.platform or script.get("platform") or ""
    summary = {"builder": "build_reel_v5", "style": "robot", "platform": platform, "title": script["title"], "topic": a.topic, "techs": techs,
               "first_frame": ff_meta,
               "category": category, "palette": {k: pal[k] for k in ("primary", "accent", "third")},
               "fonts": fonts, "bg_styles": list(R.BG_STYLES[category]), "orientation": "horizontal" if a.horizontal else "vertical",
               "scenes": [s["type"] for s in script["scenes"]], "timeline": tl, "render_seconds": round(render_s, 1),
               "build_seconds": round(total_s, 1), "audio": mixrep, "checks": checks, "qa_pass": qa_pass,
               "warnings": warns}
    (out / "build_summary.json").write_text(json.dumps(summary, indent=2, default=str) + "\n")
    rel = folder
    md = f"""# PREBUILT READY — {folder.name}

**PLATFORM:** {({'instagram': 'Instagram only', 'facebook': 'Facebook only'}).get(platform, platform or 'UNSET')}
**Style:** robot (v5 mascot explainer; see `pipeline/STYLES.md`)
**Slot:** {script.get('slot') or a.slot or '-'}
**Status:** {'BUILD PASS' if qa_pass else 'BUILD FAIL'} — not published
**Topic:** {script['title']}
**Builder:** `pipeline/build_reel_v5.py` (v5 spec, `pipeline/v5/SPEC.md`)

| Field | Value |
|---|---|
| voice | {vm['engine']} `{vm['voice']}` (speed {vm['speed']}, ~{wpm:.0f} wpm) |
| duration | **{dur:.2f} s** ({len(tl['scenes'])} scenes: {', '.join(s['type'] for s in script['scenes'])}) |
| video | {vs['width']}x{vs['height']} {vs['codec_name']} {vs['r_frame_rate']} fps + {au[0]['codec_name'] if au else '-'} |
| theme | techs {', '.join(techs)} · primary {R.rgba(pal['primary'],1)[:3]} accent {R.rgba(pal['accent'],1)[:3]} · fonts {fonts['head'][0]} + {fonts['mono'][0]} · bg {'/'.join(R.BG_STYLES[category])} |

## Checks
- code checks: {', '.join(f"scene {c['scene']} {c['result']} {c['stdout']}" for c in code_rep) or 'no code'}
- safe zone: **{'PASS' if zone_ok else 'FAIL'}** · cover crop: **{cov['result']}** (title width {cov['title_width_frac']:.0%})
- duration 30-60 s: **{'PASS' if checks['duration_ok'] else 'FAIL'}** · H.264/AAC/30 fps: **{'PASS' if checks['spec_ok'] else 'FAIL'}**
- voice is af_heart: **{'PASS' if voice_ok else 'FAIL'}** · hook text visible by 1.0 s: **{'PASS' if hook_ok else 'FAIL'}** · qa_pass: **{str(qa_pass).lower()}**
- viral playbook text checks: **{'PASS' if vr['ok'] else 'FAIL'}** ({VC.summary_line(vr)}){''.join(chr(10) + '  - ' + f_ for f_ in vr['fails'])}
- scene = 0.25 s + voice + 0.7 s (voice-first timeline); captions 3 words + highlight from faster-whisper word times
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
    (out / "PREBUILT_READY.md").write_text(md)
    (out / "sources.txt").write_text("\n".join(script.get("sources", [])) + "\n")
    print(f"QA {'PASS' if qa_pass else 'FAIL'} — duration {dur:.2f}s, build {total_s:.0f}s total")
    if not qa_pass:
        (out / "PREBUILT_READY.md").rename(out / "BUILD_FAILED.md")
        sys.exit(1)


if __name__ == "__main__":
    main()
