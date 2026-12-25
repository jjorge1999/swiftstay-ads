from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys
SRC, OUT = sys.argv[1], sys.argv[2]
S = 2
W, H = 1200*S, 628*S
TEAL = (15, 76, 92); SALMON = (242, 165, 143); MIST = (185, 211, 220); WHITE = (255, 255, 255)
FD = "/usr/share/fonts/opentype/inter/"
def f(n, s): return ImageFont.truetype(FD + n, s*S)

img = Image.new("RGB", (W, H), TEAL)
photo = Image.open(SRC).convert("RGB").crop((0, 220, 768, 1150))
ph_h = H
ph_w = int(photo.width * ph_h / photo.height)
photo = photo.resize((ph_w, ph_h), Image.LANCZOS)
x0 = W - ph_w
img.paste(photo, (x0, 0))
# fade the photo's left edge into the teal panel
fade = Image.new("L", (W, H), 0)
fd = ImageDraw.Draw(fade)
span = 150*S
for i in range(span):
    fd.line([(x0+i, 0), (x0+i, H)], fill=int(255*(1-i/span)**1.6))
fd.rectangle((0, 0, x0, H), fill=255)
img.paste(Image.new("RGB", (W, H), TEAL), (0, 0), fade)
d = ImageDraw.Draw(img)

X = 56*S
logo = f("InterDisplay-ExtraBold.otf", 34)
d.text((X, 40*S), "Swift", font=logo, fill=WHITE)
d.text((X + d.textlength("Swift", font=logo), 40*S), "Stay", font=logo, fill=SALMON)
kick = f("Inter-Bold.otf", 13); kt = "PARA SA OWNERS"
kx = X + d.textlength("SwiftStay", font=logo) + 18*S
kw = d.textlength(kt, font=kick) + len(kt)*2*S
d.rounded_rectangle((kx, 47*S, kx+kw+28*S, 75*S), 14*S, fill=SALMON)
xx = kx + 14*S
for ch in kt:
    d.text((xx, 53*S), ch, font=kick, fill=TEAL); xx += d.textlength(ch, font=kick) + 2*S

h1 = f("InterDisplay-ExtraBold.otf", 46)
y = 106*S
for line, col in [("Sa'yo pa rin ang", WHITE), ("FB page, guests", WHITE), ("at buong rate mo.", SALMON)]:
    d.text((X, y), line, font=h1, fill=col); y += 52*S
y += 16*S
bul = f("Inter-SemiBold.otf", 19)
for t in ["100% ng nightly rate, sa'yo", "Booked dates, kusang nagsasara",
          "iCal check sa Airbnb at Booking.com", "para mabawasan ang double booking"]:
    if t.startswith("para"):
        d.text((X+26*S, y-6*S), t, font=f("Inter-Medium.otf", 16), fill=MIST); y += 26*S; continue
    d.ellipse((X, y+7*S, X+12*S, y+19*S), fill=SALMON)
    d.text((X+26*S, y), t, font=bul, fill=WHITE); y += 34*S

cta = f("Inter-Bold.otf", 19)
ct1, ct2 = "Gumawa ng free owner account", "sa swiftstay.uk"
cy = 432*S
cw = max(d.textlength(ct1, font=cta), d.textlength(ct2, font=cta)) + 52*S
d.rounded_rectangle((X, cy, X+cw, cy+74*S), 37*S, fill=SALMON)
d.text((X+26*S, cy+12*S), ct1, font=cta, fill=TEAL)
d.text((X+26*S, cy+38*S), ct2, font=cta, fill=TEAL)
d.text((X, 532*S), "Starter plan: libre hanggang Dec 31, 2026. Simula Jan 1, 2027: ₱499/buwan.",
       font=f("Inter-Medium.otf", 13), fill=MIST)

img.resize((1200, 628), Image.LANCZOS).save(OUT, optimize=True)
