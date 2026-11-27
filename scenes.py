# Small scene illustrations for the news cards, drawn with PIL primitives.
# Each drawer paints inside a box (x0, y0, x1, y1) on the given ImageDraw.
from PIL import ImageDraw


def _flame(d, cx, cy, s, col=(232, 110, 30)):
    d.polygon([(cx, cy - s), (cx + s * 0.55, cy + s * 0.4), (cx + s * 0.25, cy + s),
               (cx - s * 0.25, cy + s), (cx - s * 0.55, cy + s * 0.4)], fill=col)
    d.polygon([(cx, cy - s * 0.35), (cx + s * 0.3, cy + s * 0.45), (cx, cy + s * 0.85),
               (cx - s * 0.3, cy + s * 0.45)], fill=(248, 190, 60))


def _smoke(d, x, y, s):
    for dx, dy, r in ((0, 0, s), (s * 0.8, -s * 0.3, s * 0.8), (s * 1.5, 0, s * 0.65)):
        d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=(120, 124, 132))


def scene(d, kind, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    sky = (214, 228, 242)
    d.rectangle(box, fill=sky)
    if kind == "tariff":
        d.rectangle([x0, y1 - h * 0.25, x1, y1], fill=(90, 130, 170))
        for i, c in enumerate(((196, 110, 24), (34, 132, 76), (178, 44, 54))):
            bx = x0 + w * (0.12 + 0.28 * i)
            d.rectangle([bx, cy - h * 0.1, bx + w * 0.2, cy + h * 0.22], fill=c)
            d.rectangle([bx, cy - h * 0.1, bx + w * 0.2, cy - h * 0.02], outline=(40, 40, 40))
        d.polygon([(x0 + w * 0.1, y0 + h * 0.18), (x0 + w * 0.55, y0 + h * 0.18),
                   (x0 + w * 0.48, y1 - h * 0.25), (x0 + w * 0.2, y1 - h * 0.25)], fill=(70, 74, 84))
        d.rectangle([x0 + w * 0.62, y0 + h * 0.3, x0 + w * 0.66, y1 - h * 0.25], fill=(60, 60, 66))
        d.polygon([(x0 + w * 0.66, y0 + h * 0.3), (x0 + w * 0.92, y0 + h * 0.42),
                   (x0 + w * 0.66, y0 + h * 0.52)], fill=(238, 238, 238))
    elif kind == "storm":
        d.rectangle(box, fill=(148, 168, 192))
        for i in range(6):
            lx = x0 + w * (0.08 + 0.15 * i)
            d.line([lx, y0 + h * 0.1, lx - w * 0.05, y0 + h * 0.55], fill=(70, 100, 140), width=3)
        d.ellipse([cx - w * 0.13, cy - h * 0.34, cx + w * 0.13, cy + h * 0.22], fill=(226, 84, 120))
        d.arc([cx - w * 0.13, cy - h * 0.34, cx + w * 0.13, cy + h * 0.22], 90, 270, fill=(255, 214, 90), width=5)
        d.line([cx - w * 0.05, cy + h * 0.22, cx - w * 0.03, cy + h * 0.4], fill=(90, 70, 40), width=2)
        d.line([cx + w * 0.05, cy + h * 0.22, cx + w * 0.03, cy + h * 0.4], fill=(90, 70, 40), width=2)
        d.rectangle([cx - w * 0.05, cy + h * 0.4, cx + w * 0.05, cy + h * 0.48], fill=(120, 60, 30))
        d.rectangle([x0, y1 - h * 0.18, x1, y1], fill=(70, 110, 150))
        d.arc([x0 + w * 0.05, y1 - h * 0.3, x0 + w * 0.4, y1], 180, 360, fill=(255, 255, 255), width=3)
    elif kind == "refinery_attack":
        d.rectangle(box, fill=(196, 178, 160))
        d.rectangle([x0, y1 - h * 0.3, x1, y1], fill=(90, 130, 170))
        for i in range(3):
            tx = x0 + w * (0.15 + 0.25 * i)
            d.rectangle([tx, cy - h * 0.05, tx + w * 0.12, y1 - h * 0.3], fill=(150, 150, 156))
            d.rectangle([tx, cy - h * 0.2, tx + w * 0.12, cy - h * 0.05], fill=(170, 170, 176))
        _flame(d, x0 + w * 0.68, cy - h * 0.05, h * 0.22)
        _smoke(d, x0 + w * 0.6, y0 + h * 0.18, h * 0.1)
        d.polygon([(x0 + w * 0.05, y1 - h * 0.3), (x0 + w * 0.4, y1 - h * 0.3),
                   (x0 + w * 0.34, y1 - h * 0.14), (x0 + w * 0.1, y1 - h * 0.14)], fill=(52, 58, 68))
    elif kind == "satellite":
        d.rectangle(box, fill=(24, 34, 74))
        for sx, sy in ((0.15, 0.2), (0.7, 0.15), (0.85, 0.45), (0.3, 0.5), (0.55, 0.3)):
            d.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 4, y0 + h * sy + 4], fill=(255, 255, 255))
        d.rectangle([cx - w * 0.07, cy - h * 0.16, cx + w * 0.07, cy + h * 0.16], fill=(220, 224, 230))
        d.rectangle([cx - w * 0.3, cy - h * 0.1, cx - w * 0.09, cy + h * 0.1], fill=(64, 110, 200))
        d.rectangle([cx + w * 0.09, cy - h * 0.1, cx + w * 0.3, cy + h * 0.1], fill=(64, 110, 200))
        d.arc([x0 + w * 0.08, y1 - h * 0.5, x1 - w * 0.08, y1 + h * 0.3], 180, 360, fill=(90, 170, 90), width=5)
    elif kind == "parliament":
        d.rectangle([x0 + w * 0.15, cy, x1 - w * 0.15, y1 - h * 0.08], fill=(232, 226, 210))
        d.polygon([(x0 + w * 0.1, cy), (cx, y0 + h * 0.12), (x1 - w * 0.1, cy)], fill=(150, 60, 50))
        for i in range(5):
            px = x0 + w * (0.22 + 0.13 * i)
            d.rectangle([px, cy + h * 0.08, px + w * 0.05, y1 - h * 0.16], fill=(255, 255, 255))
        d.rectangle([cx - 3, y0 + h * 0.12, cx + 3, cy], fill=(120, 120, 120))
        d.rectangle([cx + 3, y0 + h * 0.14, cx + w * 0.14, y0 + h * 0.3], fill=(40, 80, 180))
    elif kind == "bank":
        d.polygon([(x0 + w * 0.12, cy - h * 0.1), (cx, y0 + h * 0.1), (x1 - w * 0.12, cy - h * 0.1)], fill=(90, 90, 100))
        for i in range(4):
            px = x0 + w * (0.2 + 0.17 * i)
            d.rectangle([px, cy - h * 0.05, px + w * 0.07, cy + h * 0.3], fill=(240, 240, 244))
        d.rectangle([x0 + w * 0.14, cy + h * 0.32, x1 - w * 0.14, cy + h * 0.4], fill=(90, 90, 100))
        d.text((cx, y0 + h * 0.16), "EUR", fill=(30, 60, 140), anchor="mm")
    elif kind == "chart_up":
        d.rectangle(box, fill=(240, 244, 238))
        pts = [(x0 + w * (0.08 + 0.14 * i), y1 - h * v) for i, v in enumerate((0.25, 0.35, 0.3, 0.5, 0.46, 0.68, 0.8))]
        d.line(pts, fill=(178, 44, 54), width=4)
        for px, py in pts:
            d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(178, 44, 54))
        d.line([x0 + w * 0.06, y1 - h * 0.12, x1 - w * 0.06, y1 - h * 0.12], fill=(120, 120, 120), width=2)
    elif kind == "missile":
        d.rectangle(box, fill=(30, 40, 70))
        d.polygon([(cx - w * 0.05, cy + h * 0.2), (cx, y0 + h * 0.12), (cx + w * 0.05, cy + h * 0.2)], fill=(225, 228, 232))
        _flame(d, cx, cy + h * 0.3, h * 0.16)
        d.rectangle([x0, y1 - h * 0.12, x1, y1], fill=(52, 58, 48))
    elif kind == "tanker_fire":
        d.rectangle([x0, y1 - h * 0.35, x1, y1], fill=(105, 108, 112))
        d.polygon([(x0 + w * 0.12, y1 - h * 0.35), (x0 + w * 0.75, y1 - h * 0.35),
                   (x0 + w * 0.68, y1 - h * 0.18), (x0 + w * 0.2, y1 - h * 0.18)], fill=(60, 60, 66))
        d.rectangle([x0 + w * 0.3, y1 - h * 0.52, x0 + w * 0.58, y1 - h * 0.35], fill=(150, 60, 40))
        _flame(d, x0 + w * 0.44, y1 - h * 0.62, h * 0.2)
        _smoke(d, x0 + w * 0.35, y0 + h * 0.16, h * 0.09)
    elif kind == "depot_blast":
        for i in range(3):
            tx = x0 + w * (0.14 + 0.28 * i)
            d.rectangle([tx, cy - h * 0.02, tx + w * 0.2, y1 - h * 0.12], fill=(205, 170, 60))
        _flame(d, cx, cy - h * 0.12, h * 0.3)
        _smoke(d, cx - w * 0.1, y0 + h * 0.14, h * 0.1)
    elif kind == "mine":
        d.rectangle(box, fill=(150, 128, 96))
        d.polygon([(x0 + w * 0.2, y1), (cx, y0 + h * 0.25), (x0 + w * 0.8, y1)], fill=(110, 92, 64))
        d.ellipse([cx - w * 0.13, cy + h * 0.08, cx + w * 0.13, cy + h * 0.42], fill=(30, 26, 22))
        d.rectangle([x0, y1 - h * 0.2, x1, y1], fill=(70, 110, 150))
    elif kind == "gavel":
        d.rectangle(box, fill=(238, 230, 214))
        d.line([cx - w * 0.22, cy + h * 0.18, cx + w * 0.14, cy - h * 0.2], fill=(130, 84, 40), width=7)
        d.rectangle([cx + w * 0.02, cy - h * 0.3, cx + w * 0.2, cy - h * 0.14], fill=(160, 104, 50))
        d.rectangle([x0 + w * 0.2, y1 - h * 0.2, x1 - w * 0.2, y1 - h * 0.13], fill=(130, 84, 40))
    elif kind == "ballot":
        d.rectangle(box, fill=(236, 240, 246))
        d.rectangle([x0 + w * 0.25, cy - h * 0.05, x1 - w * 0.25, y1 - h * 0.1], fill=(200, 60, 60))
        d.rectangle([x0 + w * 0.32, y0 + h * 0.14, x1 - w * 0.38, cy + h * 0.05], fill=(255, 255, 255), outline=(90, 90, 90))
        d.line([x0 + w * 0.38, cy - h * 0.12, x0 + w * 0.44, cy - h * 0.02, x0 + w * 0.56, cy - h * 0.24], fill=(34, 132, 76), width=4)
    elif kind == "cinema":
        d.rectangle(box, fill=(40, 36, 52))
        d.rectangle([x0 + w * 0.2, y0 + h * 0.15, x1 - w * 0.2, y1 - h * 0.15], fill=(238, 238, 240))
        d.polygon([(cx - w * 0.08, cy - h * 0.14), (cx + w * 0.12, cy), (cx - w * 0.08, cy + h * 0.14)], fill=(178, 44, 54))
        for i in range(4):
            d.ellipse([x0 + w * (0.08 + 0.2 * i), y1 - h * 0.1, x0 + w * (0.14 + 0.2 * i), y1 - h * 0.03], fill=(220, 180, 60))
    elif kind == "tower_fire":
        d.rectangle(box, fill=(90, 96, 110))
        for i in range(2):
            bx = x0 + w * (0.22 + 0.3 * i)
            d.rectangle([bx, y0 + h * 0.18, bx + w * 0.22, y1 - h * 0.06], fill=(168, 172, 180))
            for r in range(4):
                d.rectangle([bx + w * 0.04, y0 + h * (0.26 + 0.15 * r), bx + w * 0.17, y0 + h * (0.34 + 0.15 * r)], fill=(250, 214, 120))
        d.ellipse([cx - w * 0.05, y1 - h * 0.14, cx + w * 0.05, y1 - h * 0.03], fill=(226, 84, 120))
    else:
        d.ellipse([cx - w * 0.18, cy - h * 0.3, cx + w * 0.18, cy + h * 0.3], outline=(90, 90, 90), width=3)
    d.rectangle(box, outline=(160, 168, 178))
