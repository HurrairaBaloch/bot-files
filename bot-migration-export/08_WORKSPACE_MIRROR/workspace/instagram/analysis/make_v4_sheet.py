"""Contact sheet of the v4 format samples: per format = frame 0 | mid frame | late frame | cover (+ v2 before)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path("/workspace/instagram/samples_v4")
MID = {"meme": ["01_why_c_end", "02_fix_c_end"], "ide": ["01_bug_c_end", "02_fix_c_end"],
       "whiteboard": ["01_why_c_end", "02_fix_c_end"], "versus": ["01_choice_c_end", "02_win_c_end"],
       "news": ["01_why_c_end", "02_fix_c_end"]}
FONT = "/workspace/instagram/pipeline/fonts"
tw, th = 300, 533
cols = ["frame 0 (hook)", "mid frame", "late frame", "cover"]
fmts = [f for f in MID if (ROOT / f / "out" / "reel.mp4").exists()]
lab_w, head_h, pad = 250, 110, 16
Wt = lab_w + len(cols) * (tw + pad) + pad
Ht = head_h + len(fmts) * (th + pad) + pad + 60
sheet = Image.new("RGB", (Wt, Ht), (245, 245, 240))
d = ImageDraw.Draw(sheet)
def font(sz, bold=True):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()
d.text((pad, 18), "v4: one topic, 5 formats (voice FIXED: Andrew)", font=font(30), fill=(20, 20, 20))
for j, cname in enumerate(cols):
    d.text((lab_w + pad + j * (tw + pad), 70), cname, font=font(22), fill=(60, 60, 60))
for i, f in enumerate(fmts):
    y = head_h + i * (th + pad)
    s = json.loads((ROOT / f / "out" / "build_summary.json").read_text())
    lum = s.get("mean_luma_qa_frames", {})
    avg = sum(lum.values()) / max(1, len(lum))
    d.text((pad, y + 10), f.upper(), font=font(34), fill=(10, 10, 10))
    info = [s["voice"].replace("Neural", ""), s["music"], f"sfx: {s['sfx_set']}", f"cover: {s['cover_style']}",
            f"font: {s['font_pair']}", f"{s['duration']:.1f}s", f"luma ~{avg:.0f}/255",
            f"sync {'PASS' if s['sync_pass'] else 'FAIL'} / safe {'PASS' if s['safe_zone_pass'] else 'FAIL'}",
            f"pacing {'PASS' if s['pacing_pass'] else 'FAIL'}"]
    for k, t in enumerate(info):
        d.text((pad, y + 60 + k * 30), t, font=font(18, False), fill=(50, 50, 50))
    files = [ROOT / f / "out" / "qa" / "frame0.png"] + [ROOT / f / "out" / "qa" / f"{m}.png" for m in MID[f]] + \
            [ROOT / f / "out" / "cover.png"]
    for j, p in enumerate(files):
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        x = lab_w + pad + j * (tw + pad)
        sheet.paste(im, (x, y))
        d.rectangle([x - 1, y - 1, x + tw, y + th], outline=(180, 180, 180))
d.text((pad, Ht - 45), "v2 (before, now forbidden): near-black BG, small centred card, numbered step bar, luma 34-38. "
       "See analysis/frames_grid_recent12.png", font=font(18, False), fill=(120, 40, 40))
out = Path("/workspace/instagram/analysis/v4_formats_sheet.png")
sheet.save(out)
print(out, sheet.size)
