#!/usr/bin/env python3
"""2026-10-15 16:00 PKT EXTRA teaser (IG + FB, same video, user-approved) for the long video
'What Happens When You Type a URL in Browser? (Interview)' https://youtu.be/EQ4_VQ7Ktyc.
Style QUIZ (bold red/green split) so it looks different from the old whiteboard URL Reel and the whiteboard
Claude teaser. Stops checked against youtube/bytecodemedia_yt/longform/what-happens-type-url/script_scenes.json
(1 parse URL, 2 DNS cache, 3 DNS resolver, 4 TCP, 5 TLS, 6 HTTP request, 7 CDN/LB/server, 8 response, 9 render).
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent
HOOK = "You type a URL and press enter. Can you name what happens next?"
LOOP = "Full nine stop breakdown on our YouTube: ByteCode Media."

SEGMENTS = [
    R.Segment("hook", "You type a URL and press enter.",
              R.Big("9 stops,\nunder 1 sec", kicker="Interview Question", sub="before the page loads", sub_at="enter")),
    R.Segment("hook2", "Can you name what happens next?",
              R.Big("Most skip half", kicker="Can you?", text_at="name", sub="the 9 stops", sub_at="next", tone="info")),
    R.Segment("wrong", "Most people say: the browser asks, the server sends the page. Too thin.",
              R.Versus("ASKS", "SENDS", a_label="BROWSER", b_label="SERVER", question="TOO THIN?",
                       a_at="asks", b_at="sends")),
    R.Segment("analogy", "Think of mailing a letter. Look up the address, call ahead, agree on a secret code, then send it.",
              R.Steps(["look up the address", "call ahead", "agree on a code", "send the letter"],
                      at=["Look", "call", "agree", "send"], title="LIKE A LETTER")),
    R.Segment("dns", "The address lookup: example dot com goes to DNS, and comes back as an IP number.",
              R.Flow(["example.com", "DNS", "IP ADDRESS"], at=["example", "DNS", "number"], good=True)),
    R.Segment("tcp_tls", "Calling ahead is the TCP handshake. The secret code is TLS, the S in https.",
              R.Steps(["call ahead = TCP", "secret code = TLS", "the S in https"], at=["TCP", "secret", "S"], title="STOP 4, THEN 5")),
    R.Segment("http", "Then the HTTP request goes out, the server replies, and the browser draws the page.",
              R.Steps(["HTTP request", "server reply", "render the page"], at=["HTTP", "replies", "draws"],
                      title="THEN")),
    R.Segment("tease", "That's five. The other four, in the order interviewers want, are in the full video.",
              R.Big("4 MORE", kicker="NOT DONE YET", text_at="four", sub="the order matters", sub_at="interviewers", stamp="full video", stamp_at="video",
                    tone="info")),
    R.Segment("ask", "Comment one word: which stop surprised you?",
              R.Cta("Which stop?", sub="one word below", sub_at="word")),
    R.Segment("loop", LOOP,
              R.Big("Full video", kicker="On YouTube", text_at="breakdown", sub="ByteCode Media", sub_at="ByteCode",
                    tone="good")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="Teaser: What happens when you type a URL (9 stops)",
    seo_topic="what happens when you type a url in browser interview question dns tcp tls http",
    search_phrase="what happens when you type a url in browser",
    caption_line1="What happens when you type a URL in browser? (interview question)",
    caption_cta="Comment one word: which stop surprised you?",
    caption_question="",
    alt_text="Split-screen quiz teaser for the interview question what happens when you type a URL. The thin answer, "
             "browser asks and server sends, is not enough. Mailing a letter is the analogy: DNS looks up the address, "
             "the TCP handshake calls ahead, TLS agrees on a secret code, then the HTTP request goes out and the browser "
             "renders the page. Full 9-stop breakdown on the ByteCode Media YouTube channel.",
    hook={"options": [
        {"formula": "open loop", "spoken": HOOK, "screen": "9 stops, under 1 sec", "score": 22},
        {"formula": "mistake", "spoken": "Your answer to the URL interview question is probably missing half the steps.",
         "screen": "TOO THIN", "score": 20},
        {"formula": "stat", "spoken": "You press enter and nine things happen in under one second. Can you name them?",
         "screen": "UNDER 1 SEC", "score": 21},
        {"formula": "quiz", "spoken": "You type a URL. Which comes first, the TCP handshake or the TLS handshake?",
         "screen": "WHICH FIRST?", "score": 19},
        {"formula": "result-first", "spoken": "Your page loads in half a second, but you'd fail to explain why in an interview.",
         "screen": "EXPLAIN IT", "score": 17}],
        "chosen": 0, "reason": "the exact interview question + open loop (can you name them?)",
        "open_loop": "9 stops? -> thin answer -> letter analogy -> DNS -> TCP/TLS -> HTTP+render -> 4 more in full video",
        "loop_line": LOOP},
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 4},
    sources=["/workspace/youtube/bytecodemedia_yt/longform/what-happens-type-url/script_scenes.json (9 stops, letter analogy)",
             "Long video: https://youtu.be/EQ4_VQ7Ktyc"],
    topic_type="vs",
    code_checks=[],
    hashtags=["#coding", "#programming", "#developer", "#softwareengineer", "#100daysofcode"],
    cover_title="9 STOPS",
    cover_kicker="",
    slot_note="2026-10-15 16:00 PKT ig_16:00 + fb_16:00 (same teaser, approved)",
    platform="instagram",
    style="quiz",
)

if __name__ == "__main__":
    R.main(SPEC)
