from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from engine.style_block import style_for_prompt

ROOT = Path(__file__).resolve().parents[1]


def _load_yaml(name: str) -> dict[str, Any]:
    with open(ROOT / "config" / name, encoding="utf-8") as f:
        return yaml.safe_load(f)


def detect_genre(topic: str, forced: str | None = None) -> str:
    genres = _load_yaml("genres.yaml")
    if forced and forced in genres["genres"]:
        return forced
    t = topic.lower()
    for key, genre in genres.get("keyword_map", {}).items():
        if key in t:
            return genre
    return "what_if"


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return (s[:48] or "story") + "-" + datetime.now(timezone.utc).strftime("%m%d%H%M")


def build_cast(topic: str, genre: str) -> list[dict[str, Any]]:
    """Topic-colored but structurally stable 6-slot cast."""
    # Hair/clothes rotate by simple hash so topics feel different.
    palettes = [
        ("navy", "coral-red coat", "mint shorts"),
        ("orange", "yellow hoodie", "olive pants"),
        ("black-bob", "purple jacket", "grey skirt"),
        ("bald", "blue shirt", "dark jeans"),
        ("silver", "charcoal coat", "black boots-look feet"),
        ("pink", "teal sweater", "cream shorts"),
    ]
    roles = [
        ("narrator", "Narrator (VO only — may appear as offscreen)"),
        ("hero", "Protagonist"),
        ("ally", "Ally"),
        ("rival", "Rival"),
        ("elder", "Authority"),
        ("wildcard", "Wildcard"),
    ]
    h = abs(hash(topic + genre))
    cast = []
    for i, (slot, role) in enumerate(roles):
        hair, top, bottom = palettes[(h + i) % len(palettes)]
        if slot == "narrator":
            cast.append(
                {
                    "slot": slot,
                    "name": "Narrator",
                    "role": role,
                    "on_screen": False,
                    "design": "voice only",
                }
            )
            continue
        cast.append(
            {
                "slot": slot,
                "name": f"Char{i}",
                "role": role,
                "on_screen": True,
                "design": (
                    f"flat white circular face, thick dark outline, flat black oval eyes, "
                    f"solid {hair} hair silhouette, {top}, {bottom}, "
                    f"narrow torso, extremely thin black stick limbs"
                ),
            }
        )
    # Prefer readable given names; only keep long topic words as optional flavor
    defaults = ["Milo", "Rae", "Knox", "Vera", "Otto", "Pix", "Jules", "Ned"]
    words = [w.title() for w in re.findall(r"[A-Za-z]{4,}", topic)]
    name_pool = []
    for w in words:
        if w.lower() not in {"what", "that", "with", "from", "this", "your", "their", "opens", "stolen"}:
            name_pool.append(w)
    name_pool = (name_pool + defaults)[:8]
    ni = 0
    for c in cast:
        if c["slot"] == "narrator":
            continue
        c["name"] = name_pool[ni % len(name_pool)]
        ni += 1
    return cast


def build_story(topic: str, genre: str, duration_s: int) -> dict[str, Any]:
    g = _load_yaml("genres.yaml")["genres"][genre]
    clips = duration_s // 10
    title = f"What If {topic.strip().rstrip('?')}?" if "what if" not in topic.lower() else topic.strip()
    if not title.endswith("?"):
        title = title.rstrip(".") + "?"
    rule = (
        f"In this story, the topic '{topic}' becomes a single visual RULE: "
        f"one clear cause creates readable physical consequences that escalate each clip."
    )
    return {
        "title": title,
        "topic": topic,
        "genre": genre,
        "mood": g["mood"],
        "palette_hint": g["palette_hint"],
        "arc": g["arc"],
        "duration_seconds": duration_s,
        "clip_count": clips,
        "aspect_ratio": "9:16",
        "rule": rule,
        "summary": (
            f"A {genre.replace('_', ' ')} short about '{topic}'. "
            f"Flat 2D characters act inside a stylized 3D world that matches the topic. "
            f"The rule escalates across {clips} ten-second clips toward a visual payoff."
        ),
        "setting_seed": (
            f"Design a stylized 3D location that fits '{topic}' and mood ({g['mood']}). "
            f"Palette hint: {g['palette_hint']}. Avoid defaulting every story to the same room."
        ),
    }


def build_scenes(story: dict[str, Any], cast: list[dict[str, Any]]) -> list[dict[str, Any]]:
    clips = story["clip_count"]
    arc = story["arc"]
    onscreen = [c for c in cast if c.get("on_screen")]
    scenes = []
    for i in range(clips):
        beat = arc[i % len(arc)]
        who = onscreen[: min(3, len(onscreen))]
        if i >= 2:
            who = onscreen[: min(4, len(onscreen))]
        t0 = i * 10
        scenes.append(
            {
                "clip_index": i + 1,
                "timeline": f"{t0:02d}:00–{t0+10:02d}:00",
                "beat": beat,
                "visible_cast": [c["name"] for c in who],
                "goal": f"Advance the '{story['topic']}' rule via beat '{beat}' with readable physical action.",
            }
        )
    return scenes


def build_clip_prompts(story: dict[str, Any], cast: list[dict[str, Any]], scenes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    style = style_for_prompt()
    cast_block = "\n".join(
        f"- {c['name']} ({c['slot']}): {c['design']}" for c in cast if c.get("on_screen")
    )
    prompts = []
    for sc in scenes:
        n = sc["clip_index"]
        total = story["clip_count"]
        continuity = ""
        if n > 1:
            continuity = (
                "Use the attached final-frame screenshot from the previous clip as the starting image. "
                "Match its composition and continue the existing action before making the next cut.\n\n"
                "CONTINUITY: Preserve clothes, hair, props, lighting direction, and environmental changes. "
                "Do not restore destroyed or removed elements unless the plot restores them.\n\n"
            )
        body = f"""{continuity}Create a 10-second vertical {story['aspect_ratio']} animated story clip.
Clip {n} of {total}. Timeline outside prompt: {sc['timeline']}. Local timing inside: 0–10 seconds.

{style}

TOPIC / GENRE: {story['topic']} / {story['genre']}
STORY RULE: {story['rule']}
SETTING: {story['setting_seed']}
BEAT: {sc['beat']} — {sc['goal']}

CONSISTENT CAST (flat 2D only):
{cast_block}
Visible in this clip: {', '.join(sc['visible_cast'])}

0–3 SECONDS — OPEN:
Establish or continue. Medium or medium-wide. Clear action for beat '{sc['beat']}'. Gentle camera move.

3–6 SECONDS — DEVELOP:
Cut or push. Escalate the rule with a readable physical change. Strong expressions. No on-screen text.

6–8.5 SECONDS — TURN:
Reaction or reveal tied to '{story['topic']}'. Keep limbs and prop contact clear.

8.5–10 SECONDS — HOLD:
End on a readable composition for ~0.5s (no dissolve, flash, or motion blur). Full bodies preferred.

FINAL FRAME:
Describe exact positions of each visible character, key prop states, and environment — this becomes Clip {n+1}'s start if not final.

Silent picture. No dialogue text, lip-sync requirement, captions, logos, or watermarks.
"""
        prompts.append({"clip_index": n, "timeline": sc["timeline"], "prompt": body.strip()})
    return prompts


def build_dialogue(story: dict[str, Any], cast: list[dict[str, Any]], scenes: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Per-clip VO lines for narrator + characters (mixed in post)."""
    lines = []
    for sc in scenes:
        idx = sc["clip_index"]
        lines.append(
            {
                "clip_index": idx,
                "timeline": sc["timeline"],
                "cues": [
                    {
                        "slot": "narrator",
                        "speaker": "Narrator",
                        "text": (
                            f"Clip {idx}: Around '{story['topic']}', the beat is {sc['beat']}. "
                            f"Something strange becomes impossible to ignore."
                        ),
                        "start_s": 0.3,
                    },
                    {
                        "slot": "hero",
                        "speaker": next(c["name"] for c in cast if c["slot"] == "hero"),
                        "text": "Wait… did you see that?",
                        "start_s": 3.2,
                    },
                    {
                        "slot": "rival",
                        "speaker": next(c["name"] for c in cast if c["slot"] == "rival"),
                        "text": "It's nothing. Keep moving.",
                        "start_s": 5.5,
                    },
                    {
                        "slot": "ally",
                        "speaker": next(c["name"] for c in cast if c["slot"] == "ally"),
                        "text": "No — look again.",
                        "start_s": 7.2,
                    },
                ],
            }
        )
        # Lighten later clips with wildcard / elder
        if idx % 2 == 0:
            lines[-1]["cues"].append(
                {
                    "slot": "wildcard",
                    "speaker": next(c["name"] for c in cast if c["slot"] == "wildcard"),
                    "text": "This is only the beginning.",
                    "start_s": 8.4,
                }
            )
        if idx == story["clip_count"]:
            lines[-1]["cues"].append(
                {
                    "slot": "elder",
                    "speaker": next(c["name"] for c in cast if c["slot"] == "elder"),
                    "text": "Now you understand the rule.",
                    "start_s": 8.8,
                }
            )
    return lines


def create_project(
    topic: str,
    duration_s: int = 30,
    genre: str | None = None,
    projects_dir: Path | None = None,
) -> Path:
    if duration_s % 10 != 0 or duration_s < 30 or duration_s > 600:
        raise ValueError("duration_s must be 30–600 and divisible by 10")
    genre_id = detect_genre(topic, genre)
    story = build_story(topic, genre_id, duration_s)
    cast = build_cast(topic, genre_id)
    scenes = build_scenes(story, cast)
    prompts = build_clip_prompts(story, cast, scenes)
    dialogue = build_dialogue(story, cast, scenes)
    voices = _load_yaml("voices.yaml")

    projects_dir = projects_dir or (ROOT / "projects")
    pid = slugify(topic)
    root = projects_dir / pid
    for sub in ("artifacts", "assets/video", "assets/audio", "assets/frames", "assets/characters", "renders"):
        (root / sub).mkdir(parents=True, exist_ok=True)

    package = {
        "project_id": pid,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "channel_reference": "https://www.youtube.com/@RicksClips3000",
        "visual_method": "flat_2d_characters_on_stylized_3d_backgrounds",
        "story": story,
        "cast": cast,
        "scenes": scenes,
        "clip_prompts": prompts,
        "dialogue": dialogue,
        "voices": voices,
    }
    (root / "artifacts" / "package.json").write_text(json.dumps(package, indent=2), encoding="utf-8")
    (root / "artifacts" / "BRIEF.md").write_text(
        f"# {story['title']}\n\n"
        f"**Topic:** {topic}\n**Genre:** {genre_id}\n**Duration:** {duration_s}s "
        f"({story['clip_count']}×10s) · {story['aspect_ratio']}\n\n"
        f"{story['summary']}\n\n**Rule:** {story['rule']}\n\n"
        f"Channel reference: https://www.youtube.com/@RicksClips3000\n",
        encoding="utf-8",
    )
    # Copy prompts as separate files for easy paste into generators
    for p in prompts:
        (root / "artifacts" / f"CLIP_{p['clip_index']:02d}_PROMPT.txt").write_text(p["prompt"], encoding="utf-8")

    # Dialogue script for humans
    script_lines = [f"# Dialogue — {story['title']}", ""]
    for block in dialogue:
        script_lines.append(f"## Clip {block['clip_index']} ({block['timeline']})")
        for cue in block["cues"]:
            script_lines.append(f"- [{cue['start_s']}s] {cue['speaker']} ({cue['slot']}): {cue['text']}")
        script_lines.append("")
    (root / "artifacts" / "DIALOGUE.md").write_text("\n".join(script_lines), encoding="utf-8")

    return root
