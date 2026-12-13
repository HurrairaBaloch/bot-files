import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tech_spelling as T, growth as G

def test_correct_words():
    w = T.correct_words([[0, .5, "SOLITE"], [.5, 1, "vs"], [1, 1.3, "sequel"], [1.3, 1.6, "lite."],
                         [2, 2.3, "java"], [2.3, 2.6, "script"], [3, 3.2, "post"], [3.2, 3.5, "gress"], [4, 4.2, "rest"]])
    assert [x[2] for x in w] == ["SQLite", "vs", "SQLite.", "JavaScript", "PostgreSQL", "rest"]

def test_find_misses():
    assert T.find_misses("SOLITE") and T.find_misses("Javascript") and T.find_misses("Github")
    assert T.find_misses("SQLite, SQLITE, Postgres, PostgreSQL, PYTHON, rest of it, Java, Node.js") == []

def _reel(tmp, words, ff_text):
    r = Path(tmp) / "reel"; (r / "out").mkdir(parents=True); (r / "audio").mkdir()
    (r / "audio" / "timeline.json").write_text(json.dumps({"segments": [{"id": "hook", "words": words}]}))
    (r / "out" / "build_summary.json").write_text(json.dumps({"first_frame": {"text": ff_text, "kicker": ""}}))
    (r / "out" / "reel.mp4").write_bytes(b"")
    return str(r / "out" / "reel.mp4")

def test_gate_fails_on_solite():
    with tempfile.TemporaryDirectory() as d:
        v = _reel(d, [[3.0, 3.4, "SOLITE"], [3.4, 3.8, "allows"]], "SQLite: PRIMARY KEY vs UNIQUE")
        assert not G.tech_spelling_check(v)["tech_spelling_ok"]
    with tempfile.TemporaryDirectory() as d:
        v = _reel(d, T.correct_words([[3.0, 3.4, "SOLITE"]]), "SQLite: PRIMARY KEY vs UNIQUE")
        assert G.tech_spelling_check(v)["tech_spelling_ok"]

def test_first_frame_still_hard_fails_without_tech():
    with tempfile.TemporaryDirectory() as d:
        v = _reel(d, [], "Why does this query return nothing?")
        r = G.first_frame_check(v)
        assert not r["first_frame_ok"], r
        assert any("tech" in f.lower() or "language" in f.lower() for f in r["fails"]), r["fails"]
