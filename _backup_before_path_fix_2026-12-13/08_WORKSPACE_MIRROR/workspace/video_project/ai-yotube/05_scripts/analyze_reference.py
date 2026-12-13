"""Analyze reference videos: probe, transcribe (faster-whisper), scene-detect, contact sheet."""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel
from PIL import Image
from scenedetect import ContentDetector, detect

ROOT = Path(__file__).resolve().parents[1]  # studio root = parent of 05_scripts
REFS = ROOT / "01_references"
OUT = REFS / "analysis"
TRANSCRIPTS = ROOT / "06_transcripts"


def probe(path: Path) -> dict:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
        capture_output=True, text=True, check=True,
    )
    d = json.loads(r.stdout)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), {})
    num, den = (v.get("r_frame_rate", "0/1").split("/") + ["1"])[:2]
    return {
        "duration_s": round(float(d["format"].get("duration", 0)), 2),
        "width": v.get("width"), "height": v.get("height"),
        "fps": round(int(num) / max(int(den), 1), 2),
        "video_codec": v.get("codec_name"), "audio_codec": a.get("codec_name"),
        "size_mb": round(int(d["format"].get("size", 0)) / 1e6, 2),
    }


def srt_ts(t: float) -> str:
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02}:{int(m):02}:{int(s):02},{int((s % 1) * 1000):03}"


def load_audio(path: Path) -> np.ndarray:
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
        capture_output=True, check=True,
    ).stdout
    return np.frombuffer(raw, dtype=np.float32)


def transcribe(model, path: Path, name: str) -> dict:
    audio = load_audio(path)
    if audio.size == 0:
        return {"language": None, "words": 0, "segments": 0, "note": "no audio track"}
    segments, info = model.transcribe(audio, vad_filter=True, word_timestamps=True)
    segs = []
    for s in segments:
        segs.append({
            "start": round(s.start, 2), "end": round(s.end, 2), "text": s.text.strip(),
            "words": [{"w": w.word, "s": round(w.start, 2), "e": round(w.end, 2)} for w in (s.words or [])],
        })
    TRANSCRIPTS.mkdir(exist_ok=True)
    (TRANSCRIPTS / f"{name}.json").write_text(json.dumps({"language": info.language, "segments": segs}, indent=2), encoding="utf-8")
    (TRANSCRIPTS / f"{name}.txt").write_text("\n".join(s["text"] for s in segs), encoding="utf-8")
    (TRANSCRIPTS / f"{name}.srt").write_text(
        "\n".join(f"{i}\n{srt_ts(s['start'])} --> {srt_ts(s['end'])}\n{s['text']}\n" for i, s in enumerate(segs, 1)),
        encoding="utf-8",
    )
    return {"language": info.language, "words": sum(len(s["words"]) for s in segs), "segments": len(segs)}


def scenes(path: Path) -> list:
    sl = detect(str(path), ContentDetector(threshold=27.0))
    return [(round(a.seconds, 2), round(b.seconds, 2)) for a, b in sl]


def contact_sheet(path: Path, folder: Path, dur: float, cols=6, rows=4):
    folder.mkdir(parents=True, exist_ok=True)
    n = cols * rows
    fps = n / max(dur, 1)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vf", f"fps={fps:.4f},scale=270:-2", "-frames:v", str(n),
         str(folder / "f_%02d.jpg")], check=True)
    frames = sorted(folder.glob("f_*.jpg"))
    if not frames:
        return
    w, h = Image.open(frames[0]).size
    sheet = Image.new("RGB", (w * cols, h * rows), "black")
    for i, f in enumerate(frames[:n]):
        sheet.paste(Image.open(f), ((i % cols) * w, (i // cols) * h))
    sheet.save(folder.parent / f"{folder.parent.name}_contact_sheet.jpg", quality=85)
    for f in frames:
        f.unlink()
    folder.rmdir()


def make_proxy(path: Path, dest: Path) -> Path:
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(path), "-an", "-vf", "scale=-2:480,fps=15",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "30", str(dest)], check=True)
    return dest


def main():
    import tempfile
    only = sys.argv[1:]
    videos = sorted(list((REFS / "youtube").glob("*.mp4")) + list((REFS / "instagram").glob("*.mp4")))
    if only:
        videos = [v for v in videos if any(o in f"{v.parent.name}_{v.stem}" for o in only)]
    tmp = Path(tempfile.mkdtemp(prefix="proxy_"))
    models = {}

    def get_model(size: str):
        if size not in models:
            models[size] = WhisperModel(size, device="cpu", compute_type="int8")
        return models[size]

    results = {}
    for v in videos:
        name = f"{v.parent.name}_{v.stem}"
        print(f"[{name}] analyzing...", flush=True)
        folder = OUT / name
        folder.mkdir(parents=True, exist_ok=True)
        info = {"file": str(v.relative_to(ROOT)), **probe(v)}
        model = get_model("small" if info["duration_s"] < 200 else "base")
        meta = v.with_suffix(".info.json")
        if meta.exists():
            m = json.loads(meta.read_text(encoding="utf-8"))
            info["meta"] = {k: m.get(k) for k in ("title", "description", "uploader", "channel", "view_count", "like_count", "tags", "webpage_url")}
        try:
            info["transcript"] = transcribe(model, v, name)
        except Exception as e:
            info["transcript"] = {"error": str(e)}
        proxy = make_proxy(v, tmp / f"{name}.mp4")
        sc = scenes(proxy)
        info["scene_count"] = len(sc)
        info["avg_shot_len_s"] = round(info["duration_s"] / max(len(sc), 1), 2)
        info["scenes"] = sc
        long_form = info["duration_s"] > 200
        contact_sheet(proxy, folder / "frames", info["duration_s"], cols=6, rows=8 if long_form else 4)
        proxy.unlink(missing_ok=True)
        (folder / "analysis.json").write_text(json.dumps(info, indent=2, ensure_ascii=False), encoding="utf-8")
        results[name] = info
    if not only:
        (OUT / "ALL_SUMMARY.json").write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    print("DONE", flush=True)


if __name__ == "__main__":
    sys.exit(main())
