#!/usr/bin/env python3
"""TEMPLATE — copy this folder to /workspace/instagram/reels/reel-<slug>/ and edit. Do NOT build in place.
Built on pipeline/build_reel_v2.py (VIRAL-QUALITY STANDARD, HOOK_AND_TOPIC_RULES.md §8).
Run:  /workspace/.venv-ig/bin/python build.py --plan      (voice + timing + beat check, fast)
      /workspace/.venv-ig/bin/python build.py --preview 0,2.5,8   (stills -> out/qa/preview_*.png)
      /workspace/.venv-ig/bin/python build.py --safe-check (render every frame, safe-zone check only, no mp4)
      /workspace/.venv-ig/bin/python build.py              (full build + pacing_check + sync + safe-zone check)
Safe zone (user, 2026-09-26, top heading was cut off): all text inside SAFE_TOP/SAFE_BOTTOM/SAFE_SIDE, enforced by the
build's safe-zone check. Place text on the layout lines R.TEXT_TOP (420) / R.TITLE_Y (510) / R.CONTENT_TOP (640) ..
R.TEXT_BOTTOM (1520), x in R.SAFE_X (90) .. W - R.SAFE_X, and x <= R.TEXT_RIGHT_LOWER (920) below y = 960.
Full working example: /workspace/instagram/reels/reel-js-event-loop-guess-output/build.py
Reference style v3 (2026-09-26, MASTER_REEL_INSTRUCTIONS.md): SFX + ducked music bed are ON by default (spec.sfx / spec.music);
stickers (R.Sticker) and the progress dock (R.Dock) are opt-in, see the bottom of SPEC. With a dock, keep scene content above
R.DOCK_TOP_LIMIT (1376). Preview of this example: /workspace/instagram/pipeline/previews/v3_style_preview.mp4
"""
import sys
from pathlib import Path

sys.path.insert(0, "/workspace/instagram/pipeline")
import build_reel_v2 as R  # noqa: E402
from build_reel_v2 import W, SAFE_X, font, ctext, ease_back  # noqa: E402
from build_reel_v2 import TITLE_Y, CONTENT_TOP, TEXT_BOTTOM, TEXT_RIGHT_LOWER  # noqa: E402,F401  safe-zone layout lines

FOLDER = Path(__file__).resolve().parent
if "templates" in FOLDER.parts:
    raise SystemExit("Copy this template into /workspace/instagram/reels/reel-<slug>/ first (don't build inside pipeline/templates).")


# ---- scenes: c = R.SceneCtx. c.lt = seconds since this scene started, c.w("word") = when that word is spoken.
# RULE: the first scene must be FULLY visible at lt=0 (no fade-in on frame 0) and already moving.
# RULE (2026-09-26): all text inside the safe zone. c.badge()/c.title() already sit on R.TEXT_TOP/R.TITLE_Y; start your
# own content at CONTENT_TOP or lower, keep the last chip above TEXT_BOTTOM - 60, and draw text only via c.draw
# (tracked by the safe-zone check). Custom text boxes: c.mark([x0, y0, x1, y1], "label").
def s_hook(c):
    c.badge()
    c.title("REDIS IS SINGLE-THREADED")                       # full opacity at frame 0, <= 6 words
    y = 760 + int(10 * abs(((c.lt * 1.2) % 2) - 1))             # gentle bob = motion from frame 0
    c.icon("zap", (W // 2 - 60, y), 120, c.GOLD)
    c.chip("100k ops/sec", W // 2, 960, c.GOLD, k=c.p(c.w("thousand")), size=48)   # beat: pops on "thousand"
    c.chip("1 thread", W // 2, 1100, c.CYAN, k=c.p(c.w("thread")))       # beat at "thread"
    c.progress_bar()


def s_why(c):
    c.badge()
    c.title("ONE THREAD, NO LOCKS", k=c.p(0))
    c.chip("in-memory", W // 2 - 220, 900, c.CYAN, k=c.p(c.w("memory")))
    c.chip("no locks", W // 2 + 220, 900, c.GREEN, k=c.p(c.w("locks")))
    c.arrow(W // 2 - 220, 960, W // 2, 1150, c.ACCENT, k=c.p(c.w("fast"), 0.4))
    c.progress_bar()


def s_cta(c):
    c.badge()
    c.icon("send", (W // 2 - 60, CONTENT_TOP + 60), 120, c.ACCENT, alpha=c.p(0))
    # wide line: keep it in the upper half (y < 960) or under TEXT_RIGHT_LOWER, else the safe-zone check fails
    ctext(c.draw, "Send this to a backend dev", 860, font(56), c.WHITE)
    c.chip("more threads != faster", W // 2, 1080, c.GOLD, k=c.p(c.w("threads")))
    c.progress_bar()


# beats = visual changes inside a scene: seconds from scene start, or a spoken word ("word" / ("word", n)).
# Scene starts count as beats automatically. The plan fails if any gap > 2.8 s.
SEGMENTS = [
    R.Segment("hook", "Redis handles a hundred thousand operations a second on one thread.", s_hook, beats=["thousand", "thread"]),
    R.Segment("why", "Everything lives in memory, and one thread means no locks, so each command is fast.", s_why,
              beats=["memory", "locks", "fast"]),
    R.Segment("cta", "Send this to a backend dev who thinks more threads is always faster.", s_cta, beats=["backend", "threads", "faster"]),
]

SPEC = R.ReelSpec(
    folder=FOLDER,
    title="Why single-threaded Redis is fast",
    slot_note="Calendar V2 Day N slot M (HH:MM PKT YYYY-MM-DD)",
    badge="BACKEND",
    theme_prefer=None,                # None = normal palette rotation
    topic_type="backend",             # fonts.py pool: code | ai_news | vs | backend | mistakes | general
    segments=SEGMENTS,
    cover_title="Redis Is Single-Threaded",
    cover_topic_key="redis",          # key in thumbnail.TOPIC_ICONS (real SVG icon)
    cover_subline="Why it's still fast",
    seo_topic="Redis single thread",  # -> seo_tags.seo_for() keywords + exactly 5 hashtags
    # SHORT caption (rule 2026-09-26): line 1 = keyword-first hook (<= 100 chars), line 2 = CTA (<= 120 chars),
    # blank line, exactly 5 hashtags (seo_tags.build_short_caption). caption_line2 / caption_body are only used with
    # env BCM_LONG_CAPTION=1 (old long format). No "comment KEYWORD for a DM" CTAs (no DM automation).
    caption_line1="Redis is single-threaded, so why is it this fast?",
    caption_line2="(unused by default)",
    caption_body="(unused by default)",
    caption_cta="Send this to a backend dev. Follow @bytecodemedia for daily dev tips.",
    alt_text="Animated explainer: why Redis handles high throughput on a single thread ...",
    hook={
        "options": [
            {"formula": "MC", "spoken": "Redis handles a hundred thousand operations a second on one thread.", "screen": "REDIS IS SINGLE-THREADED", "score": 17},
            {"formula": "CG", "spoken": "...", "screen": "...", "score": 15},
            {"formula": "SC", "spoken": "...", "screen": "...", "score": 14},
        ],
        "chosen": 0,
        "reason": "...",
        "open_loop": "...",
    },
    topic_score={"B": 4, "T": 4, "E": 4, "S": 4, "F": 4},   # >= 19 total and every criterion >= 3
    sources=["https://redis.io/docs/..."],
    # ---- Reference style v3 (2026-09-26) ----
    # Audio (defaults): sfx=True (whoosh on cuts, pop on word beats, stamp on stickers, click on dock steps),
    #   music="bcm_upbeat_loop_112bpm" at music_db=-24 (ducked under the voice), music_gap_db=-20. sfx=False / music=None
    #   turn them off. Assets + licenses: pipeline/assets/ (CC0, LICENSES.md). Extra SFX on words: sfx_events below
    #   (names: whoosh pop click stamp typing ding).
    # Stickers: big angled badges stamped ON a spoken word (1.3x -> 1.0 slam), one at a time, auto-clamped into the safe zone.
    #   Sticker(text, seg, at="word", until=None|"word"|seconds, x, y, angle, fill, color, size). Keep them 1-3 words.
    # Dock (listicles / multi-step): numbered cards above the progress bar, current item highlighted. steps = segment id or
    #   (segment id, "word"). Delete the dock line for a non-list Reel.
    stickers=[
        R.Sticker("100K OPS/SEC", seg="hook", at="thousand", x=W // 2, y=1250, angle=6, fill=R.GOLD, color=(30, 22, 8)),
        R.Sticker("SINGLE THREAD", seg="hook", at="thread", x=W // 2, y=1250, angle=-7, fill=R.RED),
        R.Sticker("NO LOCKS", seg="why", at="locks", x=720, y=1240, angle=6, fill=R.GREEN, color=(10, 30, 20)),
        R.Sticker("ASKED IN INTERVIEWS", seg="cta", at="backend", x=W // 2, y=1250, angle=-5, fill=R.GOLD, color=(30, 22, 8), until="threads"),
        R.Sticker("MYTH", seg="cta", at="faster", x=W // 2, y=1250, angle=-8, fill=R.RED),
    ],
    dock=R.Dock(items=["Speed", "Why", "Share"], steps=["hook", "why", "cta"]),
    sfx_events=[("why", "memory", "typing")],
)

if __name__ == "__main__":
    R.main(SPEC)
