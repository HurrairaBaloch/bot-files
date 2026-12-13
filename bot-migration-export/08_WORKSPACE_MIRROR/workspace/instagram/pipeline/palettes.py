#!/usr/bin/env python3
"""Per-Reel visual themes. Never reuse the same BG for consecutive posts.

User rule (2026-09-23): stop posting every Reel/thumbnail on the same navy/blue.
Each Reel MUST pick a different background + accent so the feed looks dynamic.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

HISTORY = Path("/workspace/instagram/palette-history.json")
MAX_HISTORY = 8

THEMES: dict[str, dict[str, Any]] = {
    "midnight_cyan": {
        "label": "Midnight + cyan",
        "bg": (0x0B, 0x12, 0x20),
        "card": (0x0E, 0x16, 0x26),
        "accent": (0x22, 0xD3, 0xEE),
        "accent_hex": "22D3EE",
        "muted": (140, 160, 180),
        "family": "blue",
    },
    "charcoal_violet": {
        "label": "Charcoal + violet",
        "bg": (0x12, 0x10, 0x1A),
        "card": (0x1A, 0x16, 0x28),
        "accent": (0xA7, 0x8B, 0xFA),
        "accent_hex": "A78BFA",
        "muted": (160, 150, 180),
        "family": "purple",
    },
    "ink_emerald": {
        "label": "Ink + emerald",
        "bg": (0x0A, 0x14, 0x10),
        "card": (0x10, 0x1E, 0x18),
        "accent": (0x34, 0xD3, 0x99),
        "accent_hex": "34D399",
        "muted": (140, 170, 155),
        "family": "green",
    },
    "slate_amber": {
        "label": "Slate + amber",
        "bg": (0x14, 0x11, 0x0C),
        "card": (0x1E, 0x18, 0x10),
        "accent": (0xFB, 0xBF, 0x24),
        "accent_hex": "FBBF24",
        "muted": (180, 160, 120),
        "family": "warm",
    },
    "deep_rose": {
        "label": "Deep rose + pink",
        "bg": (0x16, 0x0B, 0x12),
        "card": (0x22, 0x12, 0x1C),
        "accent": (0xF4, 0x72, 0xB6),
        "accent_hex": "F472B6",
        "muted": (180, 140, 160),
        "family": "pink",
    },
    "graphite_orange": {
        "label": "Graphite + orange",
        "bg": (0x12, 0x12, 0x12),
        "card": (0x1C, 0x1C, 0x1C),
        "accent": (0xFB, 0x92, 0x3C),
        "accent_hex": "FB923C",
        "muted": (170, 150, 130),
        "family": "warm",
    },
    "forest_mint": {
        "label": "Forest + mint",
        "bg": (0x0C, 0x15, 0x12),
        "card": (0x12, 0x20, 0x1A),
        "accent": (0x2D, 0xD4, 0xBF),
        "accent_hex": "2DD4BF",
        "muted": (130, 170, 160),
        "family": "teal",
    },
    "plum_lilac": {
        "label": "Plum + lilac",
        "bg": (0x14, 0x0F, 0x1A),
        "card": (0x1E, 0x16, 0x28),
        "accent": (0xC4, 0xB5, 0xFD),
        "accent_hex": "C4B5FD",
        "muted": (170, 160, 190),
        "family": "purple",
    },
    "wine_coral": {
        "label": "Wine + coral",
        "bg": (0x1A, 0x0E, 0x10),
        "card": (0x26, 0x14, 0x18),
        "accent": (0xFB, 0x71, 0x85),
        "accent_hex": "FB7185",
        "muted": (180, 140, 145),
        "family": "warm",
    },
    "obsidian_lime": {
        "label": "Obsidian + lime",
        "bg": (0x0E, 0x12, 0x0A),
        "card": (0x16, 0x1C, 0x10),
        "accent": (0xA3, 0xE6, 0x35),
        "accent_hex": "A3E635",
        "muted": (150, 170, 130),
        "family": "green",
    },
}

# Prefer non-blue after the long navy streak; midnight_cyan last
PREFERRED_AFTER_NAVY = [
    "charcoal_violet",
    "ink_emerald",
    "slate_amber",
    "graphite_orange",
    "deep_rose",
    "forest_mint",
    "wine_coral",
    "plum_lilac",
    "obsidian_lime",
    "midnight_cyan",
]


def _load_history() -> list[str]:
    if not HISTORY.exists():
        return []
    try:
        data = json.loads(HISTORY.read_text())
        return list(data.get("recent", []))
    except Exception:
        return []


def _save_history(recent: list[str], last: str) -> None:
    # keep any extra keys (e.g. by_platform log written by the prebuild) instead of dropping them
    try:
        data = json.loads(HISTORY.read_text()) if HISTORY.exists() else {}
        if not isinstance(data, dict):
            data = {}
    except Exception:
        data = {}
    data["recent"] = recent[-MAX_HISTORY:]
    data["last"] = last
    HISTORY.write_text(json.dumps(data, indent=2) + "\n")


def get_theme(theme_id: str) -> dict[str, Any]:
    if theme_id not in THEMES:
        raise KeyError(f"Unknown theme {theme_id!r}. Choose from: {list(THEMES)}")
    t = dict(THEMES[theme_id])
    t["id"] = theme_id
    return t


def pick_next_theme(prefer: str | None = None, commit: bool = True) -> dict[str, Any]:
    """Pick a theme different from the last MAX_HISTORY posts."""
    recent = _load_history()
    recent_set = set(recent)
    recent_families = {THEMES[t]["family"] for t in recent[-3:] if t in THEMES}

    candidates: list[str] = []
    if prefer and prefer in THEMES and prefer not in recent_set:
        candidates.append(prefer)

    for tid in PREFERRED_AFTER_NAVY:
        if tid in recent_set:
            continue
        fam = THEMES[tid]["family"]
        if fam in recent_families and len([c for c in candidates if THEMES.get(c, {}).get("family") != fam]) == 0:
            # skip same family early unless we have nothing else
            if tid != "midnight_cyan":
                continue
        candidates.append(tid)

    if not candidates:
        hard_block = set(recent[-2:])
        candidates = [t for t in PREFERRED_AFTER_NAVY if t not in hard_block] or list(THEMES)

    # Prefer first non-blue still available
    chosen = candidates[0]
    for tid in candidates:
        if THEMES[tid]["family"] != "blue":
            chosen = tid
            break

    theme = get_theme(chosen)
    if commit:
        recent.append(chosen)
        _save_history(recent, chosen)
    return theme


def theme_constants(theme: dict[str, Any]) -> dict[str, Any]:
    muted = tuple(theme["muted"])
    return {
        "THEME_ID": theme["id"],
        "BG": tuple(theme["bg"]),
        "CARD": tuple(theme["card"]),
        "ACCENT": tuple(theme["accent"]),
        "ACCENT_HEX": theme["accent_hex"],
        "MUTED": muted,
        "WHITE": (245, 248, 255),
        "DIM": tuple(max(40, c - 40) for c in muted),
    }
