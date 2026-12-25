from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys

U = "/mnt/user-data/uploads/"
W_ = "/home/user/work/"
VARIANTS = {
    1: dict(src="d869240e-IMG_5869.png", crop=(0, 220, 768, 1150), side="right",
            head=[("Sa'yo pa rin ang", 0), ("FB page, guests", 0), ("at buong rate mo.", 1)],
            bullets=["100% ng nightly rate, sa'yo", "Booked dates, kusang nagsasara",
                     "iCal check sa Airbnb at Booking.com", "para mabawasan ang double booking"]),
    2: dict(src="506ee0f3-IMG_5867.png", crop=(0, 250, 768, 1180), side="left",
            head=[("Booked na?", 0), ("Kusang sarado", 1), ("na ang petsa.", 1)],
            bullets=["Libreng booking page at calendar", "I-link lang sa sarili mong FB page",
                     "100% ng nightly rate, sa'yo"]),
    3: dict(src="e8cfd7cf-IMG_5868.png", crop=(0, 150, 768, 1080), side="right",
            head=[("Bawasan ang", 0), ("double booking", 1), ("ngayong peak season.", 0)],
            bullets=["iCal check sa Airbnb at Booking.com", "bago kumpirmahin ang booking",
                     "Booked dates, kusang nagsasara", "100% ng nightly rate, sa'yo"]),
    12: dict(src=W_+"r5870.png", crop=(0, 150, 768, 1080), side="left",
            head=[("Partner mo", 0), ("sa bookings,", 0), ("hindi kapalit ng page mo.", 1)],
            bullets=["Tuloy ang FB page at guests mo", "100% ng nightly rate, sa'yo",
                     "Booked dates, kusang nagsasara"]),
    13: dict(src=W_+"r5871.png", crop=(0, 250, 768, 1180), side="right",
            head=[("Isang link sa", 0), ("FB page mo,", 0), ("kita na ang open dates.", 1)],
            bullets=["Libreng booking page at calendar", "Booked dates, kusang nagsasara",
                     "100% ng nightly rate, sa'yo"]),
}

S = 2
W, H = 1200*S, 628*S
TEAL = (15, 76, 92); SALMON = (242, 165, 143); MIST = (185, 211, 220); WHITE = (255, 255, 255)
FD = "/usr/share/fonts/opentype/inter/"
def f(n, s): return ImageFont.truetype(FD + n, s*S)

def build(v, out):
    img = Image.new("RGB", (W, H), TEAL)
    photo = Image.open(v["src"] if v["src"].startswith("/") else U + v["src"]).convert("RGB").crop(v["crop"])
    pw = int(photo.width * H / photo.height)
    photo = photo.resize((pw, H), Image.LANCZOS)
    right = v["side"] == "right"
    x0 = W - pw if right else 0
    img.paste(photo, (x0, 0))
    fade = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(fade)
    span = 150*S
    for i in range(span):
        a = int(255*(1-i/span)**1.6)
        x = x0 + i if right else pw - 1 - i
        fd.line([(x, 0), (x, H)], fill=a)
    if right: fd.rectangle((0, 0, x0, H), fill=255)
    else: fd.rectangle((pw, 0, W, H), fill=255)
    img.paste(Image.new("RGB", (W, H), TEAL), (0, 0), fade)
    d = ImageDraw.Draw(img)

    X = 56*S if right else pw + 30*S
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

    maxw = (W - X - 40*S) if not right else (x0 + 60*S - X)
    size = 46
    while True:
        h1 = f("InterDisplay-ExtraBold.otf", size)
        if max(d.textlength(t, font=h1) for t, _ in v["head"]) <= maxw or size <= 34: break
        size -= 1
    y = 106*S
    for t, c in v["head"]:
        d.text((X, y), t, font=h1, fill=SALMON if c else WHITE); y += int(size*1.13)*S
    y += 16*S
    bul = f("Inter-SemiBold.otf", 19); sub = f("Inter-Medium.otf", 16)
    for t in v["bullets"]:
        if t.startswith(("para ", "bago ")):
            d.text((X+26*S, y-6*S), t, font=sub, fill=MIST); y += 26*S; continue
        d.ellipse((X, y+7*S, X+12*S, y+19*S), fill=SALMON)
        d.text((X+26*S, y), t, font=bul, fill=WHITE); y += 34*S

    cta = f("Inter-Bold.otf", 19)
    ct1, ct2 = "Gumawa ng free owner account", "sa swiftstay.uk"
    cy = max(y + 18*S, 432*S)
    cw = max(d.textlength(ct1, font=cta), d.textlength(ct2, font=cta)) + 52*S
    d.rounded_rectangle((X, cy, X+cw, cy+74*S), 37*S, fill=SALMON)
    d.text((X+26*S, cy+12*S), ct1, font=cta, fill=TEAL)
    d.text((X+26*S, cy+38*S), ct2, font=cta, fill=TEAL)
    small = f("Inter-Medium.otf", 13)
    fy = cy + 100*S
    for line in ["Starter plan: libre hanggang Dec 31, 2026.", "Simula Jan 1, 2027: ₱499/buwan."] if not right else \
                ["Starter plan: libre hanggang Dec 31, 2026. Simula Jan 1, 2027: ₱499/buwan."]:
        d.text((X, fy), line, font=small, fill=MIST); fy += 19*S
    img.resize((1200, 628), Image.LANCZOS).save(out, optimize=True)

for n in sys.argv[2:]:
    build(VARIANTS[int(n)], f"{sys.argv[1]}/owner-email-{int(n)-10 if int(n)>10 else n}.png")
