import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

U = "/mnt/user-data/uploads/"
src = Image.open(U + "d869240e-IMG_5869.png").convert("RGB").crop((207, 305, 561, 1070))

def coeffs(dst, srcpts):
    # maps output (dst) coords -> input (src) coords
    A, B = [], []
    for (x, y), (u, v) in zip(dst, srcpts):
        A.append([x, y, 1, 0, 0, 0, -u*x, -u*y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v*x, -v*y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()

def grow(q, k):
    cx = sum(p[0] for p in q)/4; cy = sum(p[1] for p in q)/4
    return [(cx+(x-cx)*k, cy+(y-cy)*k) for x, y in q]

def rescreen(name, quad, out, radius):
    quad = grow(quad, 1.045)
    base = Image.open(U + name).convert("RGB")
    w, h = src.size
    # rounded-corner screen
    sm = Image.new("L", src.size, 0)
    ImageDraw.Draw(sm).rounded_rectangle((0, 0, w-1, h-1), radius, fill=255)
    srgba = src.copy(); srgba.putalpha(sm)
    c = coeffs(quad, [(0, 0), (w, 0), (w, h), (0, h)])
    warped = srgba.transform(base.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    warped_rgb = warped.convert("RGB").filter(ImageFilter.GaussianBlur(0.5))
    warped_rgb = ImageEnhance.Brightness(warped_rgb).enhance(0.96)
    alpha = warped.getchannel("A")
    # keep fingers: skin-tone pixels of the original stay on top
    hsv = np.array(base.convert("HSV")).astype(int)
    rgb = np.array(base).astype(int)
    H, S, V = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    skin = (H <= 22) & (S >= 45) & (S <= 190) & (V >= 70) & (rgb[..., 0] > rgb[..., 2] + 25)
    skin = Image.fromarray((skin * 255).astype("uint8")).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(5)) \
        .filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
    a = np.array(alpha).astype(float) * (1 - np.array(skin).astype(float)/255)
    mask = Image.fromarray(a.clip(0, 255).astype("uint8"))
    res = base.copy(); res.paste(warped_rgb, (0, 0), mask)
    res.save(out)

rescreen("28632b0f-IMG_5871.png", [(243, 568), (388, 545), (514, 836), (369, 857)], "r5871.png", 26)
rescreen("28c475de-IMG_5870.png", [(557, 790), (679, 826), (545, 1121), (412, 1079)], "r5870.png", 26)
