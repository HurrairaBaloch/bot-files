"""bluetooth pre-render banner check: every banner/status label with start/end (s) vs board state + narration."""
import json, re
d = json.load(open("04_projects/remotion-studio/src/videos/bluetooth/data.json"))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def t(sc, w, n=0): return [x for x in d["words"] if x["scene"] == sc and norm(x["text"]) == w][n]["start"]
S = {s["id"]: (s["start"], s["end"]) for s in d["scenes"]}
rows = [
 ("hook", "card '1,600 times / a second'; board 'NOW ON CHANNEL nn' (cycles with the lit bar)", 0, S["hook"][1], "from frame 0; label number always = lit channel bar"),
 ("problem", "'case opens'", S["problem"][0], t("problem","pop"), "'You open the case' spoken; lid lifts at 'open'"),
 ("problem", "'earbuds found' + phone shows My Earbuds", t("problem","pop"), t("problem","music"), "'Pop. Your phone shows your earbuds'"),
 ("problem", "'music plays' + ♪ PLAYING + waves", t("problem","music"), t("problem","wires"), "'Music plays'"),
 ("problem", "NO WIRES (amber plate) + wire-off icon", t("problem","wires"), t("problem","stay"), "'no wires' spoken"),
 ("problem", "THE ROOM · 6 OTHER PHONES (6 phone icons pop)", t("problem","phones"), S["question"][0], "'full of other phones' spoken"),
 ("problem", "STAY TOGETHER? (amber plate)", t("problem","stay"), S["question"][0], "'stay together' spoken"),
 ("question", "01-04 cards, 4 STEPS", S["question"][0], S["step1"][0], "4 STEPS at 'build'"),
 ("step1", "'who is near?' -> 'phone searches' -> 'pairing mode' -> 'earbuds answer' -> 'shown in a list'", S["step1"][0], S["step2"][0], "search icon at 'search'; PAIRING MODE label at 'pairing'; bubble at 'answer'; list at 'shows'"),
 ("step1", "bubble \"I'm here: My Earbuds\"", t("step1","answer"), S["step2"][0], "'answer with their name'"),
 ("step2", "'not paired yet' -> 'tap connect' -> 'shared secret key' -> 'pairing' -> 'key saved' -> 'auto reconnect'", S["step2"][0], S["twist"][0], "CONNECT pressed at 'tap'; key 7F3A 91C2 5B0D at 'secret key'; KEY SAVED rows at 'save'"),
 ("step2", "NEXT TIME: RECONNECT ON THEIR OWN", t("step2","reconnect"), S["twist"][0], "'they reconnect on their own'"),
 ("twist", "SAME BAND (amber) [Wi-Fi red bars + icon from 'Wi-Fi', microwave from 'microwave']", t("twist","same"), t("twist","cut"), "'use the same radio band'"),
 ("twist", "MUSIC CUT OUT? (red plate) + 'Why doesn't it cut out?'", t("twist","cut"), S["step3"][0], "'why doesn't your music cut out'"),
 ("step3", "'one radio band' -> '79 channels' -> '1,600 hops a second' -> 'same hop pattern' -> 'busy ones skipped'", S["step3"][0], S["step4"][0], "79-channel plate at '79 channels'; '1,600 times' card text hidden until spoken; hopping starts at '1,600 times'; red busy bars + safe hops at 'skipped'"),
 ("step3", "StampSlam SKIPPED (y 1185, right, below board; no banner covered)", t("step3","skipped"), S["step4"][0], "'get skipped'"),
 ("step4", "'your music' -> 'music → packets' -> 'check code' -> '✗ P4 BROKEN' -> 'sent again' -> 'usually no gap'", S["step4"][0], S["save"][0], "packets pop at 'cut'; ✓ OK tags at 'check'; P4 red at 'broken' -> ✓ at 'again'"),
 ("step4", "P4 sent again on the next hop", t("step4","again"), S["save"][0], "'sent again on the next hop'"),
 ("step4", "MOST OF THE TIME: NO GAP", t("step4","never"), S["save"][0], "'you never hear a gap' (shows at 'never')"),
 ("save", "SAVE THIS for your next interview + 4 step tiles", S["save"][0], S["recap"][0], "'Save this for your next interview'"),
 ("recap", "4 items + marks 1-4 + 'Four steps, that's Bluetooth'", S["recap"][0], S["edge"][0], "marks at asks/secret/hop/packets"),
 ("edge", "EDGE CASE card; PHONE · ROOM 2 at 'another'; WALL at 'wall'; STILL PLAYING? at 'playing'", S["edge"][0], S["cta"][0], "each on its spoken word"),
 ("cta", "Guess how many Bluetooth devices? + Save/Share/Follow", S["cta"][0], d["durationInFrames"]/30, "comment box types at 'comment'"),
]
ok = True
for sc, lab, a, b, note in rows:
    if b - a < 1.0: ok = False; note += "  <1s HOLD"
    print(f"{sc:8s} {a:6.2f}-{b:6.2f}  {lab}  | {note}")
four = t("recap", "foursteps"); print("recap 'Four steps' at", four, "-> full brightness until", S["edge"][0], round(S["edge"][0]-four,2), "s")
print("RESULT", "PASS" if ok else "CHECK")
