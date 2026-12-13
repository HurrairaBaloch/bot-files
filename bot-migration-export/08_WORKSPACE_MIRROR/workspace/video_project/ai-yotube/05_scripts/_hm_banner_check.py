"""hash-map pre-render banner check: every banner/status label with start/end (s) vs board state + narration."""
import json, re
d = json.load(open("04_projects/remotion-studio/src/videos/hash-map/data.json"))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def t(sc, w, n=0): return [x for x in d["words"] if x["scene"] == sc and norm(x["text"]) == w][n]["start"]
S = {s["id"]: (s["start"], s["end"]) for s in d["scenes"]}
rows = [
 ("hook", "NO SEARCH chip + cat->HASH->6 loop, '1 million / 1 step' card", 0, S["hook"][1], "from frame 0; dot flies to bucket 6 every 1.5 s"),
 ("problem", "'storing names' -> 'list ready'", S["problem"][0], t("problem","check"), "list rows pop in; 'list' spoken"),
 ("problem", "'checking 1 by 1' + counter N checks", t("problem","check"), S["question"][0], "counter starts at 1 when 'check' spoken, 1,000,000 at 'million checks'"),
 ("problem", "WAY TOO SLOW (dark plate)", t("problem","slow"), S["question"][0], "counter already 1,000,000"),
 ("question", "01-04 cards, 4 STEPS", S["question"][0], S["step1"][0], "4 STEPS at 'build'"),
 ("step1", "'numbered lockers' -> 'N buckets' -> '16 buckets'", S["step1"][0], S["step2"][0], "N = lit cells; 16 at '16 buckets'"),
 ("step2", "'hashing key' -> 'number ready' -> 'cat -> bucket 6'", S["step2"][0], S["step3"][0], "98262 shown at '98262'; bucket 6 lit + cat at 'bucket 6'"),
 ("step2", "'98262 % 16 =' row, '6' + remainder chip", t("step2","divide"), S["step3"][0], "row at 'Divide', 6 at 'remainder'"),
 ("step3", "get(cat) -> 'same number: 98262' -> 'jump to bucket 6' -> 'no searching'", S["step3"][0], S["twist"][0], "dot jumps at 'jumps'; FOUND: meow when dot lands"),
 ("step3", "StampSlam 1 STEP (bottom-right of board, off header chip)", t("step3","1step"), S["twist"][0], "'1 step' spoken"),
 ("twist", "'adding a key' -> 'two keys, one bucket?' -> SAME BUCKET: 6 (red)", S["twist"][0], S["step4"][0], "ape hashed '96790 % 16 = 6' before red state"),
 ("twist", "IS CAT LOST?", t("twist","lost"), S["step4"][0], "'lost' spoken"),
 ("step4", "'collision' -> 'short list' -> 'checks 2 keys, not 1 million'", S["step4"][0], S["save"][0], "cat+ape chain visible before 'only'"),
 ("step4", "'16 buckets' -> 'N of 16 filled' -> '12 of 16 = 75% full'", S["step4"][0], t("step4","32buckets"), "fill counts lit cells; 12 lit at '75% full'"),
 ("step4", "'32 buckets' -> 'lists stay short'", t("step4","32buckets"), S["save"][0], "grid redraws 8x4 at '32 buckets'; 12 keys spread"),
 ("recap", "marks 1-4 + 'Four steps'", S["recap"][0], S["edge"][0], "marks at buckets/hash/jumps/collisions"),
 ("edge", "IF ALL KEYS -> BUCKET 6 (red chain), HOW FAST NOW?", S["edge"][0], S["cta"][0], "chain grows at 'hash'; red tag at 'fast'"),
]
print(f'{"scene":8s} {"label":70s} {"start":>7s} {"end":>7s}  board/narration')
ok = True
for sc, lab, a, b, note in rows:
    if b - a < 1.0: ok = False; note += "  <1s HOLD"
    print(f"{sc:8s} {lab:70s} {a:7.2f} {b:7.2f}  {note}")
print("RESULT", "PASS" if ok else "CHECK")
