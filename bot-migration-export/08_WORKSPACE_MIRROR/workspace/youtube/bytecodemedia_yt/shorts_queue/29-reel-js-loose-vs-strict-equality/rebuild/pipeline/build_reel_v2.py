#!/usr/bin/env python3
"""[LEGACY since 2026-09-29: new Reels use build_reel_v4.py; this module stays as the shared voice/safe-zone/sync library]\nbuild_reel_v2 — reusable Reel builder for the VIRAL-QUALITY STANDARD (2026-09-25).

Implements HOOK_AND_TOPIC_RULES.md §8 so every new Reel passes pipeline/pacing_check.py:
  * speech starts within 0.2 s: each voice segment's leading silence is trimmed, no LEAD pad
  * no pause > 0.8 s: internal TTS pauses > MAX_PAUSE are compressed, segment gaps are short
  * logo/loop tail <= 0.5 s (TAIL = 0.4 s); by default the tail re-shows the hook frame so the Reel loops
  * hook fully visible on frame 0 (the spec's first scene must draw at full opacity; checked by pacing_check)
  * a visual beat every 2-3 s: every scene declares beats; the plan is validated BEFORE rendering
  * no "you'll learn" scene (don't write one; validate_spec rejects segment ids/text like that)
  * QA frames derived from the scene timings (frame0, start/mid/end of every scene, last frame)
  * font per video (2026-09-25): spec.topic_type -> fonts.pick_font_pair (differs from the previous Reel), shared with the cover
  * voice sync (2026-09-25): every word beat must visibly change the rendered frame within +-0.1 s of the word
    (sync_check -> out/sync_report.json, build fails > 0.15 s); beats must name words, not time offsets
  * safe zone (user, 2026-09-26, top heading was cut off): all text inside SAFE_TOP/SAFE_BOTTOM/SAFE_SIDE (+ the
    lower-right button column SAFE_RIGHT_LOWER, headings in SAFE_HEAD_TOP..SAFE_HEAD_BOTTOM). Every c.draw.text and
    every chip/badge/title box is tracked at draw time on EVERY rendered frame (incl. the punch-in zoom) ->
    out/safe_zone_report.json; the build fails if any text box leaves the zone. `--safe-check` = check only (no mp4).
Keeps: en-US-AndrewNeural (edge-tts, word timings from WordBoundary events), palette rotation
(palettes.pick_next_theme, reused from out/theme.json on rebuilds), Pillow cover via thumbnail.make_cover
(real downloaded SVG), sparse on-screen text, caption_seo.txt via seo_tags.seo_for (5 tags), alt_text.txt,
hook.txt / topic_score.txt / sources.txt, pacing_report.json.
  * REFERENCE STYLE v3 (2026-09-26, MASTER_REEL_INSTRUCTIONS.md "Reference style v3"), all reusable spec options:
      - audio: synced SFX (whoosh on scene cuts, pop on word beats, stamp on stickers, click on dock steps, extra
        spec.sfx_events like "typing"/"ding") + a quiet upbeat music bed, ducked to spec.music_db (-24 dB) below the
        voice's speech RMS (spec.music_gap_db higher only in gaps). Mixed to audio/mix_v3.wav (48 kHz) and muxed
        instead of voice_v2.wav -> out/audio_mix_report.json. Assets: pipeline/assets/{sfx,music} (CC0, LICENSES.md).
        pacing_check's audio checks (onset / dead air / tail) run on the voice-only track (--voice) so the bed can't
        hide dead air. Off: spec.sfx=False / spec.music=None, or env BCM_NO_AUDIO_V3=1 (voice only, like v2).
      - stickers: spec.stickers=[R.Sticker("FREE", seg="tool1", at="free"), ...] -> big angled bright badge stamped
        on the word (1.3x -> 1.0 slam + stamp SFX), one at a time, auto-clamped into the safe zone; or c.sticker().
      - progress dock: spec.dock=R.Dock(items=["Map", "Offline", ...], steps=["tool1", ("tool2", "word"), ...]) ->
        numbered cards at DOCK_Y (inside the safe zone, above the progress bar), current item highlighted + click
        SFX; or c.progress_dock(). With a dock, scene content must end above DOCK_TOP_LIMIT (checked: dock_overlap).

USAGE — see pipeline/templates/reel_v2_example/README.md. In short, a reel folder has build.py:

    import sys; sys.path.insert(0, "/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/rebuild/pipeline")
    import build_reel_v2 as R
    def s_hook(c): ...          # c = SceneCtx (img, draw, lt, t, w(), p(), colors, helpers)
    SPEC = R.ReelSpec(folder=..., segments=[R.Segment("hook", "Spoken line...", s_hook, beats=[0.0, "word"]), ...],
                      cover_title=..., cover_topic_key=..., seo_topic=..., caption_body=..., alt_text=..., hook=..., ...)
    if __name__ == "__main__": R.main(SPEC)

    python3 build.py              # full build (voice -> plan check -> render -> mux -> cover -> caption -> QA)
    python3 build.py --plan       # voice + timing + beat validation only (fast)
    python3 build.py --preview 0,1.5,10   # render only those seconds to out/qa/preview_*.png
"""
from __future__ import annotations

import asyncio
import hashlib
import json
import os
import math
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from io import BytesIO
from multiprocessing import Pool
from pathlib import Path
from typing import Callable, Optional, Union

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PIPELINE = Path("/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/rebuild/pipeline")
sys.path.insert(0, str(PIPELINE))
from palettes import get_theme, pick_next_theme, theme_constants  # noqa: E402

# ---------------- constants (rules) ----------------
W, H, FPS = 1080, 1920, 30
# ---- SAFE ZONE (user, 2026-09-26: "small text was cut off from the top side, the heading") ----
# Hard limits for EVERY text bounding box (and chip/badge/title box), checked on every rendered frame by
# safe_zone_check (after the punch-in zoom). IG/FB cover the top of a Reel with the app header, the feed preview crops
# to 4:5 (y 285..1635) / the profile grid to 3:4 (y 240..1680), and the caption + buttons cover the bottom / right.
SAFE_TOP = 400                   # nothing above y = 400 (header UI + 4:5 crop starts at 285)
SAFE_BOTTOM = 380                # nothing below y = H - 380 = 1540 (caption, audio line, buttons)
SAFE_SIDE = 70                   # nothing within 70 px of the left/right edge
SAFE_RIGHT_LOWER = 140           # lower half (any part below y = H/2): keep x <= W - 140 (like/comment/share column)
SAFE_HEAD_TOP, SAFE_HEAD_BOTTOM = 420, 1500   # headings (c.title) stay inside this band
# Layout lines used by the helpers = hard limits + SAFE_PAD, so the 3% beat punch-in (scales about the centre, moves an
# edge up to ~17 px outward) can never push text out of the hard zone. Scene code should place text with these.
SAFE_PAD = 20
TEXT_TOP = SAFE_TOP + SAFE_PAD                        # 420: badge row / top-most text
TEXT_BOTTOM = H - SAFE_BOTTOM - SAFE_PAD              # 1520: bottom-most text / progress bar
SAFE_X = SAFE_SIDE + SAFE_PAD                         # 90: left/right text inset (name kept for older scene code)
TEXT_RIGHT_LOWER = W - SAFE_RIGHT_LOWER - SAFE_PAD    # 920: right edge for text in the lower half
TITLE_Y = TEXT_TOP + 90                               # 510: default headline y (box top 496, box bottom ~590)
CONTENT_TOP = TITLE_Y + 130                           # 640: first y free below the default headline box
VOICE = "en-US-AndrewNeural"
DEFAULT_RATE = "-4%"
SR = 24000
SEG_GAP = 0.16          # silence between segments (s)
MAX_PAUSE = 0.45        # internal pauses longer than this get compressed...
PAUSE_TO = 0.30         # ...down to this
TAIL = 0.40             # loop/logo tail after the last word (rule: <= 0.5 s)
KEEP_LEAD = 0.03        # keep 30 ms before the first sound / word onset of each segment
KEEP_TRAIL = 0.06
SIL_DB = -42.0
MAX_BEAT_GAP = 2.8      # planned beats must be <= this apart (pacing_check limit is 3.0 s of no change)
HOOK_MAX_WORDS = 6
PUNCH_MIN_GAP = 1.5     # s between punch-ins (keeps it from feeling jittery)
MIN_TOPIC_SCORE = 19
# voice sync (user rule 2026-09-25): every word-keyed beat must visibly change the frame on that word's start
SYNC_TARGET = 0.10      # s, goal: |visual onset - word start| <= this
SYNC_FAIL = 0.15        # s, build fails above this
SYNC_SEARCH = 0.30      # s, search window around each word for the visual onset
SYNC_MIN_JUMP = 0.25    # % of (downsampled) frame pixels that must newly change for a beat to count as visible
SIG_W, SIG_H = 180, 320 # downsampled pre-punch frame used for the sync measurement
# ---- Reference style v3 (2026-09-26): audio bed + SFX, stickers, progress dock ----
ASSETS = PIPELINE / "assets"                 # sfx/*.wav, music/*.wav, LICENSES.md (CC0, make_audio_assets.py)
PACING_SCRIPT = Path(__file__).resolve().with_name("pacing_check.py")
MIX_SR = 48000
MUSIC_DEFAULT = "bcm_upbeat_loop_112bpm"
# SFX peak level relative to the voice's peak (dB); spec.sfx_db shifts all of them
SFX_LEVEL_DB = {"whoosh": -13.0, "pop": -16.0, "click": -15.0, "stamp": -7.0, "typing": -17.0, "ding": -13.0}
SFX_LEAD = {"whoosh": 0.17, "stamp": -0.09}  # s: whoosh peaks on the cut; stamp thud lands when the sticker slams down
SFX_POP_MIN_GAP = 0.9                         # s between auto word-beat pops
SFX_CLEAR = 0.22                              # s: an auto pop is skipped this close to a whoosh/stamp/click/explicit SFX
DOCK_Y = 1392                                 # progress-dock card row top (cards 1392..1476, current grows to ~1486)
DOCK_H = 84
DOCK_X0, DOCK_X1 = W - TEXT_RIGHT_LOWER, TEXT_RIGHT_LOWER   # 160..920, symmetric like the progress bar
DOCK_TOP_LIMIT = DOCK_Y - 16                  # with a dock, scene text/boxes must end above this (dock_overlap check)
STICKER_SLAM = 0.12                           # s: 1.3x -> 1.0 slam
STICKER_PEAK = 1.3

# Fonts: per-Reel topic-matched pair (user rule 2026-09-25, pipeline/fonts.py). The pair is picked once per Reel
# (spec.topic_type, reused from out/fonts.json on rebuilds) and shared with the cover. Code = JetBrains Mono always.
from fonts import FONT_DIR, MONO as F_MONO, get_pair, load_font, load_mono, pick_font_pair  # noqa: E402
_FONTS: dict = {"pair": get_pair("inter_tight_code")}    # replaced by set_font_pair() in main()


def set_font_pair(pair: dict):
    _FONTS["pair"] = pair

GOLD = (255, 196, 90)
GREEN = (80, 220, 160)
RED = (255, 110, 110)
CYAN = (90, 205, 235)
WHITE = (245, 248, 255)

BeatRef = Union[float, int, str, tuple]


# ---------------- spec ----------------
@dataclass
class Segment:
    id: str
    text: str
    scene: Callable
    beats: list = field(default_factory=list)   # float = sec from scene start, "word" / ("word", n) = that word


@dataclass
class Sticker:
    """Big angled bright badge ('FREE', 'O(1)', 'BUG', 'ASKED IN INTERVIEWS') stamped onto the visual on a spoken word."""
    text: str
    seg: str                                  # segment id
    at: BeatRef                               # spoken word / ("word", n) in that segment (must be a word: voice sync)
    until: Optional[BeatRef] = None           # word in the same segment, float = seconds after `at`, None = segment end
    x: int = W // 2                           # centre (auto-clamped so the 1.3x slam frame stays in the safe zone)
    y: int = 1000
    angle: float = -7.0
    fill: tuple = RED
    color: tuple = WHITE
    size: int = 72
    sfx: Optional[str] = "stamp"


@dataclass
class Dock:
    """Bottom progress dock of numbered cards for listicles / multi-step Reels (current item highlighted)."""
    items: list                               # short labels (<= 9 chars shown) or "" for number-only cards
    steps: list                               # per item: segment id (starts at that scene) or (seg_id, word[, n])
    sfx: Optional[str] = "click"
    show_before_first: bool = True            # show the (all-dim) dock before item 1, e.g. during the hook


@dataclass
class ReelSpec:
    folder: Path
    title: str                    # human title (PUBLISH/PREBUILT docs)
    segments: list
    cover_title: str
    cover_topic_key: str
    cover_subline: str
    seo_topic: str                # passed to seo_tags.seo_for() for keywords + 5 hashtags
    caption_line1: str            # searchable keyword line (primary keyword in first 5-8 words)
    caption_line2: str
    caption_body: str             # WHAT / HOW / Takeaway
    caption_cta: str              # send/save CTA line
    alt_text: str
    hook: dict                    # {"options":[{"formula","spoken","screen","score"}x3], "chosen": idx, "reason", "open_loop"}
    topic_score: dict             # {"B":4,"T":4,"E":4,"S":5,"F":5}
    sources: list                 # list of str
    badge: str = ""
    rate: str = DEFAULT_RATE
    theme_prefer: Optional[str] = None
    tail_scene: Optional[Callable] = None   # default: re-draw first scene at lt=0 (loop)
    slot_note: str = ""                      # e.g. "Calendar V2 Day 1 slot 1 (11:00 PKT 2026-09-26)"
    punch_amp: float = 0.03                  # subtle zoom "punch-in" on beats (0 = off); min spacing PUNCH_MIN_GAP
    topic_type: str = "general"              # fonts.TOPIC_POOLS key: code | ai_news | vs | backend | mistakes | general
    font_prefer: Optional[str] = None        # force a fonts.PAIRS id (still must differ from the previous Reel)
    # ---- Reference style v3 (2026-09-26) ----
    sfx: bool = True                          # synced SFX on cuts / beats / stickers / dock steps
    sfx_db: float = 0.0                       # shift every SFX level (dB)
    sfx_scene: Optional[str] = "whoosh"       # SFX on every scene cut (not the first scene)
    sfx_word_pops: Optional[str] = "pop"      # soft SFX on declared word beats (min spacing SFX_POP_MIN_GAP)
    sfx_events: list = field(default_factory=list)   # extra: (seg_id, word | ("word", n) | float s, name[, gain_db])
    music: Optional[str] = MUSIC_DEFAULT      # pipeline/assets/music/<name>.wav, None = no bed
    music_db: float = -24.0                   # bed RMS under speech, relative to the voice speech RMS (ducked)
    music_gap_db: float = -20.0               # bed RMS in pauses / tail (still well under the voice)
    stickers: list = field(default_factory=list)     # [Sticker, ...] one visible at a time
    dock: Optional[Dock] = None               # progress dock (listicles / multi-step)


# ---------------- small drawing helpers ----------------
_FONT_CACHE: dict = {}


def font(size: int, weight: int = 800):
    """Headline/label font from this Reel's pair: 800 = headline, 700 = bold, <=600 = label."""
    return load_font(_FONTS["pair"], int(size), weight)


def mono(size: int, weight: int = 700):
    """Code font (JetBrains Mono, weight axis set)."""
    return load_mono(int(size), weight)


def clamp01(x): return max(0.0, min(1.0, x))
def ease_out(x): x = clamp01(x); return 1 - (1 - x) ** 3
def ease_in_out(x): x = clamp01(x); return 3 * x * x - 2 * x * x * x


def ease_back(x):
    x = clamp01(x); c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def lerp(a, b, k): return a + (b - a) * k
def mix(c1, c2, k): return tuple(int(lerp(a, b, clamp01(k))) for a, b in zip(c1, c2))


def ts(draw, text, f):
    bb = draw.textbbox((0, 0), text, font=f)
    return bb[2] - bb[0], bb[3] - bb[1]


def ink_top(draw, text, f):
    """Blank space above the glyphs when drawing at y (Poppins has a tall ascender); used to centre text in boxes."""
    return draw.textbbox((0, 0), text, font=f)[1]


def rr(draw, xy, r, fill=None, outline=None, width=2):
    draw.rounded_rectangle([int(v) for v in xy], radius=r, fill=fill, outline=outline, width=width)


def ctext(draw, text, y, f, fill, cx=W // 2):
    tw, th = ts(draw, text, f)
    draw.text((cx - tw // 2, y), text, font=f, fill=fill)
    return th


def rgb_hex(c): return "#%02X%02X%02X" % tuple(c)


# ---------------- safe-zone tracking (user rule 2026-09-26) ----------------
class TrackDraw(ImageDraw.ImageDraw):
    """ImageDraw that records the bounding box of every text it draws into ctx.rec (for safe_zone_check)."""

    def __init__(self, im, ctx):
        super().__init__(im)
        self._ctx = ctx
        self._depth = 0

    def text(self, xy, text, fill=None, font=None, anchor=None, spacing=4, align="left", direction=None, features=None,
             language=None, stroke_width=0, stroke_fill=None, embedded_color=False, *args, **kwargs):
        self._depth += 1
        try:
            super().text(xy, text, fill, font, anchor, spacing, align, direction, features, language, stroke_width,
                         stroke_fill, embedded_color, *args, **kwargs)
        finally:
            self._depth -= 1
        if self._depth == 0 and str(text).strip():
            bb = self.textbbox(xy, text, font=font, anchor=anchor, spacing=spacing, align=align, direction=direction,
                               features=features, language=language, stroke_width=stroke_width)
            self._ctx.mark(bb, str(text), kind="text")


def zone_violations(bb, role="text", s=1.0):
    """Rules broken by box bb=(x0,y0,x1,y1) as shown on screen after a punch-in of scale s (about the frame centre)."""
    x0, y0, x1, y1 = bb
    if s != 1.0:
        x0, x1 = W / 2 + (x0 - W / 2) * s, W / 2 + (x1 - W / 2) * s
        y0, y1 = H / 2 + (y0 - H / 2) * s, H / 2 + (y1 - H / 2) * s
    v = []
    if y0 < SAFE_TOP: v.append(("top", round(y0, 1), SAFE_TOP))
    if y1 > H - SAFE_BOTTOM: v.append(("bottom", round(y1, 1), H - SAFE_BOTTOM))
    if x0 < SAFE_SIDE: v.append(("left", round(x0, 1), SAFE_SIDE))
    if x1 > W - SAFE_SIDE: v.append(("right", round(x1, 1), W - SAFE_SIDE))
    if y1 > H / 2 and x1 > W - SAFE_RIGHT_LOWER: v.append(("right_lower_buttons", round(x1, 1), W - SAFE_RIGHT_LOWER))
    if role == "heading":
        if y0 < SAFE_HEAD_TOP: v.append(("heading_top", round(y0, 1), SAFE_HEAD_TOP))
        if y1 > SAFE_HEAD_BOTTOM: v.append(("heading_bottom", round(y1, 1), SAFE_HEAD_BOTTOM))
    return v, (x0, y0, x1, y1)


# ---------------- scene context ----------------
class SceneCtx:
    """Passed to every scene function. c.draw is a TrackDraw: every text drawn through it (and every chip/badge/title
    box) is recorded in c.rec and checked against the safe zone. Draw text via c.draw / c.redraw(), not a fresh
    ImageDraw.Draw(c.img) (that would bypass the check)."""

    def __init__(self, img, t, lt, seg_idx, tl, theme_c, spec):
        self.img = img
        self.rec = []                  # [(bbox, label, kind, role)]
        self.role = "text"             # "heading" while c.title() draws
        self.draw = TrackDraw(img, self)
        self.t, self.lt, self.seg_idx, self.tl, self.spec = t, lt, seg_idx, tl, spec
        self.BG, self.CARD, self.ACCENT, self.MUTED = theme_c["BG"], theme_c["CARD"], theme_c["ACCENT"], theme_c["MUTED"]
        self.WHITE, self.GOLD, self.GREEN, self.RED, self.CYAN = WHITE, GOLD, GREEN, RED, CYAN
        self.seg = tl["segments"][seg_idx] if seg_idx is not None else None

    # timing
    def w(self, word, n=0, which="start"):
        """Local time (s from this scene's start) of the n-th occurrence of `word` in this segment."""
        return word_local(self.tl, self.seg_idx, word, n, which)

    def p(self, start, dur=0.35, ease=ease_out):
        return ease(( self.lt - start) / dur) if dur > 0 else float(self.lt >= start)

    def after(self, start): return self.lt >= start

    def redraw(self):
        self.draw = TrackDraw(self.img, self)
        return self.draw

    def mark(self, bb, label, kind="box", role=None):
        """Register a box (chip pill, badge, title box, any custom text container) for the safe-zone check."""
        self.rec.append((tuple(float(v) for v in bb), label, kind, role or self.role))

    # common elements
    def badge(self, label=None):
        label = label or self.spec.badge
        if not label:
            return
        f = font(26, 700)
        tw, th = ts(self.draw, label, f)
        x, y = SAFE_X, TEXT_TOP                 # safe zone: y >= SAFE_TOP + SAFE_PAD (was 320, hidden by the IG header)
        rr(self.draw, [x, y, x + tw + 44, y + th + 24], 16, fill=self.CARD, outline=self.ACCENT, width=2)
        self.mark([x, y, x + tw + 44, y + th + 24], f"badge:{label}")
        self.draw.text((x + 22, y + 12 - ink_top(self.draw, label, f)), label, font=f, fill=self.ACCENT)  # glyphs centred

    def title(self, text, y=None, color=None, size=None, k=1.0):
        """Big sparse headline (<= 6 words). k = appear progress (1 = fully visible)."""
        color = color or self.ACCENT
        size = size or (58 if len(text) <= 14 else 50 if len(text) <= 20 else 42)
        f = font(size, 800)
        tw, th = ts(self.draw, text, f)
        while tw > W - 2 * SAFE_X - 60 and size > 28:   # box (tw + 60) must stay inside the safe x-zone for any font
            size -= 2
            f = font(size, 800)
            tw, th = ts(self.draw, text, f)
        yy = (y if y is not None else TITLE_Y) + int((1 - ease_out(k)) * 24)
        x0 = (W - tw) // 2 - 30
        rr(self.draw, [x0, yy - 14, x0 + tw + 60, yy + th + 30], 22, fill=self.CARD, outline=color, width=3)
        self.role = "heading"
        self.mark([x0, yy - 14, x0 + tw + 60, yy + th + 30], f"title:{text}")
        self.draw.text(((W - tw) // 2, yy + 8 - ink_top(self.draw, text, f)), text, font=f, fill=color)  # glyphs centred in box
        self.role = "text"
        return yy + th + 30

    def chip(self, text, cx, cy, color, k=1.0, size=30, fill=None):
        k = ease_back(k) if k < 1 else 1.0
        if k <= 0:
            return
        f = font(size, 800)
        tw, th = ts(self.draw, text, f)
        right = TEXT_RIGHT_LOWER if cy + 40 > H / 2 else W - SAFE_X     # lower half: clear of the like/comment column
        max_w = 2 * min(cx - SAFE_X, right - cx)
        while tw + 48 > max_w and size > 20:    # pill stays inside the safe x-zone for any font
            size -= 2
            f = font(size, 800)
            tw, th = ts(self.draw, text, f)
        s = 0.7 + 0.3 * k
        pw, ph = (tw + 48) * s, (th + 26) * s
        rr(self.draw, [cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2], 16, fill=fill or self.CARD, outline=color, width=3)
        self.mark([cx - pw / 2, cy - ph / 2, cx + pw / 2, cy + ph / 2], f"chip:{text}")
        if k > 0.6:
            self.draw.text((cx - tw / 2, cy - th / 2 - ink_top(self.draw, text, f)), text, font=f, fill=color)  # glyphs centred

    def arrow(self, x1, y1, x2, y2, color, width=6, k=1.0):
        k = clamp01(k)
        if k <= 0:
            return
        xe, ye = x1 + (x2 - x1) * k, y1 + (y2 - y1) * k
        self.draw.line([(x1, y1), (xe, ye)], fill=color, width=width)
        ang = math.atan2(ye - y1, xe - x1)
        L = 22
        p1 = (xe - L * math.cos(ang - 0.5), ye - L * math.sin(ang - 0.5))
        p2 = (xe - L * math.cos(ang + 0.5), ye - L * math.sin(ang + 0.5))
        self.draw.polygon([(xe, ye), p1, p2], fill=color)

    def icon(self, name, xy, size, color, alpha=1.0):
        im = lucide_icon(self.spec.folder, name, size, color)
        if alpha < 0.99:
            im = im.copy()
            im.putalpha(im.split()[-1].point(lambda v: int(v * clamp01(alpha))))
        self.img.paste(im, (int(xy[0]), int(xy[1])), im)
        self.redraw()

    def progress_bar(self):
        total = self.tl["voice_end"]
        k = clamp01(self.t / total) if total else 0
        y = TEXT_BOTTOM - 8                          # inside the safe zone (was H - 420 + 60 = 1560, under the caption)
        x0, x1 = W - TEXT_RIGHT_LOWER, TEXT_RIGHT_LOWER   # symmetric, clear of the lower-right button column
        rr(self.draw, [x0, y, x1, y + 8], 4, fill=mix(self.CARD, self.WHITE, 0.08))
        if k > 0.005:
            rr(self.draw, [x0, y, x0 + (x1 - x0) * k, y + 8], 4, fill=self.ACCENT)
        self.mark([x0, y, x1, y + 8], "progress_bar", role="bar")

    def sticker(self, text, cx, cy, k=1.0, angle=-7.0, fill=None, color=None, size=64, scale=None):
        """Angled bright text badge (Reference style v3). k = time since it appeared (s) drives the 1.3x -> 1.0 slam;
        pass scale to force a size. Auto-clamped into the safe zone. Returns the on-screen bbox."""
        fill = fill or RED
        color = color or WHITE
        s = sticker_scale(k) if scale is None else scale
        if s <= 0.01:
            return None
        base, size = _sticker_image(text, fill, color, size, angle)
        cx, cy = _sticker_clamp(base, cx, cy)
        im = base if abs(s - 1) < 1e-3 else base.resize((max(1, int(base.width * s)), max(1, int(base.height * s))),
                                                         Image.BICUBIC)
        x0, y0 = int(cx - im.width / 2), int(cy - im.height / 2)
        self.img.paste(im, (x0, y0), im)
        self.redraw()
        bb = [x0 + im.width * 0.04, y0 + im.height * 0.04, x0 + im.width * 0.96, y0 + im.height * 0.96]
        self.mark(bb, f"sticker:{text}", kind="text")
        return bb

    def progress_dock(self, items, current, since=9.0, y=DOCK_Y):
        """Numbered cards; items[current] highlighted (current=-1: none yet). since = s since this step began."""
        n = len(items)
        if not n:
            return
        gap = 14
        cw = min(170.0, (DOCK_X1 - DOCK_X0 - gap * (n - 1)) / n)
        row_w = cw * n + gap * (n - 1)
        x = (DOCK_X0 + DOCK_X1) / 2 - row_w / 2
        fnum = font(34 if cw >= 120 else 28, 800)
        flab = font(19 if cw >= 120 else 16, 700)
        for i, lab in enumerate(items):
            lab = str(lab or "")[:9]
            cx0, cy0, cx1, cy1 = x + i * (cw + gap), y, x + i * (cw + gap) + cw, y + DOCK_H
            if i == current:
                g = 1 + 0.12 * (ease_back(since / 0.28) if since < 0.28 else 1.0)
                mx, my = (cx0 + cx1) / 2, (cy0 + cy1) / 2
                cx0, cx1 = mx - cw * g / 2, mx + cw * g / 2
                cy0, cy1 = my - DOCK_H * g / 2 - 4, my + DOCK_H * g / 2 - 4
                fill, out, num_c, lab_c, wdt = mix(self.CARD, self.ACCENT, 0.28), self.ACCENT, self.WHITE, self.WHITE, 4
            elif i < current:
                fill, out, num_c, lab_c, wdt = self.CARD, mix(self.CARD, self.GREEN, 0.7), self.GREEN, self.MUTED, 2
            else:
                fill, out, num_c, lab_c, wdt = mix(self.BG, self.CARD, 0.6), mix(self.CARD, self.WHITE, 0.12), \
                    self.MUTED, self.MUTED, 2
            rr(self.draw, [cx0, cy0, cx1, cy1], 14, fill=fill, outline=out, width=wdt)
            self.mark([cx0, cy0, cx1, cy1], f"dock:{i + 1}", role="dock")
            num = str(i + 1)
            tw, th = ts(self.draw, num, fnum)
            midx = (cx0 + cx1) / 2
            ny = (cy0 + 10) if lab else (cy0 + cy1) / 2 - th / 2
            self.role = "dock"
            self.draw.text((midx - tw / 2, ny - ink_top(self.draw, num, fnum)), num, font=fnum, fill=num_c)
            if lab:
                lw, _ = ts(self.draw, lab, flab)
                while lw > (cx1 - cx0) - 14 and flab.size > 12:
                    flab = font(flab.size - 1, 700)
                    lw, _ = ts(self.draw, lab, flab)
                self.draw.text((midx - lw / 2, cy1 - 32 - ink_top(self.draw, lab, flab) + 4), lab, font=flab, fill=lab_c)
            self.role = "text"
            if i < current:                      # done tick (drawn, not a glyph: works with every font pair)
                tx, ty = cx1 - 24, cy0 + 16
                self.draw.line([(tx - 8, ty), (tx - 2, ty + 7), (tx + 9, ty - 7)], fill=self.GREEN, width=4)


_STICKER_CACHE: dict = {}


def sticker_scale(d):
    """Scale of a sticker d seconds after it appeared: 1.3x slam down to 1.0, small squash bounce, then steady."""
    if d < 0:
        return 0.0
    if d < STICKER_SLAM:
        return STICKER_PEAK - (STICKER_PEAK - 1.0) * (d / STICKER_SLAM) ** 2
    if d < STICKER_SLAM + 0.18:
        return 1.0 - 0.06 * math.sin(math.pi * (d - STICKER_SLAM) / 0.18)
    return 1.0


def _sticker_image(text, fill, color, size, angle):
    """RGBA sticker (rounded bright badge, white outline, drop shadow), rotated. Shrinks the font until the 1.3x slam
    frame fits the safe zone width. Cached per (text, colours, size, angle, font pair)."""
    key = (text, tuple(fill), tuple(color), size, round(angle, 2), _FONTS["pair"].get("id"))
    if key in _STICKER_CACHE:
        return _STICKER_CACHE[key]
    sz = size
    while True:
        f = font(sz, 900)
        tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
        tw, th = ts(tmp, text, f)
        pad_x, pad_y, ol, sh = int(sz * 0.5), int(sz * 0.3), max(5, sz // 11), max(6, sz // 8)
        bw, bh = tw + 2 * pad_x, th + 2 * pad_y
        im = Image.new("RGBA", (bw + 2 * ol + sh + 4, bh + 2 * ol + sh + 4), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([ol + sh, ol + sh, ol + sh + bw, ol + sh + bh], radius=int(sz * 0.28), fill=(0, 0, 0, 120))
        d.rounded_rectangle([0, 0, bw + 2 * ol, bh + 2 * ol], radius=int(sz * 0.28) + ol, fill=(255, 255, 255, 255))
        d.rounded_rectangle([ol, ol, ol + bw, ol + bh], radius=int(sz * 0.28), fill=tuple(fill) + (255,))
        d.text((ol + pad_x, ol + pad_y - ink_top(d, text, f)), text, font=f, fill=tuple(color) + (255,))
        rot = im.rotate(angle, resample=Image.BICUBIC, expand=True)
        if rot.width * STICKER_PEAK <= (TEXT_RIGHT_LOWER - SAFE_X) - 10 or sz <= 28:
            break
        sz -= 4
    _STICKER_CACHE[key] = (rot, sz)
    return rot, sz


def _sticker_clamp(im, cx, cy):
    """Move a sticker centre so its 1.3x slam frame stays inside the text safe zone (lower half: clear of buttons)."""
    hw, hh = im.width * STICKER_PEAK / 2, im.height * STICKER_PEAK / 2
    sp = _G.get("spec")
    bottom = DOCK_TOP_LIMIT - 4 if (sp is not None and getattr(sp, "dock", None)) else TEXT_BOTTOM - 20
    cy = min(max(cy, TEXT_TOP + hh), bottom - hh)
    right = TEXT_RIGHT_LOWER if cy + hh > H / 2 else W - SAFE_X
    cx = min(max(cx, SAFE_X + hw), right - hw)
    return cx, cy


_ICON_CACHE: dict = {}


def lucide_icon(folder: Path, name: str, size: int, color) -> Image.Image:
    """Real Lucide SVG (downloaded once into <reel>/assets/), tinted and rasterized."""
    import cairosvg
    key = (name, size, tuple(color))
    if key in _ICON_CACHE:
        return _ICON_CACHE[key]
    path = Path(folder) / "assets" / f"{name}.svg"
    if not path.exists():
        shared = Path("/workspace/instagram/assets/icons") / f"lucide-{name}.svg"
        if shared.exists():
            shutil.copy(shared, path)
        else:
            import urllib.request
            url = f"https://unpkg.com/lucide-static@0.460.0/icons/{name}.svg"
            req = urllib.request.Request(url, headers={"User-Agent": "bytecodemedia/2"})
            path.write_bytes(urllib.request.urlopen(req, timeout=20).read())
    raw = path.read_text(encoding="utf-8").replace("currentColor", rgb_hex(color))
    png = cairosvg.svg2png(bytestring=raw.encode(), output_width=size, output_height=size)
    _ICON_CACHE[key] = Image.open(BytesIO(png)).convert("RGBA")
    return _ICON_CACHE[key]


def draw_bg(img, t, theme_c):
    d = ImageDraw.Draw(img)
    BG = theme_c["BG"]
    d.rectangle([0, 0, W, H], fill=BG)
    for i in range(220):
        a = int(20 * (1 - i / 220))
        d.line([(0, i), (W, i)], fill=(min(255, BG[0] + a // 4), min(255, BG[1] + a // 5), min(255, BG[2] + a // 2)))
    drift = int((t * 16) % 90)
    dot = tuple(min(255, c + 16) for c in BG)
    for gx in range(80 - drift, W, 90):
        for gy in range(SAFE_TOP - 80, H - SAFE_BOTTOM + 40, 90):
            d.point((gx, gy), fill=dot)


# ---------------- voice ----------------
def _norm_word(s): return re.sub(r"[^a-z0-9']", "", s.lower())


async def _tts(text, rate, mp3_path):
    import edge_tts
    c = edge_tts.Communicate(text, VOICE, rate=rate, boundary="WordBoundary")
    words = []
    with open(mp3_path, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append([ch["offset"] / 1e7, (ch["offset"] + ch["duration"]) / 1e7, ch["text"]])
    return words


def _decode(mp3):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"])
    return np.frombuffer(raw, dtype=np.float32).copy()


def _rms_db(x, win):
    n = len(x) // win
    if n == 0:
        return np.array([-120.0])
    fr = x[: n * win].reshape(n, win)
    rms = np.sqrt((fr ** 2).mean(axis=1)) + 1e-9
    return 20 * np.log10(rms)


def _process_segment(x, words):
    """Trim lead/trail silence and compress long internal pauses; remap word times."""
    win = int(SR * 0.01)
    db = _rms_db(x, win)
    loud = np.where(db > SIL_DB)[0]
    if len(loud) == 0:
        raise RuntimeError("TTS segment is silent")
    # start at the earlier of (first loud window, TTS word-boundary onset) so soft consonants (F, S, H) are not clipped
    onset = loud[0] * win
    if words:
        onset = min(onset, int(words[0][0] * SR))
    s0 = max(0, onset - int(KEEP_LEAD * SR))
    s1 = min(len(x), (loud[-1] + 1) * win + int(KEEP_TRAIL * SR))
    y = x[s0:s1]
    shift = s0 / SR
    ws = [[a - shift, b - shift, w] for a, b, w in words]
    # compress internal pauses
    db2 = _rms_db(y, win)
    quiet = db2 <= SIL_DB
    cuts = []  # (start_sec, removed_sec)
    i = 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            dur = (j - i) * 0.01
            if dur > MAX_PAUSE and i > 0 and j < len(quiet):
                cuts.append((i * 0.01 + PAUSE_TO / 2, dur - PAUSE_TO))
            i = j
        else:
            i += 1
    if cuts:
        keep, last = [], 0
        for st, rm in cuts:
            a = int(st * SR); b = int((st + rm) * SR)
            keep.append(y[last:a]); last = b
        keep.append(y[last:])
        y = np.concatenate(keep)

        def remap(tt):
            out = tt
            for st, rm in cuts:
                if tt >= st + rm:
                    out -= rm
                elif tt > st:
                    out -= (tt - st)
            return out
        ws = [[remap(a), remap(b), w] for a, b, w in ws]
    ws = [[max(0.0, a), max(0.0, b), w] for a, b, w in ws]
    return y, ws, cuts


def build_voice(spec: ReelSpec, force=False):
    a = Path(spec.folder) / "audio"
    a.mkdir(parents=True, exist_ok=True)
    parts, segs, t = [], [], 0.0
    gap = np.zeros(int(SEG_GAP * SR), dtype=np.float32)
    for i, seg in enumerate(spec.segments):
        h = hashlib.sha1(f"{VOICE}|{spec.rate}|{seg.text}".encode()).hexdigest()[:10]
        mp3 = a / f"seg_{i:02d}_{seg.id}_{h}.mp3"
        wj = mp3.with_suffix(".words.json")
        if force or not (mp3.exists() and wj.exists()):
            for attempt in range(3):
                try:
                    words = asyncio.run(_tts(seg.text, spec.rate, mp3))
                    break
                except Exception as e:  # network hiccup
                    if attempt == 2:
                        raise
                    print("tts retry", e)
            wj.write_text(json.dumps(words))
        words = json.loads(wj.read_text())
        x = _decode(mp3)
        y, ws, cuts = _process_segment(x, words)
        if i > 0:
            parts.append(gap); t += SEG_GAP
        start = t
        parts.append(y)
        t += len(y) / SR
        segs.append({"id": seg.id, "start": round(start, 4), "voice_end": round(t, 4),
                     "words": [[round(start + w0, 4), round(start + w1, 4), w] for w0, w1, w in ws],
                     "pauses_compressed": len(cuts)})
    voice_end = t
    parts.append(np.zeros(int(TAIL * SR), dtype=np.float32))
    audio = np.concatenate(parts)
    total = len(audio) / SR
    # scene i spans [start_i, start_{i+1}); last scene spans to voice_end; tail after
    for i, s in enumerate(segs):
        s["end"] = segs[i + 1]["start"] if i + 1 < len(segs) else round(voice_end, 4)
    wav = a / "voice_v2.wav"
    pcm = (np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes()
    import wave
    with wave.open(str(wav), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(pcm)
    tl = {"segments": segs, "voice_end": round(voice_end, 4), "total": round(total, 4), "tail": TAIL,
          "first_word": segs[0]["words"][0][0] if segs[0]["words"] else None, "fps": FPS}
    (a / "timeline.json").write_text(json.dumps(tl, indent=1))
    (Path(spec.folder) / "script.txt").write_text("\n".join(s.text for s in spec.segments) + "\n")
    return tl


def word_local(tl, seg_idx, word, n=0, which="start"):
    seg = tl["segments"][seg_idx]
    target = _norm_word(word)
    hits = [w for w in seg["words"] if _norm_word(w[2]) == target]
    if len(hits) <= n:
        raise KeyError(f"word {word!r} (#{n}) not found in segment {seg['id']!r}: {[w[2] for w in seg['words']]}")
    w = hits[n]
    return (w[0] if which == "start" else w[1]) - seg["start"]


# ---------------- audio v3: SFX + ducked music bed (Reference style v3, 2026-09-26) ----------------
_AUDIO_CACHE: dict = {}


def _load_audio(path: Path) -> np.ndarray:
    """Any audio file -> mono float32 at MIX_SR (ffmpeg resampler)."""
    key = (str(path), path.stat().st_mtime)
    if key not in _AUDIO_CACHE:
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(MIX_SR),
                                       "-f", "f32le", "-"])
        _AUDIO_CACHE[key] = np.frombuffer(raw, dtype=np.float32).copy()
    return _AUDIO_CACHE[key]


def _db(x): return 20 * math.log10(max(float(x), 1e-9))


def _speech_mask(v, win=0.02, thresh_db=-45.0):
    """Per-sample bool: voice active (20 ms RMS frames above thresh), for level measurement + ducking."""
    n = int(win * MIX_SR)
    k = len(v) // n
    fr = v[:k * n].reshape(k, n)
    rms = np.sqrt((fr ** 2).mean(axis=1) + 1e-12)
    act = 20 * np.log10(rms) > thresh_db
    m = np.repeat(act, n)
    return np.concatenate([m, np.zeros(len(v) - len(m), dtype=bool)])


def _smooth_gain(target, attack=0.04, release=0.35):
    """One-pole attack/release smoothing of a per-sample gain curve (in dB), computed on 5 ms blocks."""
    blk = int(0.005 * MIX_SR)
    k = int(math.ceil(len(target) / blk))
    tb = np.array([target[i * blk:(i + 1) * blk].min() for i in range(k)])
    out = np.empty_like(tb)
    g = tb[0]
    a_att, a_rel = math.exp(-0.005 / attack), math.exp(-0.005 / release)
    for i, x in enumerate(tb):
        a = a_att if x < g else a_rel             # going down (ducking) = attack, coming back up = release
        g = a * g + (1 - a) * x
        out[i] = g
    return np.repeat(out, blk)[:len(target)]


def sfx_events(tl, spec, beats=()):
    """[(t, name, gain_db, why)] of every SFX in the Reel (auto + spec.sfx_events)."""
    if not spec.sfx:
        return []
    ev = []
    if spec.sfx_scene:
        for i, sg in enumerate(tl["segments"][1:], 1):
            ev.append((sg["start"], spec.sfx_scene, 0.0, f"cut:{spec.segments[i].id}"))
    sts, steps = resolve_overlays(tl, spec)
    for t0, _, st in sts:
        if st.sfx:
            ev.append((t0, st.sfx, 0.0, f"sticker:{st.text}"))
    if spec.dock and spec.dock.sfx:
        cuts = {round(sg["start"], 3) for sg in tl["segments"][1:]}
        for i, t in enumerate(steps):
            if t < 0.05:                                   # no click on frame 0 (the hook voice starts there)
                continue
            g = -3.0 if round(t, 3) in cuts else 0.0      # quieter when it coincides with a whoosh
            ev.append((t, spec.dock.sfx, g, f"dock:{i + 1}"))
    for e in spec.sfx_events:
        seg_id, ref, name = e[0], e[1], e[2]
        ev.append((_ref_time(tl, spec, seg_id, ref), name, float(e[3]) if len(e) > 3 else 0.0, f"event:{seg_id}"))
    if spec.sfx_word_pops:
        wb, _ = word_beats(tl, spec)
        last = -9.0
        for t, sid, w, n in sorted(wb):
            if str(w).startswith("sticker:"):
                continue
            if t - last < SFX_POP_MIN_GAP or any(abs(t - e[0]) < SFX_CLEAR for e in ev):
                continue
            ev.append((t, spec.sfx_word_pops, 0.0, f"beat:{sid}:{w}"))
            last = t
    return sorted(ev)


def build_mix(spec, tl, beats=()):
    """Voice + SFX + ducked music bed -> audio/mix_v3.wav (48 kHz mono) + out/audio_mix_report.json.
    Returns the report, or None when v3 audio is off (then voice_v2.wav is muxed as before)."""
    folder = Path(spec.folder)
    if os.environ.get("BCM_NO_AUDIO_V3") == "1" or (not spec.sfx and not spec.music):
        (folder / "audio" / "mix_v3.wav").unlink(missing_ok=True)
        return None
    v = _load_audio(folder / "audio" / "voice_v2.wav")
    n = len(v)
    mask = _speech_mask(v)
    speech = v[mask] if mask.any() else v
    v_rms_db = _db(np.sqrt((speech ** 2).mean()))
    v_peak_db = _db(np.abs(v).max())
    mixv = v.astype(np.float64).copy()
    rep = {"voice": {"speech_rms_dbfs": round(v_rms_db, 2), "peak_dbfs": round(v_peak_db, 2)}, "sr": MIX_SR,
           "assets_license": "CC0 1.0, self-generated (pipeline/assets/LICENSES.md)"}
    # music bed
    if spec.music:
        mp = ASSETS / "music" / f"{spec.music}.wav"
        if not mp.exists():
            raise SystemExit(f"music bed not found: {mp} (see pipeline/assets/LICENSES.md)")
        m = _load_audio(mp).astype(np.float64)
        m = np.tile(m, int(math.ceil(n / len(m))))[:n]
        m_rms_db = _db(np.sqrt((m ** 2).mean()))
        tgt = np.where(mask, spec.music_db, spec.music_gap_db) + v_rms_db - m_rms_db   # dB gain per sample
        g = 10 ** (_smooth_gain(tgt) / 20)
        fade = int(0.15 * MIX_SR)                  # loop point: short fade at the very end (Reel loops to frame 0)
        g[-fade:] *= np.linspace(1, 0, fade)
        bed = m * g
        mixv += bed
        under = bed[mask] if mask.any() else bed
        gaps = bed[~mask] if (~mask).any() else bed
        rep["music"] = {"file": str(mp.relative_to(PIPELINE)), "target_under_speech_db": spec.music_db,
                        "target_gaps_db": spec.music_gap_db,
                        "measured_under_speech_rel_db": round(_db(np.sqrt((under ** 2).mean())) - v_rms_db, 2),
                        "measured_gaps_rel_db": round(_db(np.sqrt((gaps ** 2).mean())) - v_rms_db, 2)}
    # SFX
    evs = sfx_events(tl, spec, beats)
    placed = []
    for t, name, gdb, why in evs:
        p = ASSETS / "sfx" / f"{name}.wav"
        if not p.exists():
            raise SystemExit(f"SFX not found: {p} (have {sorted(x.stem for x in (ASSETS / 'sfx').glob('*.wav'))})")
        x = _load_audio(p).astype(np.float64)
        lvl = v_peak_db + SFX_LEVEL_DB.get(name, -14.0) + spec.sfx_db + gdb
        x = x / (np.abs(x).max() or 1) * 10 ** (lvl / 20)
        t_on = max(0.0, t - SFX_LEAD.get(name, 0.0))
        i0 = int(t_on * MIX_SR)
        if i0 >= n:
            continue
        seg = x[:n - i0]
        mixv[i0:i0 + len(seg)] += seg
        placed.append({"t": round(t, 3), "start": round(t_on, 3), "sfx": name, "level_dbfs": round(lvl, 1), "why": why})
    rep["sfx"] = placed
    pk = float(np.abs(mixv).max())
    if pk > 0.95:                                   # gentle safety: scale down rather than clip
        mixv *= 0.95 / pk
        rep["limited_by_db"] = round(_db(0.95 / pk), 2)
    import wave
    out = folder / "audio" / "mix_v3.wav"
    with wave.open(str(out), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(MIX_SR)
        wf.writeframes((np.clip(mixv, -1, 1) * 32767).astype("<i2").tobytes())
    rep["mix"] = str(out.relative_to(folder))
    rep["mix_peak_dbfs"] = round(_db(np.abs(mixv).max()), 2)
    (folder / "out").mkdir(exist_ok=True)
    (folder / "out" / "audio_mix_report.json").write_text(json.dumps(rep, indent=1) + "\n")
    return rep


# ---------------- validation ----------------
FILLER = re.compile(r"\b(in this video|you'?ll learn|today we|hey guys|let'?s dive|without further ado)\b", re.I)


def validate_spec(spec: ReelSpec):
    errs = []
    if not spec.segments:
        errs.append("no segments")
    for s in spec.segments:
        if FILLER.search(s.text) or s.id.lower() in ("learn", "agenda", "intro"):
            errs.append(f"filler/agenda segment not allowed: {s.id}: {s.text[:60]}")
    h = spec.hook
    if not 3 <= len(h.get("options", [])) <= 5:   # 2026-10-06 viral playbook: style-mode Reels write 5 (v4 enforces)
        errs.append("hook needs 3-5 options (style mode: exactly 5)")
    for o in h.get("options", []):
        if len(o["screen"].split()) > HOOK_MAX_WORDS:
            errs.append(f"hook screen text > {HOOK_MAX_WORDS} words: {o['screen']}")
    ch = h["options"][h["chosen"]]
    if _norm_word(spec.segments[0].text.split()[0]) != _norm_word(ch["spoken"].split()[0]):
        errs.append("first segment must start with the chosen hook's spoken line")
    sc = spec.topic_score
    tot = sum(sc.values())
    if tot < MIN_TOPIC_SCORE or min(sc.values()) < 3:
        errs.append(f"topic score {tot} (min {min(sc.values())}) below bar")
    if errs:
        raise SystemExit("SPEC INVALID:\n  " + "\n  ".join(errs))


def resolve_beats(tl, spec):
    """Global beat times: every scene start + declared beats. Returns (beats, report)."""
    beats = []
    for i, seg in enumerate(spec.segments):
        st = tl["segments"][i]["start"] if i else 0.0
        beats.append(st)
        for b in seg.beats:
            if isinstance(b, (int, float)):
                beats.append(st + float(b))
            elif isinstance(b, str):
                beats.append(tl["segments"][i]["start"] + word_local(tl, i, b))
            else:
                beats.append(tl["segments"][i]["start"] + word_local(tl, i, *b))
    sts, steps = resolve_overlays(tl, spec)
    beats += [t0 for t0, _, _ in sts] + steps      # v3 stickers / dock steps are visual changes too
    beats.append(tl["voice_end"])  # tail = loop back to hook frame (visual change)
    beats = sorted(set(round(b, 3) for b in beats))
    gaps = [(beats[k + 1] - beats[k], beats[k]) for k in range(len(beats) - 1)]
    worst = max(gaps, default=(0, 0))
    return beats, worst


# ---------------- rendering ----------------
_G: dict = {}


def _ref_time(tl, spec, seg_id, ref):
    """Global time of a beat ref (word / ("word", n) / float s from scene start) inside segment seg_id."""
    ids = [s.id for s in spec.segments]
    if seg_id not in ids:
        raise SystemExit(f"unknown segment id {seg_id!r} (have {ids})")
    i = ids.index(seg_id)
    st = tl["segments"][i]["start"] if i else 0.0
    if ref is None:
        return st
    if isinstance(ref, (int, float)):
        return st + float(ref)
    if isinstance(ref, str):
        return tl["segments"][i]["start"] + word_local(tl, i, ref)
    return tl["segments"][i]["start"] + word_local(tl, i, *ref)


def resolve_overlays(tl, spec):
    """Sticker windows [(t0, t1, Sticker)] (one at a time) and dock step starts [t per item]."""
    ids = [s.id for s in spec.segments]
    sts = []
    for st in spec.stickers:
        if not isinstance(st.at, (str, tuple, list)):
            raise SystemExit(f"sticker {st.text!r}: `at` must be a spoken word (voice sync), got {st.at!r}")
        t0 = _ref_time(tl, spec, st.seg, st.at)
        i = ids.index(st.seg)
        if st.until is None:
            t1 = tl["segments"][i]["end"]
        elif isinstance(st.until, (int, float)):
            t1 = t0 + float(st.until)
        else:
            t1 = _ref_time(tl, spec, st.seg, st.until)
        sts.append([t0, min(t1, tl["voice_end"]), st])
    sts.sort(key=lambda r: r[0])
    for k in range(len(sts) - 1):                 # one sticker at a time: the next one replaces the previous
        sts[k][1] = min(sts[k][1], sts[k + 1][0])
    steps = []
    if spec.dock:
        if len(spec.dock.steps) != len(spec.dock.items):
            raise SystemExit("dock: steps and items must have the same length")
        for stp in spec.dock.steps:
            if isinstance(stp, str):
                steps.append(_ref_time(tl, spec, stp, None))
            else:
                steps.append(_ref_time(tl, spec, stp[0], tuple(stp[1:]) if len(stp) > 2 else stp[1]))
        if steps != sorted(steps):
            raise SystemExit("dock: steps must be in time order")
    return [tuple(r) for r in sts], steps


def _prep_overlays(spec, tl):
    _G["stickers"], _G["dock_steps"] = resolve_overlays(tl, spec)


def dock_state(t):
    """(visible, current index, seconds since that step started) for the progress dock at time t."""
    spec, steps = _G["spec"], _G.get("dock_steps") or []
    if not spec.dock or not steps:
        return False, -1, 9.0
    cur = -1
    for i, s0 in enumerate(steps):
        if t >= s0 - 1e-6:
            cur = i
    if cur < 0 and not spec.dock.show_before_first:
        return False, -1, 9.0
    return True, cur, (t - steps[cur]) if cur >= 0 else 9.0


def draw_overlays(c, t):
    """Stickers + dock on top of the scene (render_at), before the progress bar."""
    for t0, t1, st in _G.get("stickers", ()):
        if t0 - 1e-6 <= t < t1:
            d = t - t0
            s = sticker_scale(d)
            if t1 - t < 0.08:                         # quick shrink-out
                s *= max(0.0, (t1 - t) / 0.08)
            c.sticker(st.text, st.x, st.y, angle=st.angle + 1.2 * math.sin(t * 2.4), fill=st.fill, color=st.color,
                      size=st.size, scale=s)
            break
    vis, cur, since = dock_state(t)
    if vis:
        c.progress_dock(_G["spec"].dock.items, cur, since)


def scene_index(t, tl):
    if t >= tl["voice_end"]:
        return None
    for i, s in enumerate(tl["segments"]):
        if t < s["end"] or i == len(tl["segments"]) - 1:
            if i == 0 or t >= s["start"]:
                return i
    return len(tl["segments"]) - 1


def render_at(t, raw=False):
    """Frame at time t. raw=True skips the beat punch-in zoom (used by the sync check so punches can't fake a beat)."""
    spec, tl, thc = _G["spec"], _G["tl"], _G["thc"]
    img = Image.new("RGB", (W, H), thc["BG"])
    draw_bg(img, t, thc)
    idx = scene_index(t, tl)
    if idx is None:  # tail
        if spec.tail_scene:
            c = SceneCtx(img, t, t - tl["voice_end"], None, tl, thc, spec)
            spec.tail_scene(c)
        else:
            c = SceneCtx(img, 0.0, 0.0, 0, tl, thc, spec)
            spec.segments[0].scene(c)
        _G["last_rec"] = c.rec
        return img
    st = 0.0 if idx == 0 else tl["segments"][idx]["start"]
    c = SceneCtx(img, t, t - st, idx, tl, thc, spec)
    spec.segments[idx].scene(c)
    c.rec = [r for r in c.rec if r[1] != "progress_bar"]   # scenes call c.progress_bar(); drawn once, on top, below
    draw_overlays(c, t)
    c.progress_bar()
    _G["last_rec"] = c.rec
    return img if raw else punch(img, t)


def frame_zone(t, rec):
    """Safe-zone result for one rendered frame: extremes + violations of its tracked text boxes (after punch-in)."""
    tail = scene_index(t, _G["tl"]) is None
    s = 1.0 if tail else 1 + _G["spec"].punch_amp * punch_env(t)
    idx = scene_index(t, _G["tl"])
    sid = "tail" if idx is None else _G["spec"].segments[idx].id
    ext = {"top": 9e9, "bottom": -9e9, "left": 9e9, "right": -9e9, "right_lower": -9e9, "head_top": 9e9, "head_bottom": -9e9}
    viol = []
    dock_on = (not tail) and _G["spec"].dock is not None and dock_state(t)[0]
    for bb, label, kind, role in rec:
        v, (x0, y0, x1, y1) = zone_violations(bb, role, s)
        if dock_on and role not in ("dock", "bar") and bb[3] > DOCK_TOP_LIMIT and bb[1] < DOCK_Y + DOCK_H + 10:
            v.append(("dock_overlap", round(bb[3], 1), DOCK_TOP_LIMIT))
        ext["top"] = min(ext["top"], y0); ext["bottom"] = max(ext["bottom"], y1)
        ext["left"] = min(ext["left"], x0); ext["right"] = max(ext["right"], x1)
        if y1 > H / 2:
            ext["right_lower"] = max(ext["right_lower"], x1)
        if role == "heading":
            ext["head_top"] = min(ext["head_top"], y0); ext["head_bottom"] = max(ext["head_bottom"], y1)
        for rule, val, lim in v:
            viol.append({"t": round(t, 3), "scene": sid, "label": label[:60], "kind": kind, "role": role, "rule": rule,
                         "value": val, "limit": lim, "punch_scale": round(s, 4),
                         "bbox": [round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)]})
    return {"n": len(rec), "ext": ext, "viol": viol}


def safe_zone_summary(frames, out_json=None):
    """Aggregate per-frame results -> PASS/FAIL report (one row per distinct label+rule, with its worst frame)."""
    ext = {"top": 9e9, "bottom": -9e9, "left": 9e9, "right": -9e9, "right_lower": -9e9, "head_top": 9e9, "head_bottom": -9e9}
    rows, n_items = {}, 0
    for fz in frames:
        n_items += fz["n"]
        for k, v in fz["ext"].items():
            ext[k] = min(ext[k], v) if k in ("top", "left", "head_top") else max(ext[k], v)
        for v in fz["viol"]:
            key = (v["scene"], v["label"], v["rule"])
            r = rows.get(key)
            if r is None:
                rows[key] = dict(v, frames=1, first_t=v["t"])
            else:
                r["frames"] += 1
                worse = v["value"] < r["value"] if v["rule"] in ("top", "left", "heading_top") else v["value"] > r["value"]
                if worse:
                    r.update({k2: v[k2] for k2 in ("t", "value", "bbox", "punch_scale")})
    ext = {k: (round(v, 1) if abs(v) < 1e9 else None) for k, v in ext.items()}
    limits = {"SAFE_TOP": SAFE_TOP, "SAFE_BOTTOM": SAFE_BOTTOM, "bottom_y": H - SAFE_BOTTOM, "SAFE_SIDE": SAFE_SIDE,
              "SAFE_RIGHT_LOWER": SAFE_RIGHT_LOWER, "right_lower_x": W - SAFE_RIGHT_LOWER,
              "SAFE_HEAD_TOP": SAFE_HEAD_TOP, "SAFE_HEAD_BOTTOM": SAFE_HEAD_BOTTOM, "SAFE_PAD": SAFE_PAD}
    rep = {"rule": "Safe zone (user, 2026-09-26, top heading was cut off): all text inside SAFE_TOP/SAFE_BOTTOM/SAFE_SIDE",
           "limits": limits, "frames_checked": len(frames), "text_boxes_checked": n_items, "extremes_on_screen": ext,
           "violations": sorted(rows.values(), key=lambda r: r["first_t"])}
    rep["result"] = "PASS" if not rows and frames else "FAIL"
    lines = [f"SAFE ZONE  frames={len(frames)} boxes={n_items}  on-screen extremes: top={ext['top']} (>= {SAFE_TOP}) "
             f"bottom={ext['bottom']} (<= {H - SAFE_BOTTOM}) left={ext['left']} right={ext['right']} (70..{W - SAFE_SIDE}) "
             f"lower-right={ext['right_lower']} (<= {W - SAFE_RIGHT_LOWER}) headings={ext['head_top']}..{ext['head_bottom']} "
             f"({SAFE_HEAD_TOP}..{SAFE_HEAD_BOTTOM})"]
    for r in rep["violations"][:40]:
        lines.append(f"  OUT  {r['scene']}: {r['label']!r} {r['rule']} {r['value']} vs {r['limit']} "
                     f"(t={r['t']}s, {r['frames']} frames, bbox {r['bbox']})")
    lines.append(f"SAFE ZONE RESULT: {rep['result']}")
    if out_json:
        Path(out_json).write_text(json.dumps(rep, indent=1) + "\n")
    return rep["result"] == "PASS", rep, "\n".join(lines)


def punch_env(t):
    """0..1 envelope: fast rise (0.08 s) after each punch beat, eased decay over 0.5 s."""
    best = 0.0
    for b in _G.get("punches", ()):
        d = t - b
        if d < 0 or d > 0.6:
            continue
        e = d / 0.08 if d < 0.08 else 1 - ease_out((d - 0.08) / 0.5)
        best = max(best, e)
    return best


def punch(img, t):
    amp = _G["spec"].punch_amp
    e = punch_env(t) if amp else 0.0
    if e <= 0.001:
        return img
    s = 1 + amp * e
    cw, ch = W / s, H / s
    x0, y0 = (W - cw) / 2, (H - ch) / 2
    return img.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def _render_frame(i):
    t = i / FPS
    raw = render_at(t, raw=True)
    fz = frame_zone(t, _G["last_rec"])
    sig = raw.convert("L").resize((SIG_W, SIG_H), Image.BILINEAR).tobytes()
    img = raw if scene_index(t, _G["tl"]) is None else punch(raw, t)
    if i in _G["qa_idx"]:
        img.save(_G["qa_dir"] / f"{_G['qa_idx'][i]}.png")
    return img.tobytes(), sig, fz


def _zone_frame(i):
    t = i / FPS
    render_at(t, raw=True)
    return frame_zone(t, _G["last_rec"])


def safe_check_only(spec, tl, theme, beats=()):
    """--safe-check: render every frame (no mp4, no QA files) and run the safe-zone check."""
    n = int(math.ceil(tl["total"] * FPS))
    _G.update(spec=spec, tl=tl, thc=theme_constants(theme), punches=punch_times([b for b in beats if b < tl["voice_end"]]))
    _prep_overlays(spec, tl)
    with Pool(8) as pool:
        frames = list(pool.imap(_zone_frame, range(n), chunksize=8))
    return safe_zone_summary(frames, Path(spec.folder) / "out" / "safe_zone_report.json")


def qa_frames(tl, n):
    m = {0: "frame0"}
    for i, s in enumerate(tl["segments"]):
        st = 0.0 if i == 0 else s["start"]
        for tag, tt in (("a_start", st + 0.25), ("b_mid", (st + s["end"]) / 2), ("c_end", s["end"] - 0.15)):
            fi = min(n - 1, max(0, int(tt * FPS)))
            m.setdefault(fi, f"{i:02d}_{s['id']}_{tag}")
    m.setdefault(n - 1, "zz_last_frame")
    return m


def load_theme(spec, commit=True):
    """Reuse out/theme.json on rebuilds; otherwise pick the next rotated theme.
    --plan / --preview use commit=False so palette-history.json is only advanced by a real build."""
    tj = Path(spec.folder) / "out" / "theme.json"
    if tj.exists():
        return get_theme(json.loads(tj.read_text())["id"])
    th = pick_next_theme(prefer=spec.theme_prefer, commit=commit)
    if not commit:
        return th
    tj.parent.mkdir(parents=True, exist_ok=True)
    tj.write_text(json.dumps({"id": th["id"], "label": th.get("label"), "accent_hex": th["accent_hex"]}, indent=2) + "\n")
    return th


def punch_times(beats):
    out, last = [], -9.0
    for b in beats:
        if b - last >= PUNCH_MIN_GAP:
            out.append(b); last = b
    return out


def render_video(spec, tl, theme, beats=()):
    out = Path(spec.folder) / "out"
    qa = out / "qa"
    if qa.exists():
        shutil.rmtree(qa)
    qa.mkdir(parents=True)
    n = int(math.ceil(tl["total"] * FPS))
    _G.update(spec=spec, tl=tl, thc=theme_constants(theme), qa_idx=qa_frames(tl, n), qa_dir=qa,
              punches=punch_times([b for b in beats if b < tl["voice_end"]]))
    _prep_overlays(spec, tl)
    mp4 = out / "reel.mp4"
    audio = Path(spec.folder) / "audio" / ("mix_v3.wav" if _G.get("mixed") else "voice_v2.wav")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-i", str(audio), "-c:v", "libx264", "-preset", "medium",
           "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
           "-shortest", "-movflags", "+faststart", str(mp4)]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    change, prev = [0.0], None     # change[i] = % of pixels that changed (>12 luma) between frame i-1 and i (pre-punch)
    zones = []                     # per-frame safe-zone results (draw-time text boxes)
    with Pool(8) as pool:
        for k, (buf, sig, fz) in enumerate(pool.imap(_render_frame, range(n), chunksize=6)):
            ff.stdin.write(buf)
            zones.append(fz)
            cur = np.frombuffer(sig, dtype=np.uint8).astype(np.int16)
            if prev is not None:
                change.append(float((np.abs(cur - prev) > 12).mean() * 100))
            prev = cur
            if k % 300 == 0:
                print(f"frames {k}/{n}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise RuntimeError("ffmpeg mux failed")
    _G["change"] = change
    _G["zones"] = zones
    return mp4


# ---------------- voice sync check ----------------
def word_beats(tl, spec):
    """Word-keyed beats [(t, seg_id, word, n)] and time-offset beats that are NOT keyed to a word [(t, seg_id, offset)]."""
    wb, tb = [], []
    for i, seg in enumerate(spec.segments):
        st = tl["segments"][i]["start"] if i else 0.0
        for b in seg.beats:
            if isinstance(b, (int, float)):
                if float(b) > 0:
                    tb.append((round(st + float(b), 3), seg.id, float(b)))
            else:
                w, n = (b, 0) if isinstance(b, str) else (b[0], b[1] if len(b) > 1 else 0)
                wb.append((round(tl["segments"][i]["start"] + word_local(tl, i, w, n), 4), seg.id, w, n))
    seen = {(t, sid) for t, sid, _, _ in wb}
    for st in spec.stickers:                       # v3: a sticker must visibly land on its word too
        w, n = (st.at, 0) if isinstance(st.at, str) else (st.at[0], st.at[1] if len(st.at) > 1 else 0)
        t = round(_ref_time(tl, spec, st.seg, st.at), 4)
        if (t, st.seg) not in seen:
            wb.append((t, st.seg, f"sticker:{w}", n))
    return wb, tb


def sync_check(tl, spec, change, out_json=None):
    """Measure, on the rendered (pre-punch) frames, when the frame visibly changes around each word-keyed beat.
    offset = first frame of the visual change - word start (edge-tts WordBoundary time). PASS if every word beat has a
    visible change with |offset| <= SYNC_FAIL and no beat is a bare time offset (every beat must name its word)."""
    d = np.asarray(change, dtype=float)
    jump = np.zeros_like(d)
    for i in range(1, len(d)):
        jump[i] = d[i] - float(np.median(d[max(0, i - 5):i]))
    wb, tb = word_beats(tl, spec)
    rows, fails = [], []
    for tw, sid, w, n in wb:
        lo = max(1, int(math.floor((tw - SYNC_SEARCH) * FPS)))
        hi = min(len(d) - 1, int(math.ceil((tw + SYNC_SEARCH) * FPS)))
        win = list(range(lo, hi + 1))
        peak = max((jump[i] for i in win), default=0.0)
        row = {"segment": sid, "word": w, "n": n, "word_t": tw, "peak_change_pct": round(peak, 3)}
        if peak < SYNC_MIN_JUMP:
            row.update(onset_t=None, offset=None, status="NO_VISUAL")
        else:
            # onsets = frames where a new visible change starts (jump over the recent-motion baseline); the one closest
            # to the word is this beat's visual (a scene cut or another beat nearby must not mask it)
            starts = [i for i in win if jump[i] >= SYNC_MIN_JUMP and jump[i - 1] < SYNC_MIN_JUMP]
            if not starts:
                # continuous high motion in the window (no rising edge) — use peak jump frame
                best = max(win, key=lambda i: jump[i])
            else:
                best = min(starts, key=lambda i: abs(i / FPS - tw))
            off = best / FPS - tw
            row.update(onset_t=round(best / FPS, 3), offset=round(off, 3),
                       status="OK" if abs(off) <= SYNC_TARGET else ("WARN" if abs(off) <= SYNC_FAIL else "LATE/EARLY"))
        if row["status"] in ("NO_VISUAL", "LATE/EARLY"):
            fails.append(row)
        rows.append(row)
    offs = [abs(r["offset"]) for r in rows if r["offset"] is not None]
    rep = {"target_s": SYNC_TARGET, "fail_above_s": SYNC_FAIL, "word_beats": len(rows),
           "max_abs_offset_s": round(max(offs), 3) if offs else None,
           "mean_abs_offset_s": round(sum(offs) / len(offs), 3) if offs else None,
           "unkeyed_time_beats": [{"t": t, "segment": sid, "offset_s": o} for t, sid, o in tb],
           "frame_quantum_s": round(1 / FPS, 3), "beats": rows,
           "change_pct_per_frame": [round(x, 3) for x in d.tolist()]}
    ok = not fails and not tb and bool(rows)
    rep["result"] = "PASS" if ok else "FAIL"
    lines = [f"SYNC  word beats={len(rows)}  max |offset|={rep['max_abs_offset_s']} s  mean={rep['mean_abs_offset_s']} s  "
             f"(target <= {SYNC_TARGET}, fail > {SYNC_FAIL})"]
    for r in rows:
        if r["status"] != "OK":
            lines.append(f"  {r['status']:10s} {r['segment']}:{r['word']}#{r['n']} word={r['word_t']} onset={r['onset_t']}")
    for t, sid, o in tb:
        lines.append(f"  UNKEYED    {sid}: beat at +{o}s is not tied to a spoken word (use the word instead)")
    lines.append(f"SYNC RESULT: {rep['result']}")
    if out_json:
        Path(out_json).write_text(json.dumps(rep, indent=1) + "\n")
    return ok, rep, "\n".join(lines)


def preview(spec, tl, theme, secs, beats=()):
    out = Path(spec.folder) / "out" / "qa"
    out.mkdir(parents=True, exist_ok=True)
    _G.update(spec=spec, tl=tl, thc=theme_constants(theme), punches=punch_times([b for b in beats if b < tl["voice_end"]]))
    _prep_overlays(spec, tl)
    for s in secs:
        render_at(s).save(out / f"preview_{s:06.2f}.png")
        fz = frame_zone(s, _G["last_rec"])
        print("preview", s, "safe zone OK" if not fz["viol"] else "SAFE ZONE FAIL:")
        for v in fz["viol"]:
            print(f"   {v['label']!r} {v['rule']} {v['value']} vs {v['limit']} bbox={v['bbox']}")


# ---------------- artifacts ----------------
def write_cover(spec, theme):
    """Cover via thumbnail.make_cover; it raises if cover text leaves the 4:5 feed crop / 3:4 grid crop (with margin)."""
    import thumbnail
    p = thumbnail.make_cover(title=spec.cover_title, topic_key=spec.cover_topic_key,
                             out_path=Path(spec.folder) / "out/cover.png", subline=spec.cover_subline, theme=theme,
                             font_pair=_FONTS["pair"])
    return p, thumbnail.LAST_COVER_CHECK


def load_fonts(spec, theme, commit=True):
    """Reuse out/fonts.json on rebuilds; otherwise pick a topic-matched pair that differs from the previous Reel.
    --plan / --preview use commit=False so font-history.json is only advanced by a real build."""
    fj = Path(spec.folder) / "out" / "fonts.json"
    if fj.exists():
        d = json.loads(fj.read_text())
        pair = get_pair(d["id"]); pair["topic_type"] = d.get("topic_type", spec.topic_type)
        return pair
    pair = pick_font_pair(spec.topic_type, theme=theme, prefer=spec.font_prefer, commit=commit)
    if commit:
        fj.parent.mkdir(parents=True, exist_ok=True)
        fj.write_text(json.dumps({"id": pair["id"], "label": pair["label"], "topic_type": pair["topic_type"],
                                  "why": pair["why"], "mono": "JetBrains Mono"}, indent=2) + "\n")
    return pair


def write_caption(spec):
    from seo_tags import seo_for
    seo = seo_for(spec.seo_topic)
    tags = seo["hashtags"][:5]
    bad = [t for t in tags if not re.fullmatch(r"#[a-z0-9]{2,40}", t)]
    if len(tags) != 5 or bad:
        raise SystemExit(f"hashtag problem: {tags} bad={bad}")
    # SHORT caption by default (rule 2026-09-26): hook line, CTA line, blank, exactly 5 hashtags, @bytecodemedia.
    # caption_line2 / caption_body stay in the spec for back-compat; set env BCM_LONG_CAPTION=1 for the old format.
    if os.environ.get("BCM_LONG_CAPTION") == "1":
        text = "\n".join([spec.caption_line1, "", spec.caption_line2, "", spec.caption_body.strip(), "",
                          seo["keywords_line"], "", spec.caption_cta, "", " ".join(tags), "@bytecodemedia"]) + "\n"
    else:
        from seo_tags import build_short_caption
        text = build_short_caption(spec.seo_topic, line1=spec.caption_line1, cta=spec.caption_cta, seo=seo)
    out = Path(spec.folder) / "out"
    (out / "caption_seo.txt").write_text(text)
    (out / "caption.txt").write_text(text)
    (out / "alt_text.txt").write_text(spec.alt_text.strip() + "\n")
    return tags, seo


def write_meta(spec):
    out = Path(spec.folder) / "out"
    h = spec.hook
    sc = spec.topic_score
    lines = [f"TOPIC: {spec.title}   SCORE: " + " ".join(f"{k}{v}" for k, v in sc.items()) + f" = {sum(sc.values())}"]
    for i, o in enumerate(h["options"]):
        lines.append(f"HOOK {'ABCDE'[i]} [{o['formula']}] spoken: \"{o['spoken']}\" | screen: \"{o['screen']}\" | {o['score']}/20")
    lines.append(f"CHOSEN: {'ABC'[h['chosen']]} — reason: {h['reason']}")
    lines.append(f"OPEN LOOP: {h['open_loop']}")
    (out / "hook.txt").write_text("\n".join(lines) + "\n")
    (out / "topic_score.txt").write_text(
        "B(broad) T(trending) E(easy) S(shareable) F(fit), 1-5 each\n" +
        "\n".join(f"{k}: {v}" for k, v in sc.items()) + f"\nTOTAL: {sum(sc.values())}/25 (bar >= {MIN_TOPIC_SCORE}, none < 3)\n")
    (out / "sources.txt").write_text("\n".join(spec.sources) + "\n")


def run_pacing(spec):
    out = Path(spec.folder) / "out"
    cmd = [sys.executable, str(PACING_SCRIPT), str(out / "reel.mp4"), "--json", str(out / "pacing_report.json")]
    if _G.get("mixed"):   # v3: the music bed would hide dead air -> onset / dead-air / tail checks on the voice track
        cmd += ["--voice", str(Path(spec.folder) / "audio" / "voice_v2.wav")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout)
    return r.returncode == 0, r.stdout


def main(spec: ReelSpec):
    # 2026-09-29 (user): v2 is LEGACY. Every v2 Reel looked the same (dark card, numbered step bar, AndrewNeural).
    if os.environ.get("BCM_ALLOW_V2") != "1":
        raise SystemExit("build_reel_v2 is LEGACY (2026-09-29): build new Reels with pipeline/build_reel_v4.py "
                         "(copy pipeline/templates/reel_v4_example/, see its README). Multi-format rotation: NEVER reuse "
                         "the same layout, format or voice back to back. Set BCM_ALLOW_V2=1 only to rebuild an OLD v2 Reel.")
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true")
    ap.add_argument("--preview", default=None)
    ap.add_argument("--force-tts", action="store_true")
    ap.add_argument("--safe-check", action="store_true", help="render all frames, run only the safe-zone check (no mp4)")
    a = ap.parse_args()
    spec.folder = Path(spec.folder)
    for d in ("assets", "audio", "out"):
        (spec.folder / d).mkdir(parents=True, exist_ok=True)
    validate_spec(spec)
    tl = build_voice(spec, force=a.force_tts)
    beats, worst = resolve_beats(tl, spec)
    print(f"voice_end={tl['voice_end']:.2f}s total={tl['total']:.2f}s first_word={tl['first_word']:.3f}s")
    for s in tl["segments"]:
        print(f"  {s['id']:12s} {s['start']:6.2f} -> {s['end']:6.2f}  pauses_compressed={s['pauses_compressed']}")
    print(f"planned beats={len(beats)} worst gap={worst[0]:.2f}s at {worst[1]:.2f}s (limit {MAX_BEAT_GAP})")
    if worst[0] > MAX_BEAT_GAP:
        raise SystemExit(f"PLAN FAIL: no planned beat for {worst[0]:.2f}s starting at {worst[1]:.2f}s — add a beat")
    if tl["first_word"] is not None and tl["first_word"] > 0.2:
        raise SystemExit(f"PLAN FAIL: first word at {tl['first_word']:.3f}s")
    mixrep = build_mix(spec, tl, beats)
    _G["mixed"] = mixrep is not None
    if mixrep:
        mu = mixrep.get("music", {})
        mtxt = (f"music {mu['file']} under speech {mu['measured_under_speech_rel_db']} dB / gaps "
                f"{mu['measured_gaps_rel_db']} dB rel. voice") if mu else "music off"
        print(f"audio v3: {len(mixrep['sfx'])} SFX ({', '.join(sorted({e['sfx'] for e in mixrep['sfx']})) or '-'}); "
              f"{mtxt} -> audio/mix_v3.wav")
    else:
        print("audio v3: off (voice only)")
    dry = bool(a.plan or a.preview or a.safe_check)
    theme = load_theme(spec, commit=not dry)
    print(f"theme={theme['id']}")
    pair = load_fonts(spec, theme, commit=not dry)
    set_font_pair(pair)
    print(f"fonts={pair['id']} ({pair['label']}) topic_type={pair.get('topic_type')}")
    if a.plan:
        return
    if a.preview:
        preview(spec, tl, theme, [float(x) for x in a.preview.split(",")], beats)
        return
    if a.safe_check:
        zok, _, ztxt = safe_check_only(spec, tl, theme, beats)
        print(ztxt)
        sys.exit(0 if zok else 1)
    wb, tb = word_beats(tl, spec)
    if tb:
        raise SystemExit("PLAN FAIL (voice sync): beats must name their spoken word, not a time offset: "
                         + ", ".join(f"{sid} +{o}s" for _, sid, o in tb))
    render_video(spec, tl, theme, beats)
    sync_ok, sync_rep, sync_txt = sync_check(tl, spec, _G["change"], Path(spec.folder) / "out" / "sync_report.json")
    print(sync_txt)
    zone_ok, zone_rep, zone_txt = safe_zone_summary(_G["zones"], Path(spec.folder) / "out" / "safe_zone_report.json")
    _, cover_chk = write_cover(spec, theme)
    zone_rep["cover"] = cover_chk
    (Path(spec.folder) / "out" / "safe_zone_report.json").write_text(json.dumps(zone_rep, indent=1) + "\n")
    print(zone_txt)
    print(f"COVER SAFE ZONE: {cover_chk['result']}  text y {cover_chk['text_top']}..{cover_chk['text_bottom']} "
          f"(4:5 crop {cover_chk['crop_4x5']} / 3:4 crop {cover_chk['crop_3x4']}, margin {cover_chk['margin']})")
    zone_ok = zone_ok and cover_chk["result"] == "PASS"
    tags, _ = write_caption(spec)
    write_meta(spec)
    ok, report = run_pacing(spec)
    (spec.folder / "out" / "build_summary.json").write_text(json.dumps({
        "title": spec.title, "theme": theme["id"], "duration": tl["total"], "voice_end": tl["voice_end"],
        "first_word": tl["first_word"], "planned_worst_beat_gap": worst[0], "hashtags": tags,
        "pacing_pass": ok, "slot": spec.slot_note, "font_pair": _FONTS["pair"]["id"],
        "font_label": _FONTS["pair"]["label"], "sync_pass": sync_ok, "sync_max_abs_offset_s": sync_rep["max_abs_offset_s"],
        "safe_zone_pass": zone_ok, "safe_zone_extremes": zone_rep["extremes_on_screen"],
        "audio_v3": bool(_G.get("mixed")), "sfx_count": len(mixrep["sfx"]) if mixrep else 0,
        "music": (mixrep or {}).get("music", {}).get("file"),
        "music_under_speech_rel_db": (mixrep or {}).get("music", {}).get("measured_under_speech_rel_db"),
        "stickers": [st.text for st in spec.stickers], "dock_items": len(spec.dock.items) if spec.dock else 0},
        indent=2) + "\n")
    print("PACING", "PASS" if ok else "FAIL")
    print("SYNC", "PASS" if sync_ok else "FAIL")
    print("SAFE ZONE", "PASS" if zone_ok else "FAIL")
    if not (ok and sync_ok and zone_ok):
        sys.exit(1)
