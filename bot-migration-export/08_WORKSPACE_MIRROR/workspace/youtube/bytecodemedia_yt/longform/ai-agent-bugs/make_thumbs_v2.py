# Bolder v2 thumbnails for NS1a8GLcyao (not a tool comparison -> generic icons only, no vendor logos)
import math
src = open("../claude-code-vs-cursor/make_thumbs_v4.py").read()
exec(src[:src.index('CL, CU = ')])

def robot(im, cx, cy, s, col=BLUE, eye=RED):
    glow(im, lambda d, c: d.rounded_rectangle([cx-s, cy-s*.8, cx+s, cy+s*.8], int(s*.3), fill=c), col, int(s*.25), 4)
    d = ImageDraw.Draw(im)
    d.line([(cx, cy-s*.8), (cx, cy-s*1.15)], fill=(0,0,0), width=int(s*.12)); d.line([(cx, cy-s*.8), (cx, cy-s*1.15)], fill=WHITE, width=int(s*.06))
    d.ellipse([cx-s*.14, cy-s*1.3, cx+s*.14, cy-s*1.02], fill=eye, outline=(0,0,0), width=5)
    d.rounded_rectangle([cx-s+10, cy-s*.8+16, cx+s+10, cy+s*.8+16], int(s*.3), fill=(0,0,0))
    d.rounded_rectangle([cx-s, cy-s*.8, cx+s, cy+s*.8], int(s*.3), fill=(220,228,240), outline=(0,0,0), width=8)
    d.rounded_rectangle([cx-s*.8, cy-s*.55, cx+s*.8, cy+s*.3], int(s*.18), fill=(14,16,26))
    for X in (cx-s*.38, cx+s*.38):
        glow(im, lambda dd, c, X=X: dd.ellipse([X-s*.16, cy-s*.28, X+s*.16, cy+s*.04], fill=c), eye, 14, 2)
        d = ImageDraw.Draw(im); d.ellipse([X-s*.16, cy-s*.28, X+s*.16, cy+s*.04], fill=eye)
    d.arc([cx-s*.3, cy+s*.36, cx+s*.3, cy+s*.7], 200, 340, fill=(0,0,0), width=int(s*.08))

def bug(im, cx, cy, s, col=(60,220,100)):
    glow(im, lambda d, c: d.ellipse([cx-s*.6, cy-s*.8, cx+s*.6, cy+s*.8], fill=c), col, int(s*.3), 3)
    d = ImageDraw.Draw(im)
    for k in (-1, 1):
        for j, a in enumerate((-.45, 0, .45)):
            y = cy + a*s
            d.line([(cx, y), (cx+k*s*1.05, y + (j-1)*s*.35)], fill=(0,0,0), width=int(s*.13))
            d.line([(cx, y), (cx+k*s*1.05, y + (j-1)*s*.35)], fill=(20,60,30), width=int(s*.07))
        d.line([(cx+k*s*.15, cy-s*.95), (cx+k*s*.5, cy-s*1.35)], fill=(0,0,0), width=int(s*.08))
    d.ellipse([cx-s*.6, cy-s*.75, cx+s*.6, cy+s*.85], fill=col, outline=(0,0,0), width=8)
    d.ellipse([cx-s*.38, cy-s*1.1, cx+s*.38, cy-s*.5], fill=(20,60,30), outline=(0,0,0), width=7)
    d.line([(cx, cy-s*.5), (cx, cy+s*.85)], fill=(0,0,0), width=7)
    for (x, y) in ((-.3, -.1), (.3, .2), (-.25, .45)): d.ellipse([cx+x*s-s*.1, cy+y*s-s*.1, cx+x*s+s*.1, cy+y*s+s*.1], fill=(0,0,0))

def err_term(im, cx, cy, s):
    terminal(im, cx, cy, s, RED)
    d = ImageDraw.Draw(im)
    f = F(int(s*.2))
    d.text((cx-s*.88, cy+s*.48), "500 ERROR", font=f, fill=RED, anchor="lm", stroke_width=3, stroke_fill=(0,0,0))

def fire(im, cx, cy, s):
    pts = [(cx, cy-s), (cx+s*.35, cy-s*.35), (cx+s*.55, cy-s*.6), (cx+s*.7, cy), (cx+s*.55, cy+s*.6), (cx, cy+s*.8),
           (cx-s*.55, cy+s*.6), (cx-s*.7, cy), (cx-s*.45, cy-s*.45), (cx-s*.25, cy-s*.2)]
    glow(im, lambda d, c: d.polygon(pts, fill=c), (255,100,0), int(s*.35), 3)
    d = ImageDraw.Draw(im); d.polygon(pts, fill=(255,110,20), outline=(0,0,0)); d.line(pts+[pts[0]], fill=(0,0,0), width=6)
    inner = [(x*.55+cx*.45, y*.55+(cy+s*.3)*.45) for x, y in pts]; d.polygon(inner, fill=YEL)

# 1: AI BROKE PROD
im = bg((150, 10, 10), (40, 10, 90)); im = rays_vignette(im, 960, 330, (255, 120, 120))
err_term(im, 1010, 420, 200)
robot(im, 1000, 200, 105)
fire(im, 1180, 590, 75); warn(im, 760, 600, 60)
text(im, "AI BROKE", 360, 230, 190, WHITE, stroke=14)
text(im, "PROD", 360, 470, 290, RED, stroke=18)
banner(im, "5 BUGS AI AGENTS SHIP", 60, 600, 640, 690, RED, 60)
im.save("thumb_v2_1.png")

# 2: VIBE CODED BUGS
im = bg((10, 110, 50), (90, 0, 120)); im = rays_vignette(im, 1000, 330, (150, 255, 170))
editor(im, 1000, 330, 210, (180, 90, 255))
bug(im, 860, 470, 95); bug(im, 1140, 210, 70, (255, 214, 0)); bug(im, 1170, 560, 55, RED)
text(im, "VIBE", 330, 150, 210, WHITE, stroke=14)
text(im, "CODED", 330, 350, 190, YEL, stroke=14)
text(im, "BUGS", 330, 560, 230, (90, 255, 120), stroke=16)
im.save("thumb_v2_2.png")

# 3: DON'T MERGE
im = bg((170, 60, 0), (120, 0, 20)); im = rays_vignette(im, 640, 300, (255, 200, 120))
robot(im, 1020, 330, 150, BLUE, RED)
stamp_img = None
d = ImageDraw.Draw(im)
text(im, "DON'T", 340, 180, 220, WHITE, stroke=15)
text(im, "MERGE", 340, 410, 220, RED, stroke=15)
banner(im, "AI CODING AGENT MISTAKES", 60, 560, 760, 650, (20,20,30), 56, tcol=YEL)
for (x, y, s) in ((830, 600, 50), (1210, 120, 45)): warn(im, x, y, s)
# big red X over the PR
d = ImageDraw.Draw(im)
for a, b in (((870, 160), (1170, 500)), ((1170, 160), (870, 500))):
    d.line([a, b], fill=(0,0,0), width=56); d.line([a, b], fill=RED, width=36)
im.save("thumb_v2_3.png")

g = Image.new("RGB", (1300, 1110), (20, 20, 20))
for i in range(3): g.paste(Image.open(f"thumb_v2_{i+1}.png").resize((640, 360)), (10 + (i % 2) * 650, 10 + (i // 2) * 370))
g.paste(Image.open("thumb_v2_1.png").resize((320, 180)), (660, 740)); g.paste(Image.open("thumb_v2_2.png").resize((320, 180)), (660, 925)); g.paste(Image.open("thumb_v2_3.png").resize((320, 180)), (985, 740))
g.save("thumb_v2_grid.png")
