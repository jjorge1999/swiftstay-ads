import sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PHOTO, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1350
TEAL = (15, 76, 92); SAND = (244, 233, 216); CORAL = (232, 115, 90)
WHITE = (255, 255, 255); INK = (30, 42, 48); GOLD = (246, 196, 120)
F = "/usr/share/fonts/opentype/inter/"
def font(n, s): return ImageFont.truetype(F + n, s)
DX = lambda s: font("InterDisplay-ExtraBold.otf", s)
B = lambda s: font("Inter-Bold.otf", s)
R = lambda s: font("Inter-Medium.otf", s)
SB = lambda s: font("Inter-SemiBold.otf", s)

img = Image.new("RGB", (W, H), TEAL)

# photo: top 820px, cover crop
PH = 780
p = Image.open(PHOTO).convert("RGB")
sc = max(W / p.width, PH / p.height)
p = p.resize((int(p.width * sc), int(p.height * sc)), Image.LANCZOS)
ox = (p.width - W) // 2; oy = int((p.height - PH) * 0.45)
p = p.crop((ox, oy, ox + W, oy + PH))
img.paste(p, (0, 0))

# scrims: top for logo, bottom fade into teal
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
for y in range(0, 260):
    a = int(170 * (1 - y / 260))
    od.line([(0, y), (W, y)], fill=TEAL + (a,))
for y in range(280, PH + 1):
    t = (y - 280) / (PH - 280)
    a = int(255 * min(1, 0.25 + t * 0.85)) if t > 0.02 else int(255*t*10)
    od.line([(0, y), (W, y)], fill=TEAL + (a,))
img = Image.alpha_composite(img.convert("RGBA"), ov)
d = ImageDraw.Draw(img)

M = 80
# wordmark + kicker
d.text((M, 62), "Swift", font=DX(46), fill=WHITE)
sw = d.textlength("Swift", font=DX(46))
d.text((M + sw, 62), "Stay", font=DX(46), fill=CORAL)
k = "BAGONG TAON SA NASUGBU"
kf = B(22)
kw = d.textlength(k, font=kf) + 4 * (len(k) - 1)
kx = W - M - kw - 40
d.rounded_rectangle([kx, 60, W - M, 112], radius=26, fill=CORAL)
x = kx + 20
for ch in k:
    d.text((x, 73), ch, font=kf, fill=WHITE)
    x += d.textlength(ch, font=kf) + 4

# hook
hf = DX(104)
d.text((M, 420), "Labing-isa sa sala.", font=hf, fill=WHITE)
d.text((M, 538), "Isa sa hagdan.", font=hf, fill=CORAL)
d.text((M, 672), "Ngayong Media Noche, iisang mesa na lang kayo.", font=R(36), fill=SAND)

# device: long Media Noche table from above with 12 seats
ty, th = 790, 124
tx0, tx1 = M + 40, W - M - 40
# chairs
seats = []
n = 5
for i in range(n):
    cx = tx0 + 70 + i * (tx1 - tx0 - 140) / (n - 1)
    seats += [(cx, ty - 32), (cx, ty + th + 32)]
seats += [(tx0 - 36, ty + th / 2 - 36), (tx0 - 36, ty + th / 2 + 36)]
seats = seats[:11] + [(tx1 + 36, ty + th / 2)]
for (cx, cy) in seats:
    d.ellipse([cx - 21, cy - 21, cx + 21, cy + 21], fill=SAND)
# table
d.rounded_rectangle([tx0, ty, tx1, ty + th], radius=40, fill=(23, 99, 117), outline=SAND, width=4)
# dishes: round fruits & plates
import random
random.seed(20261231)
for i in range(12):
    fx = tx0 + 60 + i * (tx1 - tx0 - 120) / 11
    fy = ty + th / 2 + (18 if i % 2 else -18)
    col = [GOLD, CORAL, (240, 160, 60), (170, 200, 90)][i % 4]
    r = 16 if i % 3 else 22
    d.ellipse([fx - r, fy - r, fx + r, fy + r], fill=col)
lbl = "12 upuan. Walang nasa hagdan."
d.text((W / 2 - d.textlength(lbl, font=SB(28)) / 2, ty + th + 70), lbl, font=SB(28), fill=GOLD)

# facts
fy = 1078
d.text((M, fy), "The Grey Rental House", font=B(34), fill=WHITE)
nm = d.textlength("The Grey Rental House", font=B(34))
d.text((M + nm, fy + 2), "  ·  Nasugbu, Batangas", font=R(32), fill=SAND)
d.text((M, fy + 48), "₱7,500/gabi  ·  hanggang 12 guests  ·  2 bedrooms  ·  4 banyo", font=R(29), fill=WHITE)

# rule + footer
d.line([(M, 1200), (W - M, 1200)], fill=(120, 160, 170), width=2)
d.text((M, 1236), "Dec 30 – Jan 3", font=B(32), fill=CORAL)
d.text((M, 1278), "swiftstay.uk", font=R(24), fill=SAND)
cta = "Silipin ang dates"
cf = DX(30)
cw = d.textlength(cta, font=cf)
d.rounded_rectangle([W - M - cw - 68, 1232, W - M, 1302], radius=35, fill=CORAL)
d.text((W - M - cw - 34, 1249), cta, font=cf, fill=WHITE)

img.convert("RGB").save(OUT, "PNG", optimize=True)
print(OUT, img.size)
