#!/usr/bin/env python3
"""Long #01 shot plan -> timeline.json. Cuts anchor on spoken phrases (from audio/timings.json),
long beats are split into ~3.5s shots that reuse a still with different crops / Ken Burns moves."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "audio" / "timings.json").read_text()); W = T["words"]; DUR = T["duration"]
norm = lambda s: re.sub(r"[^a-z0-9']", "", s.lower())
def at(phrase, after=0.0):
    toks = [norm(x) for x in phrase.split()]
    for i in range(len(W)):
        if W[i]["start"] < after: continue
        if all(i + k < len(W) and norm(W[i + k]["w"]) == toks[k] for k in range(len(toks))):
            return max(0.0, W[i]["start"] - 0.12)
    raise SystemExit(f"anchor not found: {phrase}")
WARM = {"tint": "rgba(255,186,120,0.55)", "brightness": 1.18, "saturate": 1.1}
def v(asset, motion="push-in", zoom=1.0, origin="50% 50%", amt=0.08, **kw):
    d = {"asset": f"assets/{asset}.jpg", "motion": motion, "zoom": zoom, "origin": origin, "motionAmount": amt}; d.update(kw); return d
# (anchor phrase, [variants], transition)
BEATS = [
 ("He had the match the whole", [v("s25_hook_strike", "push-in", 1.0, "50% 55%", 0.12)], "cut"),
 ("He sat in a cold room", [v("s03_cabin_dusk", "push-in", 1.0, "40% 45%", 0.08), v("s29_dark_window", "push-in", 1.0, "55% 50%", 0.08)], "cut"),
 ("The fire was never", [v("s01_match_cu", "push-in", 1.0, "35% 55%", 0.10)], "cut"),
 ("Once there was", [v("s03_cabin_dusk", "pan-right", 1.45, "38% 42%", 0.06), v("s04_eli_blanket_wide", "push-in", 1.0, "40% 40%")], "cut"),
 ("Every night his breath", [v("s05_eli_closeup", "drift", 1.05, "50% 40%", 0.06), v("s27_frost", "push-in", 1.0, amt=0.10)], "cut"),
 ("In the corner stood", [v("s06_matchbox", "pan-left", 1.0, amt=0.08), v("s11_dark_stove", "push-in", 1.5, "82% 62%", 0.06)], "cut"),
 ("He had everything he needed", [v("s04_eli_blanket_wide", "push-out", 1.0, "60% 50%", 0.10)], "cut"),
 ("But Eli sat under", [v("s07_eli_staring", "push-in", 1.0, "40% 40%"), v("s26_clock", "push-in", 1.0, "55% 45%", 0.08)], "cut"),
 ("I will light it when", [v("s05_eli_closeup", "push-in", 1.15, "50% 55%", 0.08), v("s28_table_still_life", "pan-right", 1.0, amt=0.07), v("s10_almost_stands", "drift", 1.5, "42% 30%", 0.06)], "cut"),
 ("So he waited for a feeling", [v("s27_frost", "push-in", 1.2, "50% 50%", 0.12), v("s29_dark_window", "push-in", 1.3, "55% 50%", 0.08)], "cut"),
 ("The matches stayed in the box", [v("s06_matchbox", "push-in", 1.7, "52% 42%", 0.08)], "cut"),
 ("Days turned into weeks", [v("s26_clock", "push-in", 1.3, "55% 40%", 0.08), v("s27_frost", "pan-left", 1.3, amt=0.06)], "crossfade"),
 ("He read about the perfect", [v("s08_eli_reading", "push-in", 1.0, "40% 45%")], "crossfade"),
 ("He watched the smoke", [v("s09_smoke_window", "pan-right", 1.0, amt=0.07), v("s09_smoke_window", "push-in", 1.7, "75% 55%", 0.06)], "cut"),
 ("Some mornings he almost", [v("s10_almost_stands", "push-in", 1.0, "40% 45%"), v("s28_table_still_life", "push-in", 1.4, "25% 70%", 0.06)], "cut"),
 ("And still there was no flame", [v("s02_match_stove", "push-in", 1.05, "40% 70%", 0.08)], "cut"),
 ("If you have been waiting", [v("s11_dark_stove", "push-in", 1.0, "86% 62%", 0.14)], "crossfade"),
 ("One evening Eli walked", [v("s12_walk_down", "pan-right", 1.0, amt=0.08), v("s12_walk_down", "push-in", 1.6, "33% 30%", 0.06)], "cut"),
 ("Through a neighbor's window", [v("s13_orange_window_m", "push-in", 1.0, "40% 50%", 0.10), v("s13_orange_window_m", "push-in", 1.8, "38% 52%", 0.08)], "cut"),
 ("A woman named Mara", [v("s14_mara_door", "push-in", 1.0, "60% 45%", 0.07)], "cut"),
 ("Eli asked her", [v("s14_mara_door", "pan-left", 1.5, "28% 35%", 0.06), v("s14_mara_door", "push-in", 1.5, "72% 38%", 0.06), v("s14_mara_door", "push-out", 1.0, amt=0.08)], "cut"),
 ("Mara smiled and held up", [v("s16b_burnt_match", "push-in", 1.0, "45% 40%", 0.08)], "cut"),
 ("I didn't find a feeling", [v("s15_kitchen", "push-in", 1.0, "50% 45%", 0.07), v("s16b_burnt_match", "drift", 1.4, "62% 35%", 0.06)], "cut"),
 ("The warmth came after", [v("s15_kitchen", "push-in", 1.6, "46% 58%", 0.08)], "cut"),
 ("Eli walked home slower", [v("s17_walk_home", "pan-left", 1.0, amt=0.08), v("s17_walk_home", "push-in", 1.6, "70% 35%", 0.06)], "cut"),
 ("Only one thing had changed", [v("s18_realize", "push-in", 1.35, "50% 22%", 0.06), v("s18_realize", "drift", 1.45, "48% 25%", 0.06)], "cut"),
 ("The feeling was not the key", [v("s06_matchbox", "push-in", 1.45, "52% 45%", 0.08)], "cut"),
 ("The match was", [v("s02_match_stove", "push-in", 1.4, "40% 75%", 0.10)], "cut"),
 ("That night his hands", [v("s19_open_box", "push-in", 1.0, "50% 50%", 0.08), v("s29_dark_window", "push-in", 1.2, "55% 50%", 0.06), v("s19_open_box", "drift", 1.2, "50% 45%", 0.06)], "cut"),
 ("and struck it", [v("s20b_strike", "push-in", 1.0, "55% 50%", 0.10)], "cut"),
 ("Almost nothing", [v("s20b_strike", "push-in", 1.6, "55% 45%", 0.10)], "cut"),
 ("He fed it a little wood", [v("s21_feed_fire", "push-in", 1.0, "65% 60%", 0.08), v("s21_feed_fire", "pan-left", 1.6, "75% 60%", 0.06)], "cut"),
 ("Slowly the dark room", [v("s22_warm_room", "push-out", 1.0, "60% 50%", 0.08, grade=WARM)], "crossfade"),
 ("And then only then", [v("s22_warm_room", "push-in", 1.6, "35% 30%", 0.08, grade=WARM)], "cut"),
 ("The warmth did not arrive", [v("s23b_fire_cu", "push-in", 1.3, "78% 45%", 0.08), v("s20b_strike", "drift", 1.25, "50% 40%", 0.06)], "cut"),
 ("This is the part most", [v("s23b_fire_cu", "pan-right", 1.35, "80% 50%", 0.06), v("s22_warm_room", "push-in", 1.0, grade=WARM), v("s21_feed_fire", "push-in", 1.9, "80% 62%", 0.06),
   v("s16b_burnt_match", "push-in", 1.5, "40% 35%", 0.06), v("s24_cabin_warm", "pan-left", 1.2, "40% 45%", 0.06), v("s19_open_box", "push-in", 1.25, "52% 50%", 0.06),
   v("s23b_fire_cu", "push-in", 1.7, "70% 40%", 0.06), v("s02_match_stove", "push-in", 1.0, "40% 70%", 0.08)], "cut"),
 ("The feeling comes after the fire", [v("s22_warm_room", "push-in", 1.05, "45% 45%", 0.06, grade=WARM)], "cut"),
 ("The match was in your hand", [v("s20b_strike", "push-in", 1.15, "50% 40%", 0.08)], "cut"),
 ("Light it first", [v("s23b_fire_cu", "push-in", 1.3, "75% 40%", 0.08)], "cut"),
 ("If this story found you", [v("s24_cabin_warm", "push-out", 1.0, "40% 45%", 0.14)], "crossfade"),
]
anchors = []
after = 0.0
for ph, vs, tr in BEATS:
    t = at(ph, after) if anchors else 0.0
    anchors.append((t, vs, tr)); after = t + 0.01
scenes = []
for i, (t, vs, tr) in enumerate(anchors):
    end = anchors[i + 1][0] if i + 1 < len(anchors) else DUR
    L = end - t
    import math
    n = max(1, math.ceil(L / 4.0))
    while L / n > 4.0: n += 1
    for k in range(n):
        s0 = t + L * k / n; s1 = t + L * (k + 1) / n
        var = dict(vs[k % len(vs)])
        if k >= len(vs):  # reused variant inside the same beat: change move so it reads as a new shot
            var["motion"] = {"push-in": "push-out", "push-out": "push-in", "pan-left": "pan-right", "pan-right": "pan-left", "drift": "push-in"}[var["motion"]]
            var["zoom"] = round(var.get("zoom", 1) * 1.12, 3)
        sc = {"id": f"c{len(scenes)+1:02d}", "start": round(s0, 3), "end": round(s1, 3), "kind": "image",
              "transition": (tr if k == 0 else "cut"), "transitionDur": 0.37, "dim": 0.0}
        sc.update(var); scenes.append(sc)
scenes[0]["transition"] = "cut"
recap = at("The feeling comes after the fire"); m2 = at("The match was in your hand", recap); l3 = at("Light it first", m2)
cta = at("If this story found you"); tell = at("And tell me in the comments", cta)
hook_end = at("He just never struck it")
titles = [
 {"text": "HE HAD THE MATCH | THE WHOLE TIME.", "style": "kinetic", "size": 150, "start": 0.15, "end": round(hook_end - 0.05, 2), "emphasis": ["MATCH"], "hideCaptions": True},
 {"text": "THE FEELING COMES AFTER THE FIRE.|THE MATCH WAS IN YOUR HAND THE WHOLE TIME.|LIGHT IT FIRST.", "style": "card", "size": 84,
  "start": round(recap, 2), "end": round(cta - 0.15, 2), "emphasis": ["FIRE", "MATCH", "LIGHT"], "hideCaptions": True,
  "lineStarts": [0, round(m2 - recap, 2), round(l3 - recap, 2)]},
 {"text": "SUBSCRIBE FOR THE NEXT STORY|WHAT HAVE YOU BEEN WAITING TO FEEL READY FOR?", "style": "card", "size": 80,
  "start": round(cta + 0.1, 2), "end": round(DUR, 2), "emphasis": ["SUBSCRIBE", "READY"], "hideCaptions": True,
  "lineStarts": [0, round(tell - cta - 0.1, 2)]},
]
tl = {"fps": 30, "width": 1920, "height": 1080, "duration": round(DUR, 3), "audio": "audio/master.wav",
      "style": {"captionBottom": 150, "captionSize": 56, "titleCase": True, "wordPop": False, "captionFont": "MontserratSemi", "captionStroke": 10,
                "vignette": 0.5, "scrim": 0.42, "gold": "#F5B700", "grain": 0.07},
      "scenes": scenes, "titles": titles}
(ROOT / "timeline.json").write_text(json.dumps(tl, indent=1))
lens = [s["end"] - s["start"] for s in scenes]
print(f"{len(scenes)} shots, {len(scenes)/(DUR/60):.1f} cuts/min, min {min(lens):.2f}s max {max(lens):.2f}s, unique stills {len({s['asset'] for s in scenes})}")
