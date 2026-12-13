#!/usr/bin/env python3
"""Reel B 2026-10-02 (20:00 PKT, Facebook only): SQL injection login bypass. Builder: pipeline/build_reel_v4.py (ide)."""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

UNSAFE = ["def login_unsafe(name, pw):",
          "  q = (\"SELECT * FROM users\"",
          "    f\" WHERE name='{name}'\"",
          "    f\" AND pw='{pw}'\")",
          "  return run(q)"]
SAFE = ["def login_safe(name, pw):",
        "  q = (\"SELECT * FROM users\"",
        "    \" WHERE name=? AND pw=?\")",
        "  return run(q, (name, pw))"]
OUT = ["login_unsafe -> logged in as admin", "login_safe -> denied"]

SEGMENTS = [
    R.Segment("hook", "This one quote mark logs you in as admin.",
              R.Big("' OR '1'='1", kicker="PASSWORD:", sub="LOGGED IN AS ADMIN", stamp="NO PASSWORD",
                    stamp_at="admin")),
    R.Segment("bug", "Here is the login. Your password gets pasted straight into the SQL string.",
              R.Code(UNSAFE, file="login.py", lang="py", focus=4, focus_at="password", marks=[(4, "bad", "pasted")],
                     label="PASTED INTO SQL", label_at="string")),
    R.Segment("why", "So the query reads: password equals empty, or one equals one. That's always true, so you get the admin row.",
              R.Big("OR '1'='1'", kicker="THE QUERY BECOMES", text_at="reads", sub="ALWAYS TRUE", sub_at="always",
                    stamp="PASSWORD SKIPPED", stamp_at="empty")),
    R.Segment("fix", "The fix: placeholders. The database treats your input as data, never as code. Same attack, now denied.",
              R.Code(SAFE, file="login.py", lang="py", focus=3, focus_at="placeholders", marks=[(3, "good", "input")],
                     output=OUT, output_at="attack", label="DENIED", label_at="denied", label_tone="good")),
    R.Segment("cta", "So never build SQL with strings. Send this to whoever wrote your login.",
              R.Cta("NEVER BUILD SQL WITH STRINGS", sub="Send this to your backend dev", at="build", sub_at="send")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="SQL injection: one quote logs you in as admin",
    seo_topic="sql injection login bypass parameterized queries",
    caption_line1="SQL injection explained: how ' OR '1'='1 logs you in as admin, and the one-line fix",
    caption_cta="Send this to whoever wrote your login. Follow @bytecodemedia for daily dev tips.",
    alt_text="SQL injection explained: a login that pastes the password into the SQL string lets ' OR '1'='1 log in "
             "as admin; parameterized queries (placeholders) treat input as data and deny the same attack.",
    hook={"options": [
        {"formula": "shocking result first", "spoken": "This one quote mark logs you in as admin.",
         "screen": "' OR '1'='1", "score": 18},
        {"formula": "you're doing it wrong", "spoken": "Your login form lets anyone in as admin.",
         "screen": "ANYONE = ADMIN", "score": 16},
        {"formula": "curiosity gap", "spoken": "Eleven characters, no password, full admin access.",
         "screen": "NO PASSWORD. ADMIN.", "score": 15}],
        "chosen": 0, "reason": "the attack string + LOGGED IN AS ADMIN is the proof on frame 0, readable with sound off",
        "open_loop": "how does a quote do that? -> the query becomes OR '1'='1' (always true); fix = placeholders"},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["OWASP SQL Injection Prevention Cheat Sheet: Defense Option 1 = prepared statements with parameterized "
             "queries. https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html",
             "OWASP Top 10 2021 A03 Injection. https://owasp.org/Top10/A03_2021-Injection/",
             "SQL precedence: AND binds tighter than OR, so name='admin' AND pw='' OR '1'='1' is always true.",
             "assets/login.py (Python sqlite3) run on build day; output asserted (out/code_check.txt)."],
    topic_type="code",
    format="ide",
    allowed_formats=["ide"],
    music="synth_pulse_118bpm",
    hashtags=["#sqlinjection", "#sql", "#cybersecurity", "#websecurity", "#python"],
    cover_title="SQL INJECTION",
    cover_kicker="one quote = admin",
    code_checks=[R.CodeCheck(["python3", "assets/login.py"], OUT, source="assets/login.py")],
    slot_note="2026-10-02 Reel B (20:00 PKT, Facebook only)",
)

if __name__ == "__main__":
    R.main(SPEC)
