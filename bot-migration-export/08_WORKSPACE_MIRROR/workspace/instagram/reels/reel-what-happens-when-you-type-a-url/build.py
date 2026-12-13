#!/usr/bin/env python3
"""2026-10-03 11:00 PKT (IG+FB): What happens when you type a URL. Builder: pipeline/build_reel_v4.py (whiteboard)."""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    # Hook: calendar spoken + on-screen payoff full size on frame 0 (text_at=None).
    R.Segment("hook", "You type google.com and hit enter. Five things happen in under a second.",
              R.Big("5 STEPS. 1 SECOND.", kicker="YOU TYPE A URL",
                    stamp="HIT ENTER", stamp_at="enter", tone="info")),
    R.Segment("dns", "First: DNS lookup. The name becomes an IP address.",
              R.Big("DNS", kicker="STEP 1", sub="NAME → IP", sub_at="becomes", tone="info")),
    R.Segment("tcp", "Second: TCP handshake. Send SYN, get SYNACK, reply ACK.",
              R.Steps(["SYN", "SYN-ACK", "ACK"], at=["SYN", "SYNACK", "ACK"], title="TCP HANDSHAKE")),
    R.Segment("tls", "Third: TLS. Check the certificate, then agree on encryption keys.",
              R.Big("TLS", kicker="STEP 3 · HTTPS", sub="CERT + KEYS", sub_at="certificate",
                    stamp="ENCRYPTED", stamp_at="encryption", tone="info")),
    R.Segment("http", "Fourth: browser sends HTTP GET. Server replies with HTML.",
              R.Flow(["browser", "HTTP GET", "HTML"], at=[None, "GET", "HTML"],
                     note="200 OK", note_at="replies", good=True)),
    R.Segment("render", "Fifth: parse the HTML, fetch CSS and JavaScript, paint the page.",
              R.Steps(["parse HTML", "fetch CSS + JS", "paint the page"],
                      at=["parse", "fetch", "paint"], title="RENDER")),
    R.Segment("http3", "Interview tip: HTTP three skips TCP. QUIC runs over UDP instead.",
              R.Big("HTTP/3 = QUIC", kicker="INTERVIEW TIP",
                    sub="OVER UDP, NOT TCP", sub_at="UDP",
                    stamp="SKIP TCP", stamp_at="skips", tone="info")),
    R.Segment("cta", "Five steps, under a second. Save this for your next systems interview.",
              R.Cta("5 STEPS. UNDER 1s", sub="Save for your next interview", sub_at="Save")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="What happens when you type a URL",
    seo_topic="what happens when you type a url dns tcp tls http browser",
    caption_line1="What happens when you type a URL: DNS, TCP, TLS, HTTP GET, then the browser renders",
    caption_cta="Save this for your next interview. Follow @bytecodemedia for daily dev tips.",
    alt_text="What happens when you type a URL: DNS turns the name into an IP, TCP three-way handshake "
             "(SYN, SYN-ACK, ACK), TLS certificate and keys, HTTP GET returns HTML, then the browser "
             "parses and fetches CSS/JS. HTTP/3 uses QUIC over UDP instead of TCP.",
    hook={"options": [
        {"formula": "number / process first", "spoken": "You type google.com and hit enter. Five things happen in under a second.",
         "screen": "5 STEPS. 1 SECOND.", "score": 19},
        {"formula": "curiosity gap", "spoken": "You hit enter on a URL. Five network steps fire before the page appears.",
         "screen": "5 STEPS BEFORE PAINT", "score": 16},
        {"formula": "interview classic", "spoken": "Interview classic: what really happens when you type a URL?",
         "screen": "TYPE A URL?", "score": 15}],
        "chosen": 0,
        "reason": "calendar hook: giant 5 STEPS. 1 SECOND. on frame 0 matches first spoken payoff; readable with sound off",
        "open_loop": "which five? -> DNS, TCP, TLS, HTTP GET, parse/render (+ HTTP/3 = QUIC/UDP tip)"},
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=[
        "MDN: Populating the page: how browsers work — DNS lookup, TCP handshake (SYN, SYN-ACK, ACK), "
        "TLS negotiation, HTTP GET, parse/render (HTML → DOM, CSS/JS). "
        "https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/How_browsers_work",
        "RFC 9293 TCP — three-way handshake (SYN, SYN-ACK, ACK). https://www.rfc-editor.org/rfc/rfc9293",
        "RFC 8446 TLS 1.3 — handshake authenticates the server and establishes keys. "
        "https://www.rfc-editor.org/rfc/rfc8446",
        "RFC 9114 HTTP/3 — maps HTTP semantics over QUIC (UDP), not TCP. "
        "https://www.rfc-editor.org/rfc/rfc9114",
    ],
    topic_type="backend",
    format="whiteboard",
    allowed_formats=["whiteboard"],
    hashtags=["#networking", "#dns", "#howtheinternetworks", "#webdev", "#internet"],
    cover_title="TYPE A URL",
    cover_kicker="5 steps under 1s",
    slot_note="2026-10-03 11:00 PKT (Instagram + Facebook)",
)

if __name__ == "__main__":
    R.main(SPEC)
