"""SUPERSEDED 2026-10-06 (user 11:27 PKT): every Reel now uses one of 3 STYLES (whiteboard / quiz / robot) with the
Kokoro af_heart voice (speed 0.82) - see pipeline/STYLES.md and calendar-v2-progress.json style_rotation. build_reel_v4
--style ... bypasses this module; it is only used by legacy (non --style) v4 builds.

v4 rotation (user rule 2026-09-29, updated 2026-10-02): format, music bed, SFX set and cover style must EACH differ
from the previous Reel. VOICE IS FIXED (en-US-AndrewNeural for every Reel), never rotated. Enforced here and asserted again by build_reel_v4 before rendering.

History sources (newest wins):
  1. /workspace/instagram/v4-rotation.json   (written by every committed v4 build)
  2. rotation-log.md lines with `format=... voice=... music=... cover=...` (v4 build/publish log lines)
  3. legacy fallback: every Reel before 2026-09-29 21:30 was build_reel_v2 = v2_dark_card / AndrewNeural /
     bcm_upbeat_loop_112bpm / classic SFX / v2_centered_card cover.
"""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path
from typing import Optional

ROOT = Path("/workspace/youtube/bytecodemedia_yt/shorts_queue/29-reel-js-loose-vs-strict-equality/rebuild/state")
HISTORY = ROOT / "v4-rotation.json"
ROTATION_LOG = ROOT / "rotation-log.md"

# edge-tts voices verified with `edge-tts --list-voices` on 2026-09-29. rate = slightly faster, energetic delivery.
VOICES = {
    "en-US-AndrewNeural": "+6%",
    "en-US-BrianNeural": "+8%",
    "en-US-ChristopherNeural": "+6%",
    "en-GB-RyanNeural": "+7%",
    "en-US-AvaNeural": "+8%",
    "en-US-EmmaNeural": "+8%",
    "en-US-GuyNeural": "+6%",
}
MUSIC_BEDS = ["lofi_chill_86bpm", "electro_drive_124bpm", "marimba_bounce_100bpm", "synth_pulse_118bpm",
              "quiz_pizzicato_96bpm", "bcm_upbeat_loop_112bpm"]
SFX_SETS = ["punchy", "digital", "paper", "gameshow", "classic"]

LEGACY = {"format": "v2_dark_card", "voice": "en-US-AndrewNeural", "music": "bcm_upbeat_loop_112bpm",
          "sfx_set": "classic", "cover_style": "v2_centered_card", "font_pair": None, "source": "legacy v2"}
# 2026-10-02 user rule: ONE fixed voice for ALL Reels (rotating voices feels AI-generated). Voice is NOT rotated.
FIXED_VOICE = "en-US-AndrewNeural"   # LEGACY ONLY - superseded 2026-10-06 by Kokoro af_heart (style mode)
KEYS = ("format", "music", "sfx_set", "cover_style")   # voice deliberately excluded: voice is FIXED, never rotate


def _load() -> dict:
    try:
        return json.loads(HISTORY.read_text())
    except Exception:
        return {"entries": []}


def _log_entries() -> list:
    """v4 lines in rotation-log.md: `... format=meme voice=en-US-BrianNeural music=... sfx=... cover=meme_yellow ...`"""
    out = []
    try:
        txt = ROTATION_LOG.read_text()
    except Exception:
        return out
    for i, line in enumerate(txt.splitlines()):
        m = re.search(r"format=([\w-]+)", line)
        if not m or "v2_dark_card" in line and "voice=" not in line:
            continue
        e = {"format": m.group(1), "source": f"rotation-log.md:{i + 1}", "order": i}
        fm = re.search(r"`(reels/[^`]+)`", line)
        if fm:
            e["folder"] = fm.group(1)
        for k, key in (("voice", "voice"), ("music", "music"), ("sfx", "sfx_set"), ("cover", "cover_style"),
                       ("font", "font_pair")):
            mm = re.search(rf"\b{k}=([\w.+%-]+)", line)
            if mm:
                e[key] = mm.group(1)
        out.append(e)
    return out


def history(exclude_folder: Optional[str] = None) -> list:
    """All known v4 picks, oldest first. v4-rotation.json is authoritative; rotation-log.md lines for folders that
    are missing from the json (e.g. logged by hand) are treated as older entries. exclude_folder = the Reel being
    (re)built, so a rebuild is never compared with itself."""
    ents = list(_load().get("entries", []))
    known = {e.get("folder") for e in ents}
    seen, log_only = set(), []
    for e in _log_entries():
        f = e.get("folder") or e["source"]
        if f in known or f in seen:
            continue
        seen.add(f)
        log_only.append(e)
    allents = log_only + ents
    return [e for e in allents if not exclude_folder or e.get("folder") != exclude_folder]


def previous(exclude_folder: Optional[str] = None) -> dict:
    h = history(exclude_folder)
    return dict(LEGACY, **h[-1]) if h else dict(LEGACY)


def _lru(cands: list, key: str, h: list):
    used = [e.get(key) for e in h]

    def age(c):
        return -1 if c not in used else len(used) - 1 - used[::-1].index(c)
    return min(cands, key=lambda c: (age(c), cands.index(c)))


def pick(formats: dict, topic_type: str = "general", prefer_format: Optional[str] = None,
         allowed_formats: Optional[list] = None, prefer_voice: Optional[str] = None,
         prefer_music: Optional[str] = None, exclude_folder: Optional[str] = None,
         ignore_history: bool = False) -> dict:
    """Choose format/voice/music/sfx/cover that ALL differ from the previous Reel. `formats` = registry id -> class."""
    h = [] if ignore_history else history(exclude_folder)
    prev = dict(LEGACY) if ignore_history else previous(exclude_folder)   # ignore_history: --sample demos only
    pool = [f for f in (allowed_formats or list(formats)) if f in formats]
    fits = [f for f in pool if topic_type in formats[f].fits or "any" in formats[f].fits]
    cands = [f for f in (fits or pool) if f != prev["format"]] or [f for f in formats if f != prev["format"]]
    fmt = prefer_format if (prefer_format in formats and prefer_format != prev["format"]) else _lru(cands, "format", h)
    F = formats[fmt]
    voice = FIXED_VOICE                       # never rotate (prefer_voice ignored)
    beds = [m for m in F.beds if m != prev["music"]] or [m for m in MUSIC_BEDS if m != prev["music"]]
    music = prefer_music if (prefer_music in MUSIC_BEDS and prefer_music != prev["music"]) else _lru(beds, "music", h)
    sets = [s for s in F.sfx_sets if s != prev["sfx_set"]] or [s for s in SFX_SETS if s != prev["sfx_set"]]
    sfx = _lru(sets, "sfx_set", h)
    covers = [f"{fmt}_{v}" for v in F.cover_variants]
    covers = [c for c in covers if c != prev["cover_style"]] or covers
    cover = _lru(covers, "cover_style", h)
    choice = {"format": fmt, "voice": voice, "rate": VOICES[voice], "music": music, "sfx_set": sfx,
              "cover_style": cover, "variant": cover.split("_", 1)[1] if "_" in cover else "a"}
    enforce(prev, choice)
    return choice


def enforce(prev: dict, choice: dict):
    same = [k for k in KEYS if prev.get(k) and choice.get(k) == prev.get(k)]
    if same:
        raise SystemExit(f"ROTATION FAIL: {same} same as the previous Reel ({prev.get('source', prev.get('folder'))}): "
                         + ", ".join(f"{k}={choice[k]}" for k in same)
                         + "  — NEVER reuse the same format, music, SFX set or cover style back to back (voice is fixed).")


def commit(choice: dict, folder: str, font_pair: str, title: str):
    """Record a real build: v4-rotation.json + one line in rotation-log.md (the routine adds the publish line)."""
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    d = _load()
    ents = [e for e in d.get("entries", []) if e.get("folder") != folder]
    ents.append({"folder": folder, "title": title, "built_at_pkt": now, "font_pair": font_pair,
                 **{k: choice[k] for k in ("format", "voice", "rate", "music", "sfx_set", "cover_style")}})
    d["entries"] = ents[-60:]
    HISTORY.write_text(json.dumps(d, indent=1) + "\n")
    line = (f"- v4 build {now} PKT `{folder}` ({title}): format={choice['format']} voice={choice['voice']} "
            f"music={choice['music']} sfx={choice['sfx_set']} cover={choice['cover_style']} font={font_pair}\n")
    txt = ROTATION_LOG.read_text() if ROTATION_LOG.exists() else ""
    if f"`{folder}`" not in txt or line not in txt:
        with ROTATION_LOG.open("a") as f:
            f.write(("\n" if txt and not txt.endswith("\n") else "") + line)
