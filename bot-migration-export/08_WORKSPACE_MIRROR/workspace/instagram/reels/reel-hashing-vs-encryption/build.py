#!/usr/bin/env python3
"""2026-10-07 ig_10:00 (INSTAGRAM ONLY): Hashing vs encryption for passwords. Style QUIZ (v4 versus, Kokoro af_heart 0.82).
Plan copied from calendar-v2-progress.json -> style_rotation.schedule['2026-10-07']['ig_10:00'].
    /workspace/.venv-ig/bin/python reels/reel-hashing-vs-encryption/build.py --style quiz --platform instagram [--plan | --preview t1,t2]
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    # Spoken hook (hook_options[0], 21 words) spans the first 2 segments; on-screen text uses other words.
    R.Segment("hook", "You store passwords for your app. Hash them or encrypt them?",
              R.Big("ONE-WAY\nOR\nREVERSIBLE?", kicker="SECURITY QUIZ", sub="A OR B?", sub_at="Hash")),
    R.Segment("stakes", "Pick wrong, and one breach can expose every user's password.",
              R.Big("1 LEAK", kicker="THE COST", sub="ALL LOGINS OUT", sub_at="expose")),
    R.Segment("options", "Option A: hash them. Option B: encrypt them with a secret key.",
              R.Versus("HASH", "ENCRYPT", a_sub="ONE-WAY", b_sub="KEY UNDOES IT", a_label="OPTION",
                       b_label="OPTION", question="WHICH ONE?", a_at="hash", b_at="encrypt")),
    R.Segment("encrypt", "Encryption is reversible. Whoever gets the key gets every password back, "
                         "and that key often sits on the same server.",
              R.Steps(["encrypted DB leaks", "+ the key", "= every password", "key on same server"],
                      at=["reversible", "key", "back", "sits"], title="REVERSIBLE", good=False)),
    R.Segment("answer", "Answer: A. A hash is one-way. At login, you hash the attempt and compare. "
                        "Right password, true. Wrong one, false.",
              R.Code(['def hash_pw(pw, salt):',
                      '    return scrypt(pw, salt=salt,',
                      '                  n=2**14, r=8, p=1)',
                      'stored = hash_pw(b"hunter2", salt)',
                      'guess = hash_pw(b"hunter2", salt)',
                      'ok = compare_digest(guess, stored)'],
                     file="login.py", lang="python", focus=6, focus_at="compare",
                     marks=[(2, "good", "one-way"), (5, "good", "attempt")],
                     output=["right password -> True", "wrong password -> False"], output_at="Right",
                     label="NO WAY BACK", label_at="Wrong", label_tone="good")),
    R.Segment("rule", "Use a slow hash with a unique salt. OWASP says Argon2id first, and bcrypt or scrypt are fine too.",
              R.Steps(["slow hash + salt", "Argon2id first", "bcrypt or scrypt OK"], at=["salt", "Argon2id", "bcrypt"],
                      title="OWASP SAYS")),
    R.Segment("tell", "The tell: if a site can email you your old password, it never hashed it.",
              R.Big("FORGOT\nPASSWORD?", kicker="THE TELL", text_at="email", sub="SENT BACK = NOT HASHED",
                    sub_at="never", tone="info")),
    # ONE spoken CTA, then the last line (loop_line, split over 2 beats) loops back into the hook.
    R.Segment("sum", "A hash shreds, encryption locks.",
              R.Cta("HASH = SHRED\nENCRYPT = LOCK")),
    R.Segment("cta", "Save this for your next security review.",
              R.Big("SAVE\nTHIS", kicker="SECURITY REVIEW", sub="FOR YOUR NEXT AUDIT", sub_at="security")),
    R.Segment("fix", "Hash with Argon2id, never encrypt.",
              R.Big("ARGON2ID", kicker="THE FIX", sub="NO KEY TO STEAL", sub_at="never")),
    R.Segment("loop", "Now ask your team the same question:",
              R.Big("HASH OR\nENCRYPT?", kicker="YOUR TEAM", sub="ASK THEM", sub_at="team")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Hashing vs encryption for passwords",
    seo_topic="hashing vs encryption password storage argon2id bcrypt security",
    search_phrase="hashing vs encryption",
    caption_line1="Hashing vs encryption for passwords: which one your login should use",
    caption_cta="Save this for your next security review.",     # ONE CTA; @bytecodemedia is appended as a plain mention
    caption_question="",
    alt_text="Split-screen quiz: should an app hash or encrypt stored passwords? Encryption is reversible, so anyone "
             "with the key gets every password back. Hashing is one-way: a Python scrypt demo hashes the login "
             "attempt and compares it, printing True for the right password and False for the wrong one. OWASP "
             "recommends Argon2id first, with bcrypt or scrypt also acceptable, plus a unique salt per user.",
    hook={"options": [
        {"formula": "mistake + cost", "spoken": "You store passwords for your app. Hash them or encrypt them? "
         "Pick wrong, and one breach can expose every user's password.", "screen": "ONE-WAY OR REVERSIBLE?", "score": 22},
        {"formula": "stakes", "spoken": "Your database leaks tonight. Did you hash the passwords or encrypt them? "
         "Only one keeps your users safe.", "screen": "LEAK TONIGHT?", "score": 20},
        {"formula": "contrast", "spoken": "You can decrypt an encrypted password, but you can't un-hash one. "
         "So which should your login use?", "screen": "UNDO OR NOT?", "score": 19},
        {"formula": "tell", "spoken": "If a site can email you your old password, it made one mistake. Which one?",
         "screen": "THE EMAIL TELL", "score": 17},
        {"formula": "scenario", "spoken": "Your team encrypts passwords with a key on the same server. What happens "
         "when that server is breached?", "screen": "KEY NEXT DOOR", "score": 18}],
        "chosen": 0, "reason": "names the cost (one breach exposes every password) and opens the A/B question; "
                               "on-screen uses other words (one-way vs reversible)",
        "open_loop": "which one? -> A (hash: one-way, compare at login); encryption key = every password back",
        "loop_line": "Hash with Argon2id, never encrypt. Now ask your team the same question:"},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["OWASP Password Storage Cheat Sheet: hashing is one-way, encryption is two-way (reversible with the key); "
             "passwords should be hashed, not encrypted; use Argon2id first, scrypt or bcrypt if unavailable; salt "
             "per password. https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html",
             "Python docs, hashlib.scrypt and hmac.compare_digest. https://docs.python.org/3/library/hashlib.html"],
    topic_type="vs",
    code_checks=[R.CodeCheck(cmd=[sys.executable, "assets/demo.py"],
                             expect=["right password -> True", "wrong password -> False"],
                             source="assets/demo.py")],
    hashtags=["#cybersecurity", "#encryption", "#hashing", "#passwordsecurity", "#infosec"],
    cover_title="LOCK OR SHRED?",     # <= 3 words, none of them in the caption
    cover_kicker="",
    slot_note="2026-10-07 ig_10:00 (Instagram only)",
    platform="instagram",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
