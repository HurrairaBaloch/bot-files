#!/usr/bin/env python3
"""Synthesize narrator + character dialogue with distinct Edge-TTS voices."""

from __future__ import annotations

import argparse
import asyncio
import json
import subprocess
from pathlib import Path

import edge_tts
import yaml


def find_ffmpeg() -> str:
    from shutil import which

    w = which("ffmpeg")
    if w:
        return w
    raise SystemExit("ffmpeg not found on PATH")


async def _say(text: str, voice: str, out: Path, rate: str, volume: str) -> None:
    last_err: Exception | None = None
    for attempt in range(3):
        try:
            if out.exists():
                out.unlink()
            communicate = edge_tts.Communicate(text, voice, rate=rate, volume=volume)
            await communicate.save(str(out))
            if out.stat().st_size > 0:
                return
            last_err = RuntimeError(f"empty audio for voice={voice}")
        except Exception as exc:  # noqa: BLE001
            last_err = exc
            await asyncio.sleep(1.2 * (attempt + 1))
    raise RuntimeError(f"TTS failed for {voice}: {last_err}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True, type=Path)
    args = ap.parse_args()
    root: Path = args.project
    pkg = json.loads((root / "artifacts" / "package.json").read_text(encoding="utf-8"))
    voices = pkg["voices"]
    slots = voices["slots"]
    rate = voices.get("rate", "+0%")
    volume = voices.get("volume", "+0%")

    audio_dir = root / "assets" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    ff = find_ffmpeg()

    async def run_all() -> None:
        # Sequential to avoid Edge-TTS rate limits
        for block in pkg["dialogue"]:
            clip_i = block["clip_index"]
            for j, cue in enumerate(block["cues"]):
                slot = cue["slot"]
                voice = slots[slot]["short_name"]
                out = audio_dir / f"clip{clip_i:02d}_{j:02d}_{slot}.mp3"
                await _say(cue["text"], voice, out, rate, volume)
                cue["file"] = str(out.relative_to(root))
                await asyncio.sleep(0.35)

    asyncio.run(run_all())

    # Per-clip mixed dialogue bed (timed with adelay)
    for block in pkg["dialogue"]:
        clip_i = block["clip_index"]
        inputs = []
        filters = []
        for j, cue in enumerate(block["cues"]):
            path = root / cue["file"]
            inputs.extend(["-i", str(path)])
            delay_ms = int(float(cue["start_s"]) * 1000)
            filters.append(f"[{j}:a]adelay={delay_ms}|{delay_ms},volume=1.0[a{j}]")
        mix_in = "".join(f"[a{j}]" for j in range(len(block["cues"])))
        filt = ";".join(filters) + f";{mix_in}amix=inputs={len(block['cues'])}:dropout_transition=0:normalize=0[aout]"
        out_clip = audio_dir / f"clip{clip_i:02d}_mix.wav"
        cmd = [ff, "-y", *inputs, "-filter_complex", filt, "-map", "[aout]", str(out_clip)]
        subprocess.run(cmd, check=True)
        block["mix_file"] = str(out_clip.relative_to(root))

    (root / "artifacts" / "package.json").write_text(json.dumps(pkg, indent=2), encoding="utf-8")
    print("Voices rendered into", audio_dir)


if __name__ == "__main__":
    main()
