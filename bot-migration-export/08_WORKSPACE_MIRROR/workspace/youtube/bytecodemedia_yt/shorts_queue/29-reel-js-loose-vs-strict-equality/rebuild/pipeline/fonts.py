#!/usr/bin/env python3
"""fonts — per-Reel, topic-matched font pairs (user rule 2026-09-25: "font per video").

Every Reel picks ONE display/label pair that suits its topic style; the video frames (build_reel_v2.py) and the
cover (thumbnail.make_cover) use the SAME pair. Consecutive Reels get different pairs (font-history.json).
Code blocks always stay JetBrains Mono (MONO).

    from fonts import pick_font_pair, load_font
    pair = pick_font_pair("code", theme=theme, commit=True)   # commit=False for --plan / --preview / tests
    f = load_font(pair, 58, 800)                               # 800 = headline, 700 = bold, <=600 = label

Topic types (TOPIC_POOLS): code, ai_news, vs, backend, mistakes, general.
Only fonts installed in /usr/share/fonts/truetype/sand-box/google/ are used; variable fonts get their weight
(and width / optical-size) axes set explicitly, so "ExtraBold" is really 800.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from PIL import ImageFont

FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
HISTORY = Path("/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/rebuild/state/font-history.json")
MONO = str(FONT_DIR / "JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf")

# face id -> file (static files: one per weight; variable files: axes set at load time)
FACES = {
    "inter_tight": FONT_DIR / "Inter Tight/InterTight-VariableFont_wght.ttf",
    "inter": FONT_DIR / "Inter/Inter-VariableFont_opsz,wght.ttf",
    "space_grotesk": FONT_DIR / "Space Grotesk/SpaceGrotesk-VariableFont_wght.ttf",   # weight 300-700
    "outfit": FONT_DIR / "Outfit/Outfit-VariableFont_wght.ttf",
    "archivo": FONT_DIR / "Archivo/Archivo-VariableFont_wdth,wght.ttf",
    "archivo_narrow": FONT_DIR / "Archivo Narrow/ArchivoNarrow-VariableFont_wght.ttf",  # weight 400-700
    "montserrat": FONT_DIR / "Montserrat/Montserrat-VariableFont_wght.ttf",
    "poppins_900": FONT_DIR / "Poppins/Poppins-Black.ttf",
    "poppins_800": FONT_DIR / "Poppins/Poppins-ExtraBold.ttf",
    "poppins_700": FONT_DIR / "Poppins/Poppins-Bold.ttf",
    "poppins_600": FONT_DIR / "Poppins/Poppins-SemiBold.ttf",
    # ---- v4 multi-format faces (2026-09-29) ----
    "anton": FONT_DIR / "Anton/Anton-Regular.ttf",
    "archivo_black": FONT_DIR / "Archivo Black/ArchivoBlack-Regular.ttf",
    "bebas": FONT_DIR / "Bebas Neue/BebasNeue-Regular.ttf",
    "dela": FONT_DIR / "Dela Gothic One/DelaGothicOne-Regular.ttf",
    "permanent_marker": FONT_DIR / "Permanent Marker/PermanentMarker-Regular.ttf",
    "kalam_700": FONT_DIR / "Kalam/Kalam-Bold.ttf",
    "kalam_400": FONT_DIR / "Kalam/Kalam-Regular.ttf",
    "caveat_brush": FONT_DIR / "Caveat Brush/CaveatBrush-Regular.ttf",
    "caveat": FONT_DIR / "Caveat/Caveat-VariableFont_wght.ttf",
    "patrick_hand": FONT_DIR / "Patrick Hand/PatrickHand-Regular.ttf",
    "bricolage": FONT_DIR / "Bricolage Grotesque/BricolageGrotesque-VariableFont_opsz,wdth,wght.ttf",
    "unbounded": FONT_DIR / "Unbounded/Unbounded-VariableFont_wght.ttf",
    "newsreader": FONT_DIR / "Newsreader/Newsreader-VariableFont_opsz,wght.ttf",
    "instrument_serif": FONT_DIR / "Instrument Serif/InstrumentSerif-Regular.ttf",
    "figtree": FONT_DIR / "Figtree/Figtree-VariableFont_wght.ttf",
}

# pair id -> roles. xb = weight >= 800 (headlines, chips, box labels), b = 700, sb = <= 600 (sub-labels, cover subline)
# each role = (face, weight). Static faces ignore the weight.
PAIRS = {
    "inter_tight_code": {"label": "Inter Tight ExtraBold + SemiBold / JetBrains Mono",
                         "xb": ("inter_tight", 800), "b": ("inter_tight", 700), "sb": ("inter_tight", 600),
                         "why": "compact, neutral dev-tool grotesk (IDE/docs look); same x-height feel as JetBrains Mono, "
                                "tight spacing keeps big code-trap headlines short"},
    "inter_code": {"label": "Inter ExtraBold + SemiBold / JetBrains Mono",
                   "xb": ("inter", 800), "b": ("inter", 700), "sb": ("inter", 600),
                   "why": "UI-standard sans, very legible at small label sizes next to code"},
    "space_grotesk_ai": {"label": "Space Grotesk Bold + SemiBold",
                         "xb": ("space_grotesk", 700), "b": ("space_grotesk", 700), "sb": ("space_grotesk", 600),
                         "why": "techy geometric grotesk, reads as 'AI / launch / future'"},
    "outfit_ai": {"label": "Outfit ExtraBold + SemiBold",
                  "xb": ("outfit", 800), "b": ("outfit", 700), "sb": ("outfit", 600),
                  "why": "clean geometric display, modern product-launch feel"},
    "archivo_battle": {"label": "Archivo Black/ExtraBold + SemiBold",
                       "xb": ("archivo", 900), "b": ("archivo", 800), "sb": ("archivo", 600),
                       "why": "heavy grotesk with punch for X vs Y / battle titles"},
    "poppins_battle": {"label": "Poppins Black + SemiBold",
                       "xb": ("poppins_900", 900), "b": ("poppins_800", 800), "sb": ("poppins_600", 600),
                       "why": "round, loud geometric black weight for versus/face-off"},
    "montserrat_backend": {"label": "Montserrat ExtraBold + SemiBold",
                           "xb": ("montserrat", 800), "b": ("montserrat", 700), "sb": ("montserrat", 600),
                           "why": "wide, sturdy geometric; calm 'system design / architecture' voice"},
    "poppins_backend": {"label": "Poppins ExtraBold + SemiBold",
                        "xb": ("poppins_800", 800), "b": ("poppins_700", 700), "sb": ("poppins_600", 600),
                        "why": "friendly geometric; good for backend stories and explainers"},
    "archivo_narrow_warning": {"label": "Archivo Narrow Bold + SemiBold",
                               "xb": ("archivo_narrow", 700), "b": ("archivo_narrow", 700), "sb": ("archivo_narrow", 600),
                               "why": "condensed, urgent signage feel for mistakes / warnings"},
}

# ---- v4 multi-format pairs (2026-09-29): each Reel FORMAT has its own typography language ----
PAIRS.update({
    "anton_meme": {"label": "Anton + Archivo Black / JetBrains Mono",
                   "xb": ("anton", 400), "b": ("archivo_black", 400), "sb": ("archivo", 700),
                   "why": "tall condensed poster type: 180 px words that still fit 2-3 per line (bold meme format)"},
    "archivo_black_meme": {"label": "Archivo Black + Archivo ExtraBold / JetBrains Mono",
                           "xb": ("archivo_black", 400), "b": ("archivo", 800), "sb": ("archivo", 700),
                           "why": "wide heavy grotesk, loud and friendly for meme punchlines"},
    "dela_meme": {"label": "Dela Gothic One + Archivo / JetBrains Mono",
                  "xb": ("dela", 400), "b": ("archivo", 800), "sb": ("archivo", 700),
                  "why": "chunky display face with character, great for giant numbers"},
    "bricolage_ide": {"label": "Bricolage Grotesque ExtraBold + SemiBold / JetBrains Mono",
                      "xb": ("bricolage", 800), "b": ("bricolage", 700), "sb": ("bricolage", 600),
                      "why": "modern dev-tool grotesk for IDE overlays; code stays JetBrains Mono"},
    "marker_board": {"label": "Permanent Marker + Kalam / JetBrains Mono",
                     "xb": ("permanent_marker", 400), "b": ("kalam_700", 700), "sb": ("kalam_400", 400),
                     "why": "real marker lettering + neat handwriting: whiteboard explainer"},
    "caveat_board": {"label": "Caveat Brush + Caveat Bold / JetBrains Mono",
                     "xb": ("caveat_brush", 400), "b": ("caveat", 700), "sb": ("patrick_hand", 400),
                     "why": "brush-pen handwriting, friendly sketch-note feel"},
    "unbounded_battle": {"label": "Unbounded Black + Bold",
                         "xb": ("unbounded", 900), "b": ("unbounded", 700), "sb": ("figtree", 700),
                         "why": "wide futuristic display for A/B face-offs and quiz buttons"},
    "newsreader_news": {"label": "Newsreader Bold (serif headline) + Inter",
                        "xb": ("newsreader", 700), "b": ("inter", 700), "sb": ("inter", 600),
                        "why": "editorial serif headline + UI sans meta: news / screenshot card"},
    "instrument_news": {"label": "Instrument Serif + Figtree",
                        "xb": ("instrument_serif", 400), "b": ("figtree", 800), "sb": ("figtree", 600),
                        "why": "elegant magazine serif for AI/tool announcements"},
})

# v4 (build_reel_v4.py): the FORMAT decides the pool; topic_type only breaks ties. Consecutive Reels still differ.
FORMAT_POOLS = {
    "meme": ["anton_meme", "archivo_black_meme", "dela_meme"],
    "ide": ["inter_code", "bricolage_ide", "inter_tight_code"],
    "whiteboard": ["marker_board", "caveat_board"],
    "versus": ["archivo_battle", "poppins_battle", "unbounded_battle"],
    "news": ["newsreader_news", "space_grotesk_ai", "instrument_news"],
}

TOPIC_POOLS = {
    "code": ["inter_tight_code", "inter_code"],                       # code / JS / interview trap / guess the output
    "ai_news": ["space_grotesk_ai", "outfit_ai"],                     # AI news, model launch
    "vs": ["archivo_battle", "poppins_battle"],                       # X vs Y, battles, comparisons
    "backend": ["montserrat_backend", "poppins_backend"],             # backend / system design story
    "mistakes": ["archivo_narrow_warning", "archivo_battle"],         # mistakes, warnings, anti-patterns
    "general": list(PAIRS),
}
ALIASES = {"js": "code", "interview": "code", "trap": "code", "coding": "code", "ai": "ai_news", "launch": "ai_news",
           "news": "ai_news", "battle": "vs", "versus": "vs", "comparison": "vs", "system": "backend",
           "system_design": "backend", "warning": "mistakes", "mistake": "mistakes", "antipattern": "mistakes"}


def _history() -> dict:
    try:
        return json.loads(HISTORY.read_text())
    except Exception:
        return {"recent": [], "last": None}


def get_pair(pair_id: str) -> dict:
    p = dict(PAIRS[pair_id])
    p["id"] = pair_id
    return p


def pick_font_pair(topic_type: str = "general", theme: Optional[dict] = None, prefer: Optional[str] = None,
                   commit: bool = True, format_id: Optional[str] = None) -> dict:
    """Topic-matched pair that differs from the previous Reel's pair (least recently used wins; pool order breaks ties;
    `theme` rotates the tie-break so the same topic on different palettes doesn't always start with the same pair)."""
    tt = ALIASES.get((topic_type or "general").lower(), (topic_type or "general").lower())
    pool = list(TOPIC_POOLS.get(tt, TOPIC_POOLS["general"]))
    if format_id and format_id in FORMAT_POOLS:        # v4: format-matched pool, topic-matched pairs first
        fp = FORMAT_POOLS[format_id]
        pool = [p for p in fp if p in pool] + [p for p in fp if p not in pool]
    h = _history()
    last, recent = h.get("last"), h.get("recent", [])
    if prefer and prefer in PAIRS and prefer != last:
        choice = prefer
    else:
        cands = [p for p in pool if p != last] or [p for p in TOPIC_POOLS["general"] if p != last]
        if format_id and format_id in FORMAT_POOLS:
            cands = [p for p in pool if p != last] or pool
        if theme and len(cands) > 1:
            k = sum(map(ord, theme.get("id", ""))) % len(cands)
            cands = cands[k:] + cands[:k]
        # least recently used first (never used = oldest)
        def age(p):
            return -1 if p not in recent else len(recent) - 1 - recent[::-1].index(p)
        choice = min(cands, key=lambda p: (age(p), cands.index(p)))
    if commit:
        recent = (recent + [choice])[-12:]
        HISTORY.write_text(json.dumps({"recent": recent, "last": choice}, indent=2) + "\n")
    pair = get_pair(choice)
    pair["topic_type"] = tt
    return pair


_CACHE: dict = {}


def _set_axes(f: ImageFont.FreeTypeFont, weight: int, size: int):
    try:
        axes = f.get_variation_axes()
    except Exception:
        return  # static font
    vals = []
    for a in axes:
        name = a["name"].decode() if isinstance(a["name"], bytes) else str(a["name"])
        lo, hi = a["minimum"], a["maximum"]
        if name.lower().startswith("weight"):
            v = weight
        elif name.lower().startswith("width"):
            v = 100
        elif "optical" in name.lower():
            v = size
        else:
            v = a["default"]
        vals.append(max(lo, min(hi, v)))
    f.set_variation_by_axes(vals)


def load_font(pair: dict, size: int, weight: int = 800) -> ImageFont.FreeTypeFont:
    role = "xb" if weight >= 800 else ("b" if weight >= 700 else "sb")
    face, w = pair[role]
    key = (face, w, size)
    if key not in _CACHE:
        f = ImageFont.truetype(str(FACES[face]), size=size)
        _set_axes(f, w, size)
        _CACHE[key] = f
    return _CACHE[key]


def load_mono(size: int, weight: int = 700) -> ImageFont.FreeTypeFont:
    key = ("mono", weight, size)
    if key not in _CACHE:
        f = ImageFont.truetype(MONO, size=size)
        _set_axes(f, weight, size)
        _CACHE[key] = f
    return _CACHE[key]


def verify_all() -> list:
    """Load every face at every role weight; returns problems (missing file / axis not applied)."""
    probs = []
    for pid, p in PAIRS.items():
        for role in ("xb", "b", "sb"):
            face, w = p[role]
            if not Path(FACES[face]).exists():
                probs.append(f"{pid}.{role}: missing {FACES[face]}")
                continue
            f = load_font(p, 40, {"xb": 800, "b": 700, "sb": 600}[role])
            try:
                f.get_variation_axes()
            except Exception:
                continue  # static file: weight is in the file
            d = ImageFont.truetype(str(FACES[face]), size=40)   # file default instance
            wax = [a for a in d.get_variation_axes() if str(a["name"]).lower().find("weight") >= 0]
            if wax and w != wax[0]["default"]:
                ink = lambda ff: sum(ff.getmask("HAMBURGEFONTS"))   # stroke weight = ink amount
                if abs(ink(d) - ink(f)) < 0.02 * ink(d):
                    probs.append(f"{pid}.{role}: weight axis {w} had no effect")
    return probs


if __name__ == "__main__":
    print("problems:", verify_all() or "none")
    for pid, p in PAIRS.items():
        print(f"{pid:24s} {p['label']}")
