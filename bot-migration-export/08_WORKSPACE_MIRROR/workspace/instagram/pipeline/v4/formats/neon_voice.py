"""Run with /workspace/ai_venvs/kokoro/bin/python: synth af_heart per scene + whisper align."""
import sys, glob; sys.path.extend(glob.glob("/workspace/ai_venvs/kokoro/lib/*/site-packages"))
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "v5"))
import audio as A
SPEED = float(sys.argv[3])
A.SPEED = SPEED
texts = json.loads(Path(sys.argv[1]).read_text()); adir = Path(sys.argv[2]); adir.mkdir(parents=True, exist_ok=True)
A.ensure_kokoro_files(); out = []
for i, t in enumerate(texts):
    x = A.trim(A.synth_kokoro(A.spoken(t))); x = x / (abs(x).max() or 1) * 0.89
    f = adir / f"scene_{i:02d}.wav"; A.write_wav(f, x)
    try: words = A.align_scene(f, A.spoken(t))
    except Exception as e: words = []; print("align fail", e)
    out.append({"file": str(f), "dur": len(x) / A.SR, "words": words})
(adir / "voice.json").write_text(json.dumps({"voice": A.VOICE, "speed": SPEED, "scenes": out}, indent=1, default=str))
print("voice ok", [round(o["dur"], 2) for o in out])
