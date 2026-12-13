"""tap-to-pay pre-render banner check: every banner/status label with start/end (s) vs board state + narration."""
import json, re
d = json.load(open("04_projects/remotion-studio/src/videos/tap-to-pay/data.json"))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
def t(sc, w, n=0): return [x for x in d["words"] if x["scene"] == sc and norm(x["text"]) == w][n]["start"]
S = {s["id"]: (s["start"], s["end"]) for s in d["scenes"]}
rows = [
 ("hook", "PAYS FROM 4 cm / SHOP NEVER SEES your card number; board 'ONE TAP · PAID', reader PAID ✓ loop", 0, S["hook"][1], "from frame 0; phone glides to reader every 2 s, PAID only while phone is at the reader"),
 ("problem", "'phone near reader'", S["problem"][0], t("problem","beep"), "phone slides in at 'hold'"),
 ("problem", "'paid ✓' + reader screen PAID ✓", t("problem","beep"), t("problem","stranger"), "'Beep. Paid.' spoken"),
 ("problem", "'stranger's reader' + STRANGER'S MACHINE, reader label NOT YOURS", t("problem","stranger"), S["question"][0], "'stranger' spoken"),
 ("problem", "'what if it saw this?' + card box 'YOUR CARD NUMBER ••••' (dim, from 'hold') -> 'IF IT GOT YOUR REAL CARD NUMBER 4000 1234 5678 9010'", t("problem","card"), t("problem","copied"), "'If it got your real card number' spoken"),
 ("problem", "COPY RISK (red, dark plate) + red COPY chip", t("problem","copied"), t("problem","safe"), "'copied' spoken"),
 ("problem", "SAFE? (amber plate)", t("problem","safe"), S["question"][0], "'safe' spoken"),
 ("question", "01-04 cards, 4 STEPS", S["question"][0], S["step1"][0], "4 STEPS at 'build'"),
 ("step1", "'weak radio field' -> 'NFC field' -> 'within 4 cm' -> 'card: no battery' -> 'field powers the card'", S["step1"][0], S["step2"][0], "each switches on its spoken word; 4 cm ruler at '4 centimeters'; NO BATTERY -> POWERED at 'powers'"),
 ("step2", "'phone wallet' -> 'token sent' -> 'shop sees token' -> 'real number at bank'", S["step2"][0], S["twist"][0], "token card lights at 'token'; SHOP at 'shop'; STAYS WITH THE BANK at 'bank'"),
 ("step2", "✗ NOT SENT (red plate) on real card number", t("step2","not"), S["twist"][0], "'does not send' spoken"),
 ("twist", "TOKEN COPIED (red) -> PAY WITH IT? (amber)", t("twist","copies"), S["step3"][0], "copy flies to thief at 'copies'; reader line at 'pay'"),
 ("step3", "'every tap' -> 'mixing' -> 'code made' -> 'one payment only'", S["step3"][0], t("step3","copied"), "inputs pop at amount/counter/random; code at 'short code'"),
 ("step3", "✗ COPY REJECTED (red plate)", t("step3","copied"), S["step4"][0], "'A copied code' spoken"),
 ("step3", "StampSlam USELESS (y 1110, right; header chip is in board top)", t("step3","useless"), S["step4"][0], "'useless' spoken"),
 ("step4", "'reader → bank' -> 'token + code' (at 'sends') -> 'at card network' -> 'token → real card' -> 'bank checks code' -> 'approved' -> '1–2 seconds'", S["step4"][0], S["save"][0], "dot moves reader->network at 'sends', swap row at 'swaps'"),
 ("step4", "lower card WAITING… -> CHECKING… (at 'checks') + code ✓ valid -> APPROVED; ALL IN 1–2 SECONDS", t("step4","checks"), S["save"][0], "APPROVED at 'approved', seconds at 'second'"),
 ("recap", "4 items + marks 1-4 + 'Four steps, that's tap to pay'", S["recap"][0], S["edge"][0], "marks at radio/token/one-time/bank"),
 ("edge", "EDGE CASE card; thief+reader slide in; CHARGE IT? (red plate)", S["edge"][0], S["cta"][0], "thief at 'thief'; red tag at 'charge'"),
 ("cta", "Guess how many taps this month? + Save/Share/Follow", S["cta"][0], d["durationInFrames"]/30, "comment box types at 'comment'"),
]
ok = True
for sc, lab, a, b, note in rows:
    if b - a < 1.0: ok = False; note += "  <1s HOLD"
    print(f"{sc:8s} {a:6.2f}-{b:6.2f}  {lab}  | {note}")
print("RESULT", "PASS" if ok else "CHECK")
