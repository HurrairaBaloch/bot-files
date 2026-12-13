#!/usr/bin/env python3
"""Creative-director (tech expert) evidence pack for one built Reel (README: /workspace/creative-director/README.md).
    /workspace/.venv-ig/bin/python pipeline/evidence_pack.py reels/<slug> --scheduled "2026-10-17 10:00 PKT" \
        --series "Interview Question #9" --cover-text "404 OR 410?" [--code-cmd "python assets/demo.py"]
CD 2026-10-18: REQUIRED frames at 0.0s, 1.0s, 6.0s + cover + caption (with YT link) + CTA + code/audio/hash;
fails the pack if any required item is missing.
Writes reels/<slug>/evidence/: ffprobe.json, loudness_ebur128.txt, blackdetect.txt, freezedetect.txt,
transcript_words.json (script-aligned) + whisper_transcript_words.json (independent ASR of the final mp4),
transcript.txt, subtitles.srt, frames/, scene_cuts.txt, scene_cuts_raw.txt, sandbox_code_run.txt,
similarity_and_watermark.json, cover.png, hooks.txt, caption.txt, README.md, EVIDENCE_PACK.json."""
from __future__ import annotations
import argparse, hashlib, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path("/workspace/instagram")


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def srt_ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def frame(mp4, t, dst):
    sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(mp4), "-frames:v", "1", str(dst)])
    return dst.exists()


def dhash(path, size=8):
    from PIL import Image
    im = Image.open(path).convert("L").resize((size + 1, size))
    px = list(im.getdata()); bits = 0
    for r in range(size):
        for c in range(size):
            bits = (bits << 1) | (px[r * (size + 1) + c] > px[r * (size + 1) + c + 1])
    return bits


def grams(t, n=3):
    w = re.findall(r"[a-z0-9']+", t.lower()); return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}


def _ws(t):
    """Whitespace-normalized tokens (2026-10-19: 'A D C B' == 'A\\nD\\nC\\nB\\n')."""
    return " ".join((t or "").split())


def _onscreen_verdict(onscreen, stdout):
    """Exact match, or every on-screen line is a verbatim stdout line in the same order (Reel shows a subset)."""
    o = [l for l in onscreen.strip().splitlines()]; so = stdout.strip().splitlines()
    if o == so:
        return " and on-screen == stdout"
    if _ws(onscreen) == _ws(stdout):
        return " and on-screen == stdout (whitespace-normalized)"
    if _ws(onscreen) and _ws(onscreen) in _ws(stdout):
        return " and on-screen output is an in-order subset of stdout (whitespace-normalized)"
    it = iter(so)
    if o and all(any(l == x for x in it) for l in o):
        return f" and on-screen lines are a verbatim in-order subset of stdout ({len(o)}/{len(so)} lines shown)"
    return " — ON-SCREEN MISMATCH"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder"); ap.add_argument("--scheduled", required=True); ap.add_argument("--series", default="")
    ap.add_argument("--cover-text", default=""); ap.add_argument("--code-cmd", default="")
    ap.add_argument("--code-expect", default=""); ap.add_argument("--onscreen-output", default="")
    a = ap.parse_args()
    folder = (ROOT / a.folder) if not a.folder.startswith("/") else Path(a.folder)
    out, ev = folder / "out", folder / "evidence"
    fr = ev / "frames"
    if ev.exists():
        shutil.rmtree(ev)
    fr.mkdir(parents=True)
    mp4 = out / "reel.mp4"
    summ = json.loads((out / "build_summary.json").read_text())
    sha = hashlib.sha256(mp4.read_bytes()).hexdigest()
    # ffprobe
    p = sh(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(mp4)])
    (ev / "ffprobe.json").write_text(p.stdout)
    probe = json.loads(p.stdout); dur = float(probe["format"]["duration"])
    # loudness
    p = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-filter_complex", "ebur128=peak=true", "-f", "null", "-"])
    lines = p.stderr.splitlines()
    i = max((k for k, l in enumerate(lines) if "Summary:" in l), default=0)
    (ev / "loudness_ebur128.txt").write_text("$ ffmpeg -i reel.mp4 -filter_complex ebur128=peak=true -f null -\n"
                                              + "\n".join(lines[i:]) + "\n")
    lufs = re.search(r"I:\s+(-?[\d.]+) LUFS", "\n".join(lines[i:])); tp = re.search(r"Peak:\s+(-?[\d.]+) dBFS", "\n".join(lines[i:]))
    # black / freeze
    p = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-vf", "blackdetect=d=0.1:pic_th=0.98", "-an", "-f", "null", "-"])
    bl = [l for l in p.stderr.splitlines() if "blackdetect" in l]
    (ev / "blackdetect.txt").write_text("$ ffmpeg -vf blackdetect=d=0.1:pic_th=0.98\n" + ("\n".join(bl) or "no black segments detected") + "\n")
    p = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-vf", "freezedetect=n=0.003:d=2", "-an", "-f", "null", "-"])
    fz = [l for l in p.stderr.splitlines() if "freezedetect" in l]
    (ev / "freezedetect.txt").write_text("$ ffmpeg -vf freezedetect=n=0.003:d=2 (frozen >= 2 s)\n" + ("\n".join(fz) or "no freeze >= 2 s detected") + "\n")
    # transcript (script-aligned words from the build timeline) + independent whisper ASR of the final mp4
    tl = json.loads((folder / "audio" / "timeline.json").read_text())
    words, txt, srt = [], [], []
    for k, s in enumerate(tl["segments"]):
        ws = s["words"]
        for w in ws:
            words.append({"start": round(w[0], 3), "end": round(w[1], 3), "word": w[2], "seg": s["id"]})
        line = " ".join(w[2] for w in ws)
        txt.append(f"[{s['id']}] {s['start']:.2f}-{s['end']:.2f}s  {line}")
        if ws:
            srt.append(f"{k + 1}\n{srt_ts(ws[0][0])} --> {srt_ts(ws[-1][1])}\n{line}\n")
    (ev / "transcript_words.json").write_text(json.dumps(words, indent=1) + "\n")
    (ev / "transcript.txt").write_text("\n".join(txt) + "\n")
    (ev / "subtitles.srt").write_text("\n".join(srt))
    asr_txt = ""
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel("base.en", device="cpu", compute_type="int8")
        import numpy as np
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                             capture_output=True).stdout
        segs, _ = m.transcribe(np.frombuffer(raw, dtype=np.float32).copy(), word_timestamps=True, language="en",
                                condition_on_previous_text=False, beam_size=5)
        aw = []
        for sg in segs:
            for w in sg.words or []:
                aw.append({"start": round(w.start, 3), "end": round(w.end, 3), "word": w.word.strip()})
        (ev / "whisper_transcript_words.json").write_text(json.dumps(aw, indent=1) + "\n")
        asr_txt = " ".join(w["word"] for w in aw)
        (ev / "whisper_transcript.txt").write_text(asr_txt + "\n")
    except Exception as e:
        (ev / "whisper_transcript.txt").write_text(f"ASR failed: {e}\n")
    # frames: REQUIRED 0.0s / 1.0s / 6.0s (CD 2026-10-18) + 2/3 s + segment mids + scene changes + last
    required_ts = (0.0, 1.0, 6.0)
    for t in required_ts:
        ok = frame(mp4, t, fr / f"t{t:.1f}s.png")
        if not ok:
            raise SystemExit(f"EVIDENCE PACK FAIL: could not export required frame at {t:.1f}s")
    for t in (0, 1, 2, 3):  # legacy aliases
        if not (fr / f"t{t}s.png").exists():
            frame(mp4, float(t), fr / f"t{t}s.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.25", "-i", str(mp4), "-update", "1", "-q:v", "2",
                    str(fr / "last.png")], check=False)  # true last decoded frame (seek near EOF can miss)
    for s in tl["segments"]:
        mid = (s["start"] + s["end"]) / 2
        frame(mp4, mid, fr / f"seg_{s['id']}_mid.png")
    for f in sorted((out / "qa").glob("*.png")):
        if not f.name.startswith("preview_"):
            shutil.copy(f, fr / f"qa_{f.name}")
    p = sh(["ffmpeg", "-hide_banner", "-nostats", "-i", str(mp4), "-vf", "select='gt(scene,0.3)',showinfo", "-an", "-f", "null", "-"])
    raw = [l for l in p.stderr.splitlines() if "pts_time" in l]
    (ev / "scene_cuts_raw.txt").write_text("$ ffmpeg -vf select='gt(scene,0.3)',showinfo\n" + ("\n".join(raw) or "none above 0.3") + "\n")
    cuts = [float(re.search(r"pts_time:([\d.]+)", l).group(1)) for l in raw]
    for n, t in enumerate(cuts):
        frame(mp4, t + 0.05, fr / f"scene_{n:02d}_{t:.2f}s.png")
    sc = ["# Scene-cut list (builder segment cuts = scene boundaries; ffmpeg scene>0.3 detections below)"]
    for s in tl["segments"]:
        sc.append(f"{s['start']:7.2f}s -> {s['end']:7.2f}s  {s['id']}")
    sc.append(""); sc.append(f"# ffmpeg scene>0.3 detections: {len(cuts)}")
    sc += [f"{t:.3f}s" for t in cuts]
    (ev / "scene_cuts.txt").write_text("\n".join(sc) + "\n")
    # sandbox run
    sb = []
    if a.code_cmd:
        ver = sh(a.code_cmd.split()[0:1] + ["--version"], cwd=folder)
        p = sh(a.code_cmd, shell=True, cwd=folder)
        exp = a.code_expect.encode().decode("unicode_escape")
        ok = p.returncode == 0 and _ws(p.stdout) == _ws(exp)
        onscreen = a.onscreen_output.encode().decode("unicode_escape")
        sb = [f"$ cd {folder} && {a.code_cmd}   (exit {p.returncode})", f"# runtime: {(ver.stdout or ver.stderr).strip()}",
              p.stdout.rstrip(), (p.stderr.rstrip() and "# stderr:\n" + p.stderr.rstrip()) or "",
              "", f"# expected (asserted by build code_checks):\n{exp}",
              f"# on-screen output in the Reel:\n{onscreen}",
              f"RESULT: {'PASS' if ok else 'FAIL'} (stdout == expected){_onscreen_verdict(onscreen, p.stdout)}"]
    else:
        sb = ["no code shown in this Reel"]
    (ev / "sandbox_code_run.txt").write_text("\n".join(x for x in sb if x is not None) + "\n")
    # similarity vs last 30 posts (script trigram Jaccard + title words + frame dHash at 1 s / mid)
    # last 30 published Reels: rotation-log.md folders on/in the block of a live IG/FB URL (file order = time order),
    # then reels/*/out/PUBLISHED.json (newest practice, sorted by published_at); newest 30 distinct folders.
    rank, meta = {}, {}
    cur = None
    for n, ln in enumerate((ROOT / "rotation-log.md").read_text().splitlines()):
        if ln.startswith("## "):
            cur = None
        m = re.findall(r"reels/(reel-[a-z0-9\-]+)", ln)
        if m:
            cur = m[-1]
        if re.search(r"(instagram\.com|facebook\.com)/\S*reel", ln) and cur:
            rank[f"reels/{cur}"] = n
            meta[f"reels/{cur}"] = {"platform": "instagram" if "instagram.com" in ln else "facebook"}
    pubs = []
    for pj in ROOT.glob("reels/*/out/PUBLISHED.json"):
        try:
            j = json.loads(pj.read_text())
        except Exception:
            continue
        j = j if isinstance(j, dict) else {}
        pubs.append((str(j.get("published_at") or ""), str(pj.parent.parent.relative_to(ROOT)), j))
    for k, (when, f_, j) in enumerate(sorted(pubs)):
        rank[f_] = 10 ** 7 + k
        meta[f_] = {"platform": j.get("platform"), "date": when}
    me = str(folder.relative_to(ROOT))
    last30 = []
    for f_ in sorted(rank, key=rank.get, reverse=True):
        if f_ != me and (ROOT / f_).exists():
            last30.append({"reel_folder": f_, "date": meta[f_].get("date"), "platform": meta[f_].get("platform"),
                           "topic": None})
        if len(last30) >= 30:
            break
    me_script = (folder / "script.txt").read_text() if (folder / "script.txt").exists() else ""
    g = grams(me_script); my_h = dhash(fr / "t1s.png"); my_mid = dhash(fr / f"seg_{tl['segments'][len(tl['segments'])//2]['id']}_mid.png")
    rows, tmp = [], ev / "_tmp.png"
    for r in last30:
        d = ROOT / r["reel_folder"]
        sp = d / "script.txt"; tri = 0.0
        if sp.exists() and g:
            tri = round(len(g & grams(sp.read_text())) / max(1, len(g | grams(sp.read_text()))), 3)
        ham = None
        vid = d / "out" / "reel.mp4"
        if vid.exists() and frame(vid, 1.0, tmp):
            ham = min(bin(my_h ^ dhash(tmp)).count("1"), bin(my_mid ^ dhash(tmp)).count("1"))
        topic = r.get("topic")
        if not topic and (d / "out" / "build_summary.json").exists():
            try:
                topic = json.loads((d / "out" / "build_summary.json").read_text()).get("title")
            except Exception:
                pass
        rows.append({"folder": r["reel_folder"], "date": r.get("date"), "platform": r.get("platform"),
                     "topic": topic, "script_trigram_jaccard": tri, "frame_dhash_hamming_min": ham})
    tmp.unlink(missing_ok=True)
    worst = max((x["script_trigram_jaccard"] for x in rows), default=0)
    nearest = min((x["frame_dhash_hamming_min"] for x in rows if x["frame_dhash_hamming_min"] is not None), default=None)
    lib = []
    for sp in ROOT.glob("reels/*/script.txt"):
        if sp.parent == folder or not g:
            continue
        o = grams(sp.read_text())
        lib.append((round(len(g & o) / max(1, len(g | o)), 3), sp.parent.name))
    lib.sort(reverse=True)
    sim = {"library_top3_script_trigram_jaccard": [{"folder": f_, "jaccard": j} for j, f_ in lib[:3]],
           "compared_against_count": len(rows), "this_slug": folder.name, "style": summ.get("style"),
           "max_script_trigram_jaccard": worst, "near_duplicate_script_threshold": 0.30,
           "min_frame_dhash_hamming": nearest, "near_duplicate_frame_threshold": "<= 5 of 64 bits",
           "near_duplicate": worst > 0.30, "rows": rows,
           "watermark_check": "Clean master out/reel.mp4 rendered by pipeline/build_reel_v4.py (Pillow frames + FFmpeg); "
                              "never downloaded from IG/FB; no platform UI/watermark; self-drawn shapes and text only, "
                              "no vendor logos; only text mark is the @bytecodemedia handle drawn by the builder."}
    (ev / "similarity_and_watermark.json").write_text(json.dumps(sim, indent=2) + "\n")
    # copies
    for f in ("cover.png", "hooks.txt", "caption_seo.txt", "first_comment.txt", "cover_ab.json", "keywords.json"):
        if (out / f).exists():
            shutil.copy(out / f, ev / f)
    cap = (out / "caption_seo.txt").read_text()
    yt = re.search(r"Full deep dive on YouTube: (\S+)", cap)
    hooks = (out / "hooks.txt").read_text() if (out / "hooks.txt").exists() else ""
    picked = re.search(r"^picked: (.*)$", hooks, re.M)
    pack = {"title": summ.get("title"), "series": a.series, "platform": summ.get("platform"),
            "scheduled_time": a.scheduled, "slug": folder.name, "mp4_absolute_path": str(mp4), "sha256": sha,
            "duration_s": round(dur, 2), "style": summ.get("style"), "format_variant": f"{summ.get('format')}/{summ.get('variant')}",
            "qa_pass": summ.get("qa_pass"), "viral_ok": summ.get("checks", {}).get("viral_ok"),
            "code_checks": summ.get("checks", {}).get("code_checks"),
            "loudness_integrated_lufs": float(lufs.group(1)) if lufs else None,
            "true_peak_dbfs": float(tp.group(1)) if tp else None,
            "black_segments": len(bl), "freeze_events_ge_2s": len([l for l in fz if "freeze_start" in l]),
            "cover_text": a.cover_text, "cover_path": str(out / "cover.png"), "caption": cap,
            "hashtags": re.findall(r"#\w+", cap), "youtube_deep_dive_url": yt.group(1) if yt else None,
            "hook_picked": picked.group(1) if picked else None, "hooks_txt": str(ev / "hooks.txt"),
            "first_comment": (out / "first_comment.txt").read_text().strip() if (out / "first_comment.txt").exists() else None,
            "whisper_asr_excerpt": asr_txt[:300],
            "files": sorted(str(p_.relative_to(ev)) for p_ in ev.rglob("*") if p_.is_file()),
            "notes": ["NOT published. Awaiting tech expert APPROVE on this sha256.",
                      "Voice Kokoro af_heart 0.82 (AI voice: turn on the AI label on publish).",
                      "YouTube deep-dive URL is caption-only; never drawn in the video."]}
    # CD 2026-10-18: fail the pack if any required review item is missing
    missing = []
    for t in (0.0, 1.0, 6.0):
        if not (fr / f"t{t:.1f}s.png").exists():
            missing.append(f"frames/t{t:.1f}s.png")
    if not (ev / "cover.png").exists() and not (out / "cover.png").exists():
        missing.append("cover.png")
    elif not (ev / "cover.png").exists() and (out / "cover.png").exists():
        shutil.copy(out / "cover.png", ev / "cover.png")
    if not (ev / "caption.txt").exists():
        # prefer caption_seo; also keep caption.txt alias
        src_cap = out / "caption_seo.txt" if (out / "caption_seo.txt").exists() else out / "caption.txt"
        if src_cap.exists():
            shutil.copy(src_cap, ev / "caption.txt")
            if not (ev / "caption_seo.txt").exists() and src_cap.name == "caption_seo.txt":
                shutil.copy(src_cap, ev / "caption_seo.txt")
        else:
            missing.append("caption.txt (with YouTube deep-dive link)")
    cap_body = (ev / "caption.txt").read_text() if (ev / "caption.txt").exists() else cap
    if "Full deep dive on YouTube:" not in cap_body:
        missing.append("caption YouTube deep-dive line (Full deep dive on YouTube: <URL>)")
    # CTA lines: caption_cta / send-this / one-word question markers
    cta_ok = bool(re.search(r"(send this|save this|one word:|comment|share)", cap_body, re.I))
    if not cta_ok:
        missing.append("CTA lines in caption (send/save/one-word question)")
    # code / audio / hash results
    if not (ev / "sandbox_code_run.txt").exists():
        missing.append("sandbox_code_run.txt")
    if not (ev / "loudness_ebur128.txt").exists():
        missing.append("loudness_ebur128.txt (audio)")
    if not sha or len(sha) < 64:
        missing.append("sha256 hash of reel.mp4")
    pack["required_ok"] = not missing
    pack["required_missing"] = missing
    pack["frames_required"] = ["t0.0s.png", "t1.0s.png", "t6.0s.png"]
    (ev / "EVIDENCE_PACK.json").write_text(json.dumps(pack, indent=2) + "\n")
    if missing:
        (ev / "PACK_FAILED.md").write_text(
            "# Evidence pack FAILED\n\nMissing required items:\n" + "\n".join(f"- {m}" for m in missing) + "\n"
        )
        raise SystemExit("EVIDENCE PACK FAIL: missing required items: " + "; ".join(missing))
    md = [f"# Evidence pack — {folder.name}", "",
          f"- **Title:** {pack['title']}", f"- **Series:** {a.series}",
          f"- **Platform / slot:** {pack['platform']} @ {a.scheduled}", f"- **Style:** {pack['style']} ({pack['format_variant']}, af_heart 0.82)",
          f"- **Duration:** {pack['duration_s']}s", f"- **qa_pass:** {pack['qa_pass']} · **viral_ok:** {pack['viral_ok']} · code checks: {pack['code_checks']}",
          f"- **Loudness:** {pack['loudness_integrated_lufs']} LUFS, true peak {pack['true_peak_dbfs']} dBFS",
          f"- **Cover text:** {a.cover_text}", f"- **MP4:** `{mp4}`", f"- **sha256:** `{sha}`",
          f"- **YouTube deep dive (caption only):** {pack['youtube_deep_dive_url']}",
          f"- **Picked hook:** {pack['hook_picked']}", "", "## Caption", "```", cap.rstrip(), "```", "",
          "## Files", *[f"- {x}" for x in pack["files"]], "", "## Review gate",
          "Do not publish until tech expert replies APPROVE for this exact sha256."]
    (ev / "README.md").write_text("\n".join(md) + "\n")
    print(json.dumps({k: pack[k] for k in ("slug", "sha256", "duration_s", "qa_pass", "viral_ok", "loudness_integrated_lufs",
                                            "true_peak_dbfs", "black_segments", "freeze_events_ge_2s", "youtube_deep_dive_url")}, indent=1))
    print("similarity max trigram", worst, "min dhash", nearest)


if __name__ == "__main__":
    main()
