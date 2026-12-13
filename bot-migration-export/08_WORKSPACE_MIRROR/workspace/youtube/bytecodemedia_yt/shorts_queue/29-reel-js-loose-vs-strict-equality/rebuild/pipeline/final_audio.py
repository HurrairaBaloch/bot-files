"""Final loudness pass (Creative Director fix 2026-10-16): every finished reel.mp4 -> -14 LUFS integrated, TP <= -1 dBTP.
Two-pass ffmpeg loudnorm on the muxed file, video stream copied untouched. Usage: final_loudnorm(Path('out/reel.mp4'))."""
import json, re, subprocess, shutil, sys
from pathlib import Path

TARGET_I, TARGET_TP, TARGET_LRA = -14.0, -1.5, 11.0   # TP -1.5 leaves margin so AAC re-encode stays <= -1.0


def _measure(path, extra=""):
    af = f"{extra}loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True)
    return json.loads(re.findall(r"\{[^{}]*\}", r.stderr)[-1])


def measure(path):
    m = _measure(path)
    return {"I": float(m["input_i"]), "TP": float(m["input_tp"]), "LRA": float(m["input_lra"])}


def final_loudnorm(mp4: Path) -> dict:
    mp4 = Path(mp4)
    first = None
    for attempt, linear in enumerate(("true", "false", "false")):
        rep = _pass(mp4, linear)
        first = first or rep
        if rep["ok"]:
            break
    rep.update(before_I=first["before_I"], before_TP=first["before_TP"], passes=attempt + 1)
    print("FINAL LOUDNORM:", rep, flush=True)
    return rep


def _pass(mp4: Path, linear: str) -> dict:
    tmp = mp4.with_suffix(".ln.mp4")
    st = _measure(mp4)
    af = (f"loudnorm=I={TARGET_I}:TP={TARGET_TP}:LRA={TARGET_LRA}:measured_I={st['input_i']}:measured_TP={st['input_tp']}:"
          f"measured_LRA={st['input_lra']}:measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear={linear}")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp4), "-map", "0", "-c:v", "copy", "-af", af,
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(tmp)], check=True)
    after = measure(tmp)
    ok = abs(after["I"] - TARGET_I) <= 1.0 and after["TP"] <= -1.0
    shutil.move(tmp, mp4)
    rep = {"before_I": float(st["input_i"]), "before_TP": float(st["input_tp"]), **{f"after_{k}": v for k, v in after.items()},
           "target_I": TARGET_I, "max_TP": -1.0, "ok": ok}
    return rep


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(p, measure(p))
