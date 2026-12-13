#!/usr/bin/env python3
"""YouTube Short (ByteCode Media): CORS in 4 steps. Whiteboard format (copied build_reel_v4 pipeline in pipeline_local/).
Voice: Kokoro-82M af_heart (speed 0.97) via /workspace/ai_venvs/kokoro + faster-whisper word timings (tts_kokoro.py)."""
import hashlib, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "pipeline_local"))
import build_reel_v4 as R  # noqa: E402
from fonts import get_pair  # noqa: E402

VOICE_ID, SPEED = "kokoro-af_heart", 1.0

SEGMENTS = [
    R.Segment("hook", "Interview question: your API works in Postman, but the browser blocks it with a CORS error. Why?",
              R.Big("CORS", kicker="INTERVIEW QUESTION", sub="WORKS IN POSTMAN", sub_at="Postman",
                    stamp="BLOCKED IN BROWSER", stamp_at="blocks", tone="alert")),
    R.Segment("origin", "Step one. Your front end on port three thousand calls your API on port eight thousand. "
                        "Different port, different origin.",
              R.Flow(["frontend :3000", "API :8000"], at=["front", "API"], title="STEP 1 · ORIGIN",
                     note="DIFFERENT ORIGIN", note_at="Different")),
    R.Segment("preflight", "Step two. Preflight. Before a JSON post, the browser asks first with an options request.",
              R.Big("PREFLIGHT", kicker="STEP 2", text_at="Preflight", sub="BEFORE A JSON POST",
                    sub_at="JSON", stamp="OPTIONS REQUEST", stamp_at="options", tone="info")),
    R.Segment("headers", "Step three. The server replies: allowed origin, allowed methods, allowed headers.",
              R.Steps(["Allow-Origin", "Allow-Methods", "Allow-Headers"], at=["origin", "methods", "headers"],
                      title="STEP 3 · SERVER REPLIES")),
    R.Segment("check", "Step four. The browser compares. No match? Blocked, CORS error. Match? Your real post goes out.",
              R.Versus("NO MATCH", "MATCH", a_sub="CORS error", b_sub="POST is sent", a_label="BLOCKED",
                       b_label="ALLOWED", question="STEP 4 · BROWSER CHECKS", a_at="No", b_at=("Match", 1),
                       winner="b", winner_at="goes")),
    R.Segment("tip", "Interview tip: CORS is not a firewall. The browser hides the response, "
                     "but a simple get request still hits your server.",
              R.Big("NOT A FIREWALL", kicker="INTERVIEW TIP", text_at="firewall", sub="BROWSER HIDES RESPONSE",
                    sub_at="hides", stamp="SERVER STILL HIT", stamp_at="still", tone="alert")),
    R.Segment("cta", "Four steps: origin, preflight, headers, check. Save this for your next interview.",
              R.Cta("ORIGIN, PREFLIGHT, HEADERS, CHECK", sub="Save for your next interview", at="origin",
                    sub_at="Save")),
]

SPEC = R.ReelSpec(
    folder=str(HERE), segments=SEGMENTS,
    title="CORS in 4 steps: works in Postman, blocked in the browser",
    seo_topic="cors error preflight options access control allow origin browser api",
    caption_line1="Works in Postman, blocked in the browser? CORS in 4 steps: origin, preflight, headers, check",
    caption_cta="Save this for your next interview. Follow @bytecodemedia for daily backend & AI explainers.",
    alt_text="CORS in 4 steps: a frontend on port 3000 calling an API on port 8000 is a different origin; a JSON POST "
             "triggers an OPTIONS preflight; the server replies with Access-Control-Allow-Origin/Methods/Headers; the "
             "browser compares and either blocks with a CORS error or sends the real POST. CORS is not a firewall.",
    hook={"options": [
        {"formula": "interview question", "spoken": SEGMENTS[0].text, "screen": "WORKS IN POSTMAN... CORS", "score": 19},
        {"formula": "X steps", "spoken": "CORS errors, explained in four steps.", "screen": "CORS IN 4 STEPS", "score": 16},
        {"formula": "curiosity gap", "spoken": "The request reached your server. The browser still threw it away.", "screen": "BLOCKED?", "score": 15}],
        "chosen": 0, "reason": "pain point every web dev has hit + interview framing; CORS visible full size on frame 0",
        "open_loop": "why? -> origin, preflight, Access-Control headers, browser check (+ not a firewall tip)"},
    topic_score={"B": 5, "T": 5, "E": 5, "S": 5, "F": 5},
    sources=[
        "MDN: Cross-Origin Resource Sharing (CORS) https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS",
        "MDN: Same-origin policy (origin = scheme + host + port) "
        "https://developer.mozilla.org/en-US/docs/Web/Security/Same-origin_policy",
        "MDN: Preflight request (OPTIONS) https://developer.mozilla.org/en-US/docs/Glossary/Preflight_request",
        "Fetch Standard: CORS-safelisted request headers (Content-Type only form/multipart/text-plain) "
        "https://fetch.spec.whatwg.org/#cors-safelisted-request-header",
    ],
    topic_type="backend", format="whiteboard", allowed_formats=["whiteboard"],
    hashtags=["#cors", "#webdev", "#backend", "#api", "#javascript"],
    cover_title="CORS IN 4 STEPS", cover_kicker="works in Postman?",
    slot_note="2026-10-06 13:00 PKT (YouTube Shorts only)",
)

CHOICE = {"format": "whiteboard", "voice": VOICE_ID, "rate": f"speed{SPEED}", "music": "marimba_bounce_100bpm",
          "sfx_set": "paper", "cover_style": "whiteboard_grid", "variant": "grid"}


def load_rotation(spec, sample, dry, force_format):
    prev = {"format": "n/a", "voice": "n/a", "music": "n/a", "sfx_set": "n/a", "cover_style": "n/a",
            "source": "fixed (YouTube original, matches top Short style)"}
    return dict(CHOICE), prev, str(spec.folder)


def load_fonts(spec, fmt_id, commit):
    p = get_pair("marker_board"); p["topic_type"] = spec.topic_type
    return p


_orig_build_voice = R.V2.build_voice


def build_voice(spec, force=False):
    """Pre-generate Kokoro wav + word timings at the exact cache paths V2.build_voice expects; it never calls edge-tts."""
    a = Path(spec.folder) / "audio"; a.mkdir(parents=True, exist_ok=True)
    jobs = []
    for i, seg in enumerate(spec.segments):
        h = hashlib.sha1(f"{R.V2.VOICE}|{spec.rate}|{seg.text}".encode()).hexdigest()[:10]
        mp3 = a / f"seg_{i:02d}_{seg.id}_{h}.mp3"   # holds WAV data (ffmpeg probes by content)
        wj = mp3.with_suffix(".words.json")
        if force or not (mp3.exists() and wj.exists()):
            jobs.append({"text": seg.text, "wav": str(mp3), "words": str(wj), "speed": SPEED})
    if jobs:
        jp = a / "tts_jobs.json"; jp.write_text(json.dumps(jobs, indent=1))
        subprocess.run(["/workspace/ai_venvs/kokoro/bin/python", str(HERE / "tts_kokoro.py"), str(jp)], check=True)
    R.V2._tts = None
    R.V2.VOICE = VOICE_ID   # guard: edge-tts must never be used
    return _orig_build_voice(spec, force=False)


R.load_rotation = load_rotation
R.load_fonts = load_fonts
R.V2.build_voice = build_voice

if __name__ == "__main__":
    R.main(SPEC)
