#!/usr/bin/env python3
"""neon_build — DEFAULT Reel template (neon_motion, data-driven). One spec.json per topic -> out/reel.mp4 + cover + gates.
Usage: python3 v4/formats/neon_build.py reels/<slug>/spec.json [--out out] [--reuse-audio]
Spec (see templates/neon_motion_example/spec.json):
 slug, title, stack, series, palette (neon_a..d), music (file in assets/music), speed (0.85),
 first_frame {text, kicker, sub, sub_at}, hook_spoken, cover {top, icon, bottom, bottom_color},
 scenes: [{id, text (narration), cap [[txt,colour],...], items: [component...]}]
 component: {type: tile|rowtile|window|line|bubble|chip|pill|arrow|bar|heading,
             x, y, at (s from scene start; 'f0.4' = fraction of scene), until ('scene'|'next'|s), anim, dur, draw,
             fail {at, color} (turns colour + shake + particles), pulse (s) ... type-specific args}
Variety (enforced vs neon-history.json): palette, music, opener window kind (scene[0] items' window kind or 'flow'), layout tag.
"""
import json, math, subprocess, sys, hashlib, shutil, argparse, datetime
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
HERE = Path(__file__).resolve().parent; PIPE = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(PIPE))
import neon_lib as L
FPS = 30; LEAD, GAP = 0.15, 0.35
HIST = PIPE.parent / "neon-history.json"

def T(v, st, dur):
    if isinstance(v, str) and v.startswith("f"): return st + float(v[1:]) * dur
    return st + float(v)

def sprite(c):
    k = c["type"]
    if k == "tile": return L.ftile(c.get("color", "a"), c.get("w", 240), c.get("h", 240), c.get("icon"), c.get("label", ""), c.get("size", 34))
    if k == "rowtile": return L.rowtile(c.get("color", "a"), c.get("w", 940), c.get("h", 180), c.get("icon", "check"), c["label"], max(70, c.get("size", 74)))
    if k == "window": return L.window(c.get("kind", "terminal"), c.get("w", 940), c.get("h", 420), c.get("color", "a"), c.get("title", ""))
    if k == "line": return L.tline([tuple(r) for r in c["runs"]], c.get("size", 50), c.get("font", "mono"), c.get("wt", 700))
    if k == "heading": return L.heading([tuple(r) for r in c["runs"]], c.get("size", 120), c.get("maxw", 960))
    if k == "bubble": return L.bubble(c["text"], c.get("w", 700), c.get("color", "b"), c.get("side", "left"), c.get("size", 40))
    if k == "chip": return L.chip(c["n"], c["text"], c.get("color", "a"), c.get("size", 50))
    if k == "pill": return L.rpill([tuple(r) for r in c["runs"]], c.get("color", "bad"), c.get("size", 64), c.get("font", "mono"), c.get("filled", True))
    if k == "bar": return L.bar(c.get("w", 120), c["h"], c.get("color", "a"))
    if k == "arrow":
        (x0, y0), (x1, y1) = c["from"], c["to"]
        if abs(y1 - y0) < abs(x1 - x0):
            im = L.seg(abs(x1 - x0), c.get("color", "white"), True, c.get("th", 8))
            return im if x1 > x0 else L.flip_h(im)
        im = L.seg(abs(y1 - y0), c.get("color", "white"), False, c.get("th", 8))
        return im if y1 > y0 else L.flip_v(im)
    raise ValueError(k)

def elements(spec, starts, durs, total):
    E, FX = [], []; n = len(spec["scenes"])
    ends = [starts[i + 1] + 0.3 if i + 1 < n else total + 5 for i in range(n)]
    for i, sc in enumerate(spec["scenes"]):
        st, du = starts[i], durs[i]
        if i == 0: st = 0.0  # frame 0 already shows the opener
        cap = L.heading([tuple(r) for r in sc["cap"]], sc.get("cap_size", 84))
        E.append(L.El(cap, 540, 215, st, ends[i], "static" if i == 0 else "slide", 0.4))
        for c in sc["items"]:
            t0 = T(c.get("at", 0), st, du)
            u = c.get("until", "scene"); t1 = ends[i] if u == "scene" else (total + 5 if u == "end" else T(u, st, du))
            spr = sprite(c)
            if c["type"] == "arrow":
                (x0, y0), (x1, y1) = c["from"], c["to"]; horiz = abs(y1 - y0) < abs(x1 - x0)
                draw = ("h" if x1 > x0 else "hr") if horiz else ("v" if y1 > y0 else "vu")
                E.append(L.El(spr, (x0 + x1) / 2, (y0 + y1) / 2, t0, t1, "static", c.get("dur", 0.5), draw=draw)); continue
            alt = shake = alt_t = None
            if "fail" in c:
                alt_t = T(c["fail"]["at"], st, du); shake = (alt_t, 0.35)
                fc = dict(c); fc["color"] = c["fail"].get("color", "bad")
                if "label_fail" in c: fc["label"] = c["label_fail"]
                if "runs_fail" in c: fc["runs"] = c["runs_fail"]
                alt = sprite(fc)
                if c["fail"].get("particles", True):
                    FX.append((lambda a, x, y: (lambda fr, t: L.particles(fr, a, t, "bad", x, y)))(alt_t, c["x"], c["y"]))
            draw = c.get("draw")
            if draw == "type": draw = max(1, len("".join(r[0] for r in c.get("runs", [["x"]]))))
            anim = c.get("anim", "pop" if c["type"] in ("tile", "pill", "chip", "rowtile") else "slide")
            if c["type"] == "bar": draw, anim = "vu", "static"
            E.append(L.El(spr, c["x"], c["y"], t0, t1, anim, c.get("dur", 0.45 if draw is None else 1.0), draw=draw,
                          alt=alt, alt_t=alt_t, shake=shake or (tuple(c["shake"]) if "shake" in c else None), pulse=c.get("pulse")))
    return E, FX

def cover(spec, path):
    cv = spec["cover"]; L.set_palette(spec.get("palette", "neon_a"))
    fr = Image.new("RGBA", (L.W * L.SS, L.H * L.SS), (0, 0, 0, 255))
    acc = L.col(cv.get("color", "e"))
    g = Image.new("RGBA", fr.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([280, 1100, 1880, 2700], fill=acc + (50,))
    fr.alpha_composite(g.filter(ImageFilter.GaussianBlur(220)))
    els = [L.El(L.heading([(cv["top"], cv.get("color", "e"))], 230, 980), 540, 330, 0, anim="static"),
           L.El(L.heading([(cv.get("sub", ""), "white")], 64, 900), 540, 560, 0, anim="static"),
           L.El(L.ftile(cv.get("color", "e"), 400, 400, cv.get("icon", "js"), ""), 540, 960, 0, anim="static"),
           L.El(L.heading([(w, c) for w, c in cv["bottom"]], 220, 980), 540, 1380, 0, anim="static")]
    if cv.get("pill"): els.append(L.El(L.rpill([(cv["pill"], None)], "bad", 70), 540, 1600, 0, anim="static"))
    for e in els: e.render(fr, 0)
    out = fr.resize((L.W, L.H), Image.LANCZOS); out.alpha_composite(L.vignette()); out.convert("RGB").save(path)

def voice(spec, R, reuse):
    adir = R / "audio"; vj = adir / "voice.json"
    if not (reuse and vj.exists()):
        adir.mkdir(parents=True, exist_ok=True)
        (adir / "texts.json").write_text(json.dumps([s["text"] for s in spec["scenes"]]))
        subprocess.run([sys.executable, str(HERE / "neon_voice.py"), str(adir / "texts.json"), str(adir), str(spec.get("speed", 0.85))], check=True)
    return json.loads(vj.read_text())

def mix(spec, R, v, starts, total, E, reuse):
    adir = R / "audio"
    if reuse and (adir / "mix.wav").exists(): return adir / "mix.wav"
    sys.path.insert(0, str(PIPE / "v5")); import audio as A
    sr = 24000; m = np.zeros(int(total * sr) + sr, np.float32)
    for st, s in zip(starts, v["scenes"]):
        x = A.read_wav(Path(s["file"])); i = int(st * sr); m[i:i + len(x)] += x
    def load(p):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout
        return np.frombuffer(r, np.float32)
    lib = {"pop": load(PIPE / "assets/sfx_v4/digital/pop.wav") * .18, "whoosh": load(PIPE / "assets/sfx/whoosh.wav") * .12, "bad": load(PIPE / "assets/sfx_v4/digital/bad.wav") * .22}
    ev = sorted([(e.t0, "pop" if e.anim == "pop" else "whoosh") for e in E if e.t0 > .05] + [(e.alt_t, "bad") for e in E if e.alt_t])
    last = -9
    for ts, k in ev:
        if ts - last < .25: continue
        last = ts; x = lib[k]; i = int(ts * sr); n = min(len(x), len(m) - i); m[i:i + n] += x[:n]
    bed = load(PIPE / "assets/music" / spec.get("music", "lofi_chill_86bpm.wav")); bed = np.tile(bed, int(len(m) / len(bed)) + 1)[:len(m)]
    bed = bed / (np.sqrt((bed ** 2).mean()) + 1e-9) * .012
    idx = np.arange(len(m)); m += bed * np.minimum(1, np.minimum(idx / sr / .5, (len(m) - idx) / sr / 1.))
    A.write_wav(adir / "mix_raw.wav", m[:int(total * sr)] / max(1, np.abs(m).max() / .95), sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(adir / "mix_raw.wav"), "-af",
                    "acompressor=threshold=-24dB:ratio=4:attack=3:release=60:makeup=3,loudnorm=I=-14:TP=-1:LRA=6", "-ar", "48000", str(adir / "mix.wav")], check=True)
    return adir / "mix.wav"

def variety_check(spec):
    h = json.loads(HIST.read_text()) if HIST.exists() else []
    if not h: return []
    last = h[-1]; warns = []
    for k in ("palette", "music", "opener", "layout"):
        if spec.get(k) and spec.get(k) == last.get(k): warns.append(f"variety: {k}={spec.get(k)} same as previous neon Reel ({last.get('slug')})")
    return warns

def gates(mp4, hook):
    import growth as G, empty_frame_check as EF
    r = {"first_frame_check": G.first_frame_check(mp4), "tech_spelling_check": G.tech_spelling_check(mp4),
         "early_payoff_check": G.early_payoff_check(mp4), "empty_frame_check": EF.check(mp4)}
    p = subprocess.run([sys.executable, str(PIPE / "pacing_check.py"), mp4, "--json", str(Path(mp4).with_name("pacing_report.json"))], capture_output=True, text=True)
    r["pacing_check"] = {"fails": [] if p.returncode == 0 else [p.stdout[-300:]]}
    return r

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--out", default="out"); ap.add_argument("--reuse-audio", action="store_true")
    ap.add_argument("--no-history", action="store_true"); a = ap.parse_args()
    sp = Path(a.spec).resolve(); spec = json.loads(sp.read_text()); R = sp.parent; out = R / a.out; out.mkdir(parents=True, exist_ok=True)
    L.set_palette(spec.get("palette", "neon_a"))
    warns = variety_check(spec)
    v = voice(spec, R, a.reuse_audio)
    durs = [s["dur"] for s in v["scenes"]]; starts = []; t = LEAD
    for d in durs: starts.append(t); t += d + GAP
    total = round(t + 0.6, 2)
    E, FX = elements(spec, starts, durs, total)
    wav = mix(spec, R, v, starts, total, E, a.reuse_audio)
    n = int(total * FPS); mp4 = out / "reel.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{L.W}x{L.H}", "-r", str(FPS), "-i", "-", "-i", str(wav),
                          "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                          "-movflags", "+faststart", str(mp4)], stdin=subprocess.PIPE)
    for f in range(n): p.stdin.write(L.compose(E, f / FPS, FX).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    segs = [{"id": s["id"], "start": round(st, 2), "end": round(st + d, 2)} for s, st, d in zip(spec["scenes"], starts, durs)]
    ff = dict(spec["first_frame"]); ff.setdefault("kind", "title"); ff["text_at"] = None
    (out / "build_summary.json").write_text(json.dumps({"format": "neon_motion", "builder": "v4/formats/neon_build.py", "spec": str(sp), "voice": "af_heart",
        "speed": v.get("speed"), "palette": spec.get("palette"), "music": spec.get("music"), "opener": spec.get("opener"), "layout": spec.get("layout"),
        "first_frame": ff, "segments": segs, "duration": total, "supersample": L.SS}, indent=1))
    (R / "script.txt").write_text("\n".join(s["text"] for s in spec["scenes"]) + "\n")
    (out / "hook.txt").write_text(spec.get("hook_onscreen", spec["first_frame"]["text"]) + "\n")
    tl = {"segments": [{"id": s["id"], "start": round(st, 2), "end": round(st + vs["dur"], 2),
                        "words": [[round(st + w["s"], 2), round(st + w["e"], 2), w["w"]] for w in vs["words"]]}
                       for s, st, vs in zip(spec["scenes"], starts, v["scenes"])]}
    (R / "audio" / "timeline.json").write_text(json.dumps(tl, indent=1))
    cover(spec, out / "cover.png")
    g = gates(str(mp4), spec.get("hook_spoken", ""))
    fails = [f for k, r in g.items() for f in r.get("fails", [])]
    bs = json.loads((out / "build_summary.json").read_text())
    bs.update({"gates": {k: ("PASS" if not r.get("fails") else r["fails"]) for k, r in g.items()}, "gate_pass": not fails, "variety_warns": warns,
               "sha256": hashlib.sha256(mp4.read_bytes()).hexdigest()})
    (out / "build_summary.json").write_text(json.dumps(bs, indent=1))
    if not a.no_history and not fails:
        h = json.loads(HIST.read_text()) if HIST.exists() else []
        h.append({k: spec.get(k) for k in ("slug", "palette", "music", "opener", "layout")} | {"at": datetime.datetime.now().isoformat(timespec="minutes")})
        HIST.write_text(json.dumps(h, indent=1))
    print(json.dumps({"mp4": str(mp4), "duration": total, "gate_pass": not fails, "fails": fails, "variety_warns": warns, "sha256": bs["sha256"]}, indent=1))
    sys.exit(0 if not fails else 1)

if __name__ == "__main__":
    main()
