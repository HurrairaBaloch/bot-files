import sys; sys.path.insert(0, "pipeline/v5"); sys.path.insert(0, "pipeline")
from PIL import Image, ImageDraw
import wb as WB, doodle as DD
class C: pass
def ctx():
    c = C(); c.img = WB.paper().copy(); c.d = ImageDraw.Draw(c.img, "RGBA"); c.rec = []; c.t = 0.3; c.pen = None; return c
def big(c, text, x, y, size, col, hl=False):
    s = WB.fit(text, WB.MARKER, size, 1800, 80)
    if hl:
        w, h = WB.tsize(text, WB.MARKER, s); WB.highlighter(c, x - w / 2 - 20, y + h * 0.15, x + w / 2 + 20, y + h * 1.15, 1, WB.YEL, 255)
    # thick outline for 150px readability
    im, bb = WB._layer(text, WB.MARKER, s, col)
    return WB.write(c, text, x, y, WB.MARKER, s, col, 1, center=True, pen=False)
def save(c, n): c.img.resize((1280, 720), Image.LANCZOS).save(f"thumbnail_{n}.png")
# A: PAY OR WAIT?
c = ctx(); big(c, "PAY OR WAIT?", 960, 70, 230, WB.RED, hl=True)
DD.icon(c, "coin", 520, 690, 230, 1, seed=3); DD.icon(c, "clock", 1400, 690, 230, 1, seed=4)
WB.write(c, "VS", 960, 600, WB.MARKER, 170, WB.INK, 1, center=True, pen=False); save(c, "A")
# B: WRONG PICK?
c = ctx(); big(c, "WRONG PICK?", 960, 60, 240, WB.INK, hl=True)
DD.icon(c, "terminal", 500, 680, 270, 1, seed=1); DD.icon(c, "editor", 1420, 680, 270, 1, seed=2)
WB.cross(c, 800, 470, 75, 1, WB.RED, 5, 26); WB.check(c, 1730, 470, 85, 1, WB.GREEN, 6, 26)
WB.write(c, "?", 960, 560, WB.MARKER, 220, WB.RED, 1, center=True, pen=False); save(c, "B")
# C: ONLY ONE WINS
c = ctx(); big(c, "ONLY ONE WINS", 960, 60, 220, WB.BLUE)
DD.icon(c, "terminal", 520, 680, 260, 1, seed=1); DD.icon(c, "editor", 1400, 680, 260, 1, seed=2)
WB.rcircle(c, 1400, 680, 330, 270, 1, WB.RED, 9, 18)
WB.write(c, "VS", 960, 600, WB.MARKER, 160, WB.RED, 1, center=True, pen=False); save(c, "C")
for n in "ABC":
    Image.open(f"thumbnail_{n}.png").resize((267, 150)).save(f"qa_stills/thumb150_{n}.png")
