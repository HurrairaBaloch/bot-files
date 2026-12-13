#!/usr/bin/env python3
"""Reel 2026-10-03 21:30 PKT (Facebook only): TCP vs UDP — why video calls use UDP.
Builder: pipeline/build_reel_v4.py (format versus). Voice FIXED en-US-AndrewNeural.
"""
import sys
from pathlib import Path
sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v4 as R

HERE = Path(__file__).resolve().parent

SEGMENTS = [
    R.Segment(
        "hook",
        "Your video call drops frames on purpose.",
        R.Big(
            "DROPS FRAMES\nON PURPOSE",
            kicker="VIDEO CALLS",
            sub="NOT A BUG",
            sub_at="purpose",
            stamp="BY DESIGN",
            stamp_at="purpose",
            tone="alert",
        ),
    ),
    R.Segment(
        "versus",
        "TCP never loses a byte. UDP skips loss and keeps going.",
        R.Versus(
            "TCP",
            "UDP",
            a_sub="NEVER LOSE A BYTE",
            b_sub="SKIP AND KEEP GOING",
            a_label="RELIABLE",
            b_label="REAL-TIME",
            question="PICK ONE",
            a_at="never",
            b_at="skips",
        ),
    ),
    R.Segment(
        "hol",
        "TCP retransmits. Lost packet. Everything stalls. Head of line blocking.",
        R.Steps(
            ["RETRANSMITS", "LOST PACKET", "EVERYTHING STALLS", "HEAD-OF-LINE"],
            at=["retransmits", "packet", "stalls", "blocking"],
            title="TCP COST",
        ),
    ),
    R.Segment(
        "prefer",
        "Frozen call or skipped frame? Live media picks the skip.",
        R.Big(
            "PICK THE\nSKIP",
            kicker="LIVE MEDIA",
            text_at=None,
            sub="NOT THE FREEZE",
            sub_at="skipped",
            stamp="UDP",
            stamp_at="skip",
            tone="good",
        ),
    ),
    R.Segment(
        "when",
        "So files and web pages need TCP. Live calls use RTP over UDP.",
        R.Versus(
            "FILES",
            "CALLS",
            a_sub="NEED TCP",
            b_sub="RTP / UDP",
            a_label="ORDERED",
            b_label="WEBRTC",
            question="TRANSPORT",
            a_at="need",
            b_at="RTP",
            winner="b",
            winner_at="UDP",
        ),
    ),
    R.Segment(
        "cta",
        "So skip a frame. Do not freeze the call. Send this to your team.",
        R.Cta(
            "SKIP IT",
            sub="Send this to your team",
            at="freeze",
            sub_at="Send",
        ),
    ),
]

SPEC = R.ReelSpec(
    folder=str(HERE),
    segments=SEGMENTS,
    title="TCP vs UDP: why video calls use UDP",
    seo_topic="tcp vs udp video calls webrtc networking interview",
    caption_line1="TCP vs UDP: why your video call drops frames on purpose",
    caption_cta="Save this for your next networking interview. Follow @bytecodemedia for daily dev tips.",
    alt_text=(
        "TCP vs UDP explained: TCP retransmits lost packets and can stall later data (head-of-line blocking); "
        "UDP has no delivery or order guarantee. Live WebRTC audio/video media uses RTP over UDP so a skipped "
        "frame beats a frozen call; files and web pages need TCP."
    ),
    hook={
        "options": [
            {
                "formula": "counterintuitive / on purpose",
                "spoken": "Your video call drops frames on purpose.",
                "screen": "DROPS FRAMES ON PURPOSE",
                "score": 19,
            },
            {
                "formula": "interview trap",
                "spoken": "Why do video calls use UDP, not TCP?",
                "screen": "UDP, NOT TCP?",
                "score": 17,
            },
            {
                "formula": "myth bust",
                "spoken": "A dropped frame is not a bug. TCP would freeze the call.",
                "screen": "DROPPED ≠ BUG",
                "score": 16,
            },
        ],
        "chosen": 0,
        "reason": "calendar hook; frame-0 payoff matches first spoken idea; counterintuitive = retention",
        "open_loop": "why drop on purpose? -> TCP HOL stall vs UDP skip; paid with WebRTC RTP/UDP",
    },
    topic_score={"B": 5, "T": 4, "E": 5, "S": 5, "F": 5},
    sources=[
        "RFC 9293 (TCP): reliable, ordered byte stream; lost segments are retransmitted. "
        "https://www.rfc-editor.org/rfc/rfc9293",
        "RFC 768 (UDP): datagram service with no delivery, ordering, or duplicate-protection guarantees. "
        "https://www.rfc-editor.org/rfc/rfc768",
        "RFC 8834 (WebRTC media transport / RTP) and RFC 8835 (WebRTC transports): RTP is required for "
        "WebRTC media; media commonly runs over UDP (e.g. ICE UDP candidates). "
        "https://www.rfc-editor.org/rfc/rfc8834 https://www.rfc-editor.org/rfc/rfc8835",
    ],
    topic_type="vs",
    format="versus",
    voice="en-US-AndrewNeural",
    hashtags=["#networking", "#tcp", "#udp", "#computernetworking", "#webdev"],
    cover_title="TCP VS UDP",
    cover_kicker="why calls drop frames",
    slot_note="2026-10-03 21:30 PKT Facebook only (Level B interview)",
)

if __name__ == "__main__":
    R.main(SPEC)
