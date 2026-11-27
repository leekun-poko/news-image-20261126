# Renders the one-image summary of Thursday 26 November 2026 world news.
# Drawn at 2x and downscaled for smooth text; output is a 1024x1024 PNG.
# All layout coordinates in this file are in final-image pixels; the helper
# functions apply the 2x scale, so nothing is ever scaled twice.
from PIL import Image, ImageDraw, ImageFont

from stories import REGIONS, TOP3, MID, LIST, NUMBERS, TIMELINE, EXCLUDED, PINS
from scenes import scene

S = 2
FB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

BG = (246, 247, 249)
INK = (22, 26, 34)
GREY = (96, 102, 112)
BODY = (52, 58, 68)

img = Image.new("RGB", (1024 * S, 1024 * S), BG)
d = ImageDraw.Draw(img)


def F(path, size):
    return ImageFont.truetype(path, int(size * S))


def T(x, y, text, font, fill, anchor=None):
    d.text((x * S, y * S), text, font=font, fill=fill, anchor=anchor)


def R(box, **kw):
    d.rectangle([v * S for v in box], **kw)


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= maxw * S or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def block(x, y, text, font, fill, maxw, leading):
    """Draw wrapped text at unscaled (x, y); return the next free y."""
    for ln in wrap(text, font, maxw):
        T(x, y, ln, font, fill)
        y += leading
    return y


# ---- header -------------------------------------------------------------
R((0, 0, 1024, 58), fill=(16, 24, 44))
T(14, 7, "THE WORLD IN ONE DAY", F(FB, 25), (255, 255, 255))
T(14, 37, "Thursday 26 November 2026  -  the day's news, in every time zone",
  F(FR, 12.5), (178, 196, 224))
T(1010, 10, "32 STORIES", F(FB, 19), (250, 200, 70), anchor="ra")
T(1010, 36, "7 regions", F(FR, 11), (178, 196, 224), anchor="ra")

# ---- number strip --------------------------------------------------------
R((0, 58, 1024, 100), fill=(255, 255, 255), outline=(205, 210, 218))
colw = 1024 / len(NUMBERS)
for i, (num, label) in enumerate(NUMBERS):
    x = i * colw
    T(x + colw / 2, 61, num, F(FB, 19), (178, 44, 54), anchor="ma")
    block(x + 6, 84, label, F(FR, 8.5), GREY, colw - 12, 10)

# ---- region band ---------------------------------------------------------
counts = {}
for _, reg, *_ in TOP3 + MID + LIST:
    counts[reg] = counts.get(reg, 0) + 1
R((0, 100, 1024, 124), fill=(232, 235, 240))
x = 14
for reg, (label, col) in REGIONS.items():
    label2 = f"{label} {counts.get(reg, 0)}"
    wdt = d.textlength(label2, font=F(FB, 10.5)) / S + 18
    R((x, 105, x + wdt, 120), fill=col)
    T(x + 9, 107.5, label2, F(FB, 10.5), (255, 255, 255))
    x += wdt + 8
T(1010, 108, "counts by region", F(FR, 9), GREY, anchor="ra")

# ---- timeline (single-line events) ----------------------------------------
R((0, 124, 1024, 148), fill=(255, 255, 255))
d.line([14 * S, 134 * S, 1010 * S, 134 * S], fill=(150, 158, 170), width=2 * S)
tw = 996 / len(TIMELINE)
for i, (tm, ev) in enumerate(TIMELINE):
    cx = 14 + tw * i + tw / 2
    d.ellipse([(cx - 3) * S, 131 * S, (cx + 3) * S, 137 * S], fill=(178, 44, 54))
    T(cx, 125.5, tm, F(FB, 8.5), INK, anchor="ma")
    block(14 + tw * i + 4, 139, ev, F(FR, 7.5), GREY, tw - 8, 9)

# ---- top 3 large cards -----------------------------------------------------
cw = (1024 - 28 - 16) / 3
for i, (num, reg, sc, head, body, src) in enumerate(TOP3):
    x0 = 14 + i * (cw + 8)
    y0, y1 = 154, 304
    label, col = REGIONS[reg]
    R((x0, y0, x0 + cw, y1), fill=(255, 255, 255), outline=(198, 204, 212))
    scene(d, sc, (int((x0 + 4) * S), int((y0 + 4) * S), int((x0 + cw - 4) * S), int((y0 + 82) * S)))
    R((x0 + 6, y0 + 6, x0 + 34, y0 + 26), fill=col)
    T(x0 + 20, y0 + 9, str(num), F(FB, 13), (255, 255, 255), anchor="ma")
    T(x0 + cw - 8, y0 + 88, f"{label} - {src}", F(FB, 8.5), col, anchor="ra")
    y = block(x0 + 8, y0 + 100, head, F(FB, 12.5), INK, cw - 16, 15)
    block(x0 + 8, y + 2, body, F(FR, 9.5), BODY, cw - 16, 11.5)

# ---- middle tier: 12 illustrated cards -------------------------------------
cw2 = (1024 - 28 - 24) / 4
rh = 76
for idx, (num, reg, sc, head, body, src) in enumerate(MID):
    r, c = divmod(idx, 4)
    x0 = 14 + c * (cw2 + 8)
    y0 = 312 + r * (rh + 6)
    label, col = REGIONS[reg]
    R((x0, y0, x0 + cw2, y0 + rh), fill=(255, 255, 255), outline=(205, 210, 218))
    R((x0, y0, x0 + 5, y0 + rh), fill=col)
    scene(d, sc, (int((x0 + 9) * S), int((y0 + 5) * S), int((x0 + 61) * S), int((y0 + 42) * S)))
    T(x0 + 10, y0 + 50, f"{num}. {src}", F(FB, 7.5), col)
    y = block(x0 + 66, y0 + 4, head, F(FB, 9), INK, cw2 - 72, 10.5)
    block(x0 + 66, y + 1, body, F(FR, 7.8), BODY, cw2 - 72, 9.3)

# ---- bottom list: 17 compact stories ---------------------------------------
ly0 = 312 + 3 * (rh + 6) + 6
R((14, ly0, 1010, 878), fill=(255, 255, 255), outline=(198, 204, 212))
T(22, ly0 + 5, "ALSO THAT DAY - STORIES 16-32", F(FB, 11), INK)
half = (len(LIST) + 1) // 2
for j, (num, reg, head, body, src) in enumerate(LIST):
    c = 0 if j < half else 1
    r = j if j < half else j - half
    x0 = 22 + c * 494
    y0 = ly0 + 23 + r * 33
    label, col = REGIONS[reg]
    R((x0, y0 + 1, x0 + 20, y0 + 15), fill=col)
    T(x0 + 10, y0 + 3, str(num), F(FB, 8.5), (255, 255, 255), anchor="ma")
    y = block(x0 + 25, y0, head, F(FB, 9), INK, 462, 10.5)
    block(x0 + 25, y, f"{body} ({src})", F(FR, 8), GREY, 462, 9.5)

# ---- footer: world map with pins + date-check box ---------------------------
R((0, 882, 1024, 1024), fill=(16, 24, 44))
T(14, 888, "WHERE IT HAPPENED - STORY NUMBERS ON THE MAP", F(FB, 10.5), (255, 255, 255))
MX, MY, MW, MH = 14, 908, 620, 104
continents = [
    [(40, 18), (150, 8), (215, 30), (190, 62), (150, 66), (120, 95), (95, 66), (55, 55)],
    [(150, 72), (185, 70), (200, 105), (178, 132), (160, 100)],
    [(300, 22), (360, 12), (395, 30), (385, 55), (330, 58), (300, 45)],
    [(315, 62), (375, 60), (390, 95), (365, 128), (335, 125), (318, 95)],
    [(390, 28), (520, 15), (610, 35), (590, 70), (480, 66), (420, 60), (395, 50)],
    [(520, 78), (585, 74), (612, 96), (575, 112), (535, 104)],
]
for poly in continents:
    pts = [((MX + px * MW / 640) * S, (MY + py * MH / 140) * S) for px, py in poly]
    d.polygon(pts, fill=(64, 92, 128))
# spread pins in dense clusters so every number stays readable
JITTER = {5: (-14, -8), 6: (10, 6), 14: (-4, 12), 16: (16, -10), 17: (26, 2),
          22: (-18, -4), 26: (-8, -14), 30: (4, -16), 18: (14, 8), 28: (-12, 10),
          3: (8, -12), 9: (-16, 6), 8: (12, -6), 27: (-14, 4), 31: (16, 10),
          15: (2, 16), 1: (-14, 0), 2: (16, -8), 32: (0, 14), 24: (-10, 12)}
for num, (px, py) in PINS.items():
    jx, jy = JITTER.get(num, (0, 0))
    cx, cy = MX + px * MW / 1000 + jx, MY + py * MH / 340 + jy
    d.ellipse([(cx - 6.5) * S, (cy - 6.5) * S, (cx + 6.5) * S, (cy + 6.5) * S], fill=(250, 200, 70))
    T(cx, cy - 5, str(num), F(FB, 7.5), (16, 24, 44), anchor="ma")

BX = 650
T(BX, 888, "DATE CHECK - EXCLUDED, AND WHY", F(FB, 10.5), (250, 200, 70))
y = 906
for ex in EXCLUDED:
    y = block(BX, y, "- " + ex, F(FR, 9), (205, 216, 235), 360, 11) + 2
T(BX, 992, "Sources: Reuters, AP, BBC, Euronews, Japan Times, NDTV, ANI, Janes.",
  F(FR, 8.5), (150, 166, 196))
T(BX, 1004, "Events happened or were first reported on 26 Nov 2026.",
  F(FR, 8.5), (150, 166, 196))

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
