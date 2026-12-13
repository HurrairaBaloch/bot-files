#!/usr/bin/env python3
"""2026-10-19 10:00 PKT (INSTAGRAM ONLY): Interview Question #15 — Why mutating a HashMap key loses your entry.
Style QUIZ (v4 versus/redteal): previous IG Reel was code/ide (setTimeout 0) and the previous Reel overall was
whiteboard (2026-10-18 fb_14:00 PUT vs PATCH), so neither code nor whiteboard. Calendar topic 'Python is vs ==' was
skipped (already published on FB 2026-10-07, reels/reel-python-is-vs-equals); this is the next unused IG topic (from 10-20).
    /workspace/.venv-ig/bin/python reels/reel-java-hashmap-mutable-key/build.py --style quiz --platform instagram [--plan]
"""
import json
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
_H = json.loads((HERE / "out" / "hooks.json").read_text())       # growth.py hooks --custom (5 scored variants, auto-pick)
_V = [v["text"] for v in _H["variants"]]
HOOK = _H["picked"]["text"]
CHOSEN = _V.index(HOOK)
LOOP = "Still editing keys after put?"
TITLE_CARD = "HashMap\nreturns null"
BROKEN = ['key.add("a");', 'map.put(key, "Ana");', 'key.add("b");', 'print(map.get(key));', 'print(map.size());']
FIXED = ['var safe = List.of("a");', 'map.put(safe, "Ana");', 'print(map.get(safe));']

SEGMENTS = [
    # Spoken hook (auto-picked stakes_address, 12 words) fully inside segment 1; segment 2 opens on the proof.
    R.Segment("hook", HOOK,
              R.Big(TITLE_CARD, kicker="Interview Question #15", tone="alert",
                    sub="key changed after put", sub_at="changed", stamp="LOST?", stamp_at="lost")),
    R.Segment("demo", "Run it: get prints null, yet size still says 1.",
              R.Code(BROKEN, file="KeyDemo.java", lang="java",
                     marks=[(3, "bad", "get"), (4, "bad", "null")], output=["null", "1"], output_at="prints",
                     output_tone="bad", label="STILL INSIDE", label_at="still", title="run it in Java 17")),
    R.Segment("analogy", "Like a library shelving books by first letter. Rename Apple to Zebra, then search under Z. It's still under A.",
              R.Steps(["shelved under A", "renamed to Zebra", "you search under Z", "book still under A"],
                      at=["shelving", "Rename", "search", "still"], title="like a library shelf", good=False)),
    R.Segment("how1", "Put uses the key's hash code to pick a bucket. A list's hash comes from its contents.",
              R.Flow(["key [a]", "hash code", "bucket"], at=["key's", "hash", "bucket"],
                     title="put: the hash picks a bucket", note="hash = contents", note_at="contents")),
    R.Segment("how2", "Adding b changes the hash. Get searches with the new hash, misses the old entry, and returns null.",
              R.Flow(["key [a, b]", "new hash", "no match", "null"], at=[None, "searches", "misses", "returns"],
                     title="get: searches the new hash", bad_node=3, bad_label="null", bad_at="returns",
                     bad_strike=False)),
    R.Segment("fix", "The fix: never change a key after put. Use immutable keys, like String or List of. Now get finds Ana.",
              R.Code(FIXED, file="KeyDemo.java", lang="java",
                     marks=[(2, "good", "change"), (1, "good", "immutable"), (3, "good", "finds")], output=["Ana"], output_at="Now", label="KEY CAN'T CHANGE", label_at="String", label_tone="good",
                     title="the fix: immutable keys")),
    R.Segment("summary", "Mutable key: the hash moves and the entry hides. Immutable key: get works.",
              R.Versus("MUTABLE", "IMMUTABLE", a_sub="hash moves, entry hides", b_sub="hash stays, get works",
                       a_label="edited list", b_label="String, List.of", question="which key is safe?",
                       a_at="moves", b_at="Immutable", winner="b", winner_at="works")),
    R.Segment("cta", "Send this to the Java dev who edits map keys. Which key is safe: a list, or a String?",
              R.Cta("list or\nString?", at="safe", sub="send it to a Java dev", sub_at="edits")),
    R.Segment("loop", LOOP,
              R.Big(TITLE_CARD, kicker="Interview Question #15", text_at="editing",
                    sub="now you know", sub_at="put", tone="info")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Why mutating a HashMap key loses your entry (Interview Question #15)",
    seo_topic="java hashmap mutable key changed after put get returns null hashcode interview question",
    search_phrase="java hashmap",
    caption_line1="java hashmap: why changing a key after put makes get return null (Interview Question 15)\n"
                  "Here's the twist: the entry is still in the map. It's just filed under the old hash.",
    caption_cta="Send this to the Java dev who edits map keys. One word: which key is safe, list or String?",
    caption_question="",
    alt_text="Quiz-style split-screen explainer for Interview Question 15: why changing a Java HashMap key after put "
             "makes get return null. KeyDemo.java adds \"a\" to a list, puts it in a HashMap with value Ana, then "
             "adds \"b\" to the same list; Java 17 prints null for map.get(key) while map.size() is still 1. Like a "
             "library shelving books by first letter: rename Apple to Zebra and you search under Z, but the book is "
             "still under A. HashMap picks a bucket from the key's hash code, and a list's hash comes from its "
             "contents, so the edit changes the hash and get misses the old entry. The fix: never change a key after "
             "put; use immutable keys such as String or List.of, and get finds Ana.",
    hook={"options": [
        {"formula": v["formula"], "spoken": v["text"], "score": v["score"],
         "screen": "HashMap returns null" if i == CHOSEN else ""} for i, v in enumerate(_H["variants"])],
        "chosen": CHOSEN, "reason": "auto-picked by growth.py hooks --custom (highest hook_score passing filler+curiosity "
                                    "+ viral hook rules); see out/hooks.txt",
        "open_loop": "cache key changed, entry lost? -> real output null / size 1 by ~5s -> library shelf -> hash picks "
                     "the bucket -> new hash misses old entry -> immutable keys",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=["Java SE 17 Map javadoc: 'Great care must be exercised if mutable objects are used as map keys. The "
             "behavior of a map is not specified if the value of an object is changed in a manner that affects equals "
             "comparisons while the object is a key in the map.' https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/Map.html",
             "Java SE 17 List.hashCode javadoc: the hash code of a list is computed from the hash codes of its "
             "elements, so adding an element changes it. https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html#hashCode()",
             "Java SE 17 List.of javadoc: unmodifiable lists; mutator methods throw UnsupportedOperationException. "
             "https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/util/List.html#unmodifiable",
             "assets/run_demo.sh (Temurin JDK 17.0.20.1): broken -> null / 1; fixed -> Ana / safe.add -> blocked."],
    topic_type="code",
    code_checks=[R.CodeCheck(cmd=["bash", "assets/run_demo.sh"],
                             expect=["-- mutated key (broken):\nnull\n1\n-- immutable key (fixed):\nAna\nsafe.add -> blocked\n"],
                             source="assets/KeyDemo.java")],
    hashtags=["#coding", "#programming", "#developer", "#softwareengineer", "#tech"],
    cover_title="JAVA HASHMAP KEY TRAP",
    cover_kicker="",
    cover_topic_key="hashmap",
    slot_note="2026-10-19 10:00 PKT ig_10:00 — INSTAGRAM ONLY (prebuilt, not published)",
    platform="instagram",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
