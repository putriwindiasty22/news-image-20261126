#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Pure PIL drawing: no external images, no photos, no copied artwork.
Every panel is drawn from shapes and text in this file. All pictorial
drawings are confined to the box passed to them.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (20, 20, 20)
RED = (178, 34, 34)
BLUE = (24, 62, 120)
TEAL = (14, 90, 90)
RULE = (120, 110, 95)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, lines, fnt, fill=INK, leading=None):
    x, y = xy
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def headline(draw, x, y, w, title, body, title_size=25, body_size=18):
    tf = font(FONT_BOLD, title_size)
    bf = font(FONT_REG, body_size)
    lines = wrap(draw, title, tf, w)
    y = text_block(draw, (x, y), lines, tf, leading=title_size + 5)
    blines = wrap(draw, body, bf, w)
    y = text_block(draw, (x, y + 4), blines, bf, leading=body_size + 5)
    return y


# ---------------- pictorial panels (all inside `box`) ----------------

def draw_tariffs(d, box):
    """Cargo ship with containers; box ~972x130."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(214, 231, 240))
    d.ellipse([x1 - 84, y0 + 8, x1 - 36, y0 + 56], fill=(250, 200, 80))
    # sea
    d.rectangle([x0, y1 - 34, x1, y1], fill=(52, 110, 160))
    # containers: two rows above the hull
    cols = [(200, 60, 50), (40, 110, 160), (220, 160, 40), (60, 140, 90)]
    cw, chh = 92, 26
    start_x = x0 + 60
    for r in range(2):
        for c in range(7):
            col = cols[(r + c) % 4]
            cx = start_x + c * (cw + 4)
            top = y1 - 34 - (r + 1) * (chh + 3)
            d.rectangle([cx, top, cx + cw, top + chh], fill=col,
                        outline=(255, 255, 255), width=2)
    # hull
    d.polygon([(x0 + 30, y1 - 34), (x1 - 30, y1 - 34), (x1 - 70, y1 - 4),
               (x0 + 70, y1 - 4)], fill=(150, 40, 30))
    d.text((x0 + 380, y1 - 30), "TRADE", font=font(FONT_BOLD, 20),
           fill=(255, 255, 255))
    # crane on the right
    d.line([x1 - 150, y0 + 8, x1 - 150, y1 - 34], fill=(60, 60, 60), width=6)
    d.line([x1 - 210, y0 + 8, x1 - 90, y0 + 8], fill=(60, 60, 60), width=6)
    # tariff sign, top right, inside the box
    d.rectangle([x1 - 210, y0 + 52, x1 - 120, y0 + 92], fill=(255, 255, 255),
                outline=RED, width=3)
    d.text((x1 - 202, y0 + 56), "+25%", font=font(FONT_BOLD, 28), fill=RED)


def draw_cairo(d, box):
    """Overturned fuel tanker with flames; box ~478x110."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(245, 220, 180))
    # label pill, top left
    d.rounded_rectangle([x0 + 10, y0 + 8, x0 + 210, y0 + 36], radius=12,
                        fill=(255, 255, 255), outline=(120, 30, 30), width=2)
    d.text((x0 + 20, y0 + 11), "CAIRO RING ROAD", font=font(FONT_BOLD, 18),
           fill=(120, 30, 30))
    # road
    d.rectangle([x0, y1 - 26, x1, y1], fill=(90, 90, 90))
    d.line([x0, y1 - 13, x1, y1 - 13], fill=(255, 255, 255), width=3)
    # tanker on its side
    d.rounded_rectangle([x0 + 30, y1 - 62, x0 + 250, y1 - 26], radius=16,
                        fill=(200, 200, 200), outline=(70, 70, 70), width=3)
    d.ellipse([x0 + 256, y1 - 52, x0 + 284, y1 - 26], fill=(40, 40, 40))
    d.ellipse([x0 + 180, y1 - 52, x0 + 208, y1 - 26], fill=(40, 40, 40))
    d.text((x0 + 90, y1 - 56), "FUEL", font=font(FONT_BOLD, 20), fill=(120, 30, 30))
    # flames above the tanker, inside the box
    for (fx, fw, fh, col) in [(x0 + 300, 46, 44, (255, 140, 0)),
                              (x0 + 340, 60, 58, (255, 90, 0)),
                              (x0 + 392, 44, 40, (255, 180, 40))]:
        top = y1 - 26 - fh
        d.polygon([(fx, y1 - 26), (fx + fw * 0.3, top + fh * 0.45),
                   (fx + fw * 0.5, top), (fx + fw * 0.7, top + fh * 0.45),
                   (fx + fw, y1 - 26), (fx + fw * 0.5, y1 - 26 - fh * 0.25)],
                  fill=col)
    # smoke puffs, top right
    for (sx, sy, sr) in [(x0 + 400, y0 + 22, 16), (x0 + 430, y0 + 34, 12)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(110, 110, 110))


def draw_eu(d, box):
    """EU circle of stars over a summit table; box ~478x110."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(24, 62, 120))
    d.text((x0 + 14, y0 + 8), "BRUSSELS SUMMIT", font=font(FONT_BOLD, 20),
           fill=(255, 255, 255))
    cx, cy = (x0 + x1) // 2, y0 + 54
    r = 24
    for i in range(12):
        a = math.radians(i * 30 - 90)
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 7), (sx + 2.2, sy - 2.2), (sx + 7, sy - 2),
                   (sx + 3.5, sy + 2), (sx + 4.5, sy + 7), (sx, sy + 4),
                   (sx - 4.5, sy + 7), (sx - 3.5, sy + 2), (sx - 7, sy - 2),
                   (sx - 2.2, sy - 2.2)], fill=(255, 210, 0))
    # summit table with four seated figures
    d.rectangle([x0 + 30, y1 - 22, x1 - 30, y1 - 8], fill=(120, 80, 40))
    for fx in (x0 + 70, x0 + 190, x1 - 190, x1 - 70):
        d.rectangle([fx - 12, y1 - 44, fx + 12, y1 - 22], fill=(200, 200, 200))
        d.ellipse([fx - 13, y1 - 62, fx + 13, y1 - 38], fill=(232, 190, 150))


def draw_kim(d, box):
    """Missile launch with warning triangle; box ~478x110."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(30, 34, 48))
    for (sx, sy) in [(x0 + 40, y0 + 24), (x0 + 120, y0 + 48), (x1 - 60, y0 + 30),
                      (x0 + 200, y0 + 18)]:
        d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 255, 255))
    # ground
    d.rectangle([x0, y1 - 22, x1, y1], fill=(60, 70, 60))
    # missile, right of the PYONGYANG label
    mx = (x0 + x1) // 2 - 20
    d.polygon([(mx + 21, y0 + 6), (mx + 40, y0 + 26), (mx + 2, y0 + 26)],
              fill=(200, 40, 40))
    d.rectangle([mx + 2, y0 + 26, mx + 40, y1 - 40], fill=(220, 220, 220),
                outline=(120, 120, 120), width=2)
    d.text((mx + 6, y0 + 44), "KN-23", font=font(FONT_BOLD, 10), fill=(30, 34, 48))
    d.rectangle([mx - 8, y1 - 52, mx + 2, y1 - 40], fill=(200, 40, 40))
    d.rectangle([mx + 40, y1 - 52, mx + 50, y1 - 40], fill=(200, 40, 40))
    # flame
    d.polygon([(mx + 7, y1 - 40), (mx + 21, y1 - 22), (mx + 35, y1 - 40)],
              fill=(255, 160, 0))
    # warning triangle, top right
    tx, ty = x1 - 96, y0 + 10
    d.polygon([(tx, ty + 56), (tx + 32, ty), (tx + 64, ty + 56)], fill=(255, 210, 0),
              outline=(0, 0, 0), width=3)
    d.text((tx + 26, ty + 18), "!", font=font(FONT_BOLD, 28), fill=(0, 0, 0))
    d.text((x0 + 14, y0 + 8), "PYONGYANG", font=font(FONT_BOLD, 20),
           fill=(255, 255, 255))


def draw_solomon(d, box):
    """Two flags over the Pacific; box ~478x110."""
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(150, 205, 235))
    d.ellipse([x1 - 74, y0 + 8, x1 - 30, y0 + 52], fill=(250, 200, 80))
    # sea
    d.rectangle([x0, y1 - 30, x1, y1], fill=(40, 120, 180))
    # island + palm, left
    d.polygon([(x0 + 16, y1 - 30), (x0 + 130, y1 - 30), (x0 + 73, y1 - 62)],
              fill=(90, 160, 90))
    d.line([x0 + 73, y1 - 30, x0 + 73, y1 - 78], fill=(110, 80, 40), width=5)
    for ang in (-50, -20, 10, 40):
        a = math.radians(ang - 90)
        d.line([x0 + 73, y1 - 78, x0 + 73 + 34 * math.cos(a),
                y1 - 78 + 34 * math.sin(a)], fill=(30, 130, 60), width=4)
    # flag poles and flags, right half
    fw, fh = 84, 44
    f1x, f2x = x0 + 200, x0 + 310
    d.line([f1x, y0 + 12, f1x, y1 - 30], fill=(60, 60, 60), width=4)
    d.line([f2x, y0 + 12, f2x, y1 - 30], fill=(60, 60, 60), width=4)
    # Solomon Islands flag
    d.rectangle([f1x, y0 + 12, f1x + fw, y0 + 12 + fh], fill=(0, 90, 160))
    d.polygon([(f1x, y0 + 12 + fh), (f1x + fw, y0 + 12), (f1x + fw, y0 + 12 + fh)],
              fill=(0, 140, 70))
    for (sx, sy) in [(f1x + 22, y0 + 26), (f1x + 40, y0 + 36), (f1x + 18, y0 + 40)]:
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 255, 255))
    # Australian flag
    d.rectangle([f2x, y0 + 12, f2x + fw, y0 + 12 + fh], fill=(0, 40, 120))
    d.rectangle([f2x, y0 + 12, f2x + 40, y0 + 34], fill=(200, 30, 30))
    d.line([f2x, y0 + 12, f2x + 40, y0 + 34], fill=(255, 255, 255), width=3)
    d.line([f2x + 40, y0 + 12, f2x, y0 + 34], fill=(255, 255, 255), width=3)
    for (sx, sy) in [(f2x + 60, y0 + 26), (f2x + 52, y0 + 44), (f2x + 70, y0 + 46)]:
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 255, 255))
    d.text((x0 + 150, y1 - 26), "SIGNED IN CANBERRA",
           font=font(FONT_BOLD, 16), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 128], fill=INK)
    d.text((32, 14), "THE WORLD IN ONE DAY", font=font(FONT_BOLD, 58),
           fill=(255, 255, 255))
    d.text((32, 84), "THURSDAY  •  WORLD NEWS IN ONE IMAGE",
           font=font(FONT_BOLD, 24), fill=(255, 210, 0))
    d.text((W - 32, 84), "26 NOVEMBER 2026", font=font(FONT_BOLD, 30),
           fill=(255, 255, 255), anchor="ra")
    d.rectangle([0, 128, W, 168], fill=RED)
    d.text((W // 2, 134), "26 NOVEMBER 2026", font=font(FONT_BOLD, 30),
           fill=(255, 255, 255), anchor="ma")

    M = 24   # margin
    G = 16   # gutter
    col_w = (W - 2 * M - G) // 2

    # ---- lead story: tariffs (full width), 184-424 ----
    ly0, ly1 = 184, 424
    d.rectangle([M, ly0, W - M, ly1], fill=(255, 255, 255), outline=RULE, width=2)
    d.rectangle([M, ly0, W - M, ly0 + 6], fill=RED)
    draw_tariffs(d, [M + 2, ly0 + 8, W - M - 2, ly0 + 138])
    headline(d, M + 16, ly0 + 146, W - 2 * M - 32,
             "US proposes new tariffs on 14 trading partners",
             "Washington targets excess factory capacity; China, the EU, Japan and "
             "others push back as markets brace for a trade fight.",
             title_size=30, body_size=20)

    # ---- row 2: 436-666 ----
    ry0, ry1 = 436, 666
    d.rectangle([M, ry0, M + col_w, ry1], fill=(255, 255, 255), outline=RULE, width=2)
    d.rectangle([M, ry0, M + col_w, ry0 + 6], fill=(120, 30, 30))
    draw_cairo(d, [M + 2, ry0 + 8, M + col_w - 2, ry0 + 118])
    headline(d, M + 14, ry0 + 122, col_w - 28,
             "Fuel tanker crash kills at least 31 near Cairo",
             "A tanker overturned and caught fire on the Ring Road in Giza; "
             "21 more were hurt.",
             title_size=24, body_size=17)
    d.rectangle([M + col_w + G, ry0, W - M, ry1], fill=(255, 255, 255),
                outline=RULE, width=2)
    d.rectangle([M + col_w + G, ry0, W - M, ry0 + 6], fill=BLUE)
    draw_eu(d, [M + col_w + G + 2, ry0 + 8, W - M - 2, ry0 + 118])
    headline(d, M + col_w + G + 14, ry0 + 122, col_w - 28,
             "EU leaders clash over Ukraine loan and budget",
             "In Brussels, leaders split over a big new loan for Ukraine "
             "and the bloc's 2028-2034 budget.",
             title_size=24, body_size=17)

    # ---- row 3: 678-908 ----
    ry0, ry1 = 678, 908
    d.rectangle([M, ry0, M + col_w, ry1], fill=(255, 255, 255), outline=RULE, width=2)
    d.rectangle([M, ry0, M + col_w, ry0 + 6], fill=(30, 34, 48))
    draw_kim(d, [M + 2, ry0 + 8, M + col_w - 2, ry0 + 118])
    headline(d, M + 14, ry0 + 122, col_w - 28,
             "Kim orders wider deployment of tactical nuclear arms",
             "North Korea's leader says nuclear weapons should spread "
             "across more domains, state media report.",
             title_size=24, body_size=17)
    d.rectangle([M + col_w + G, ry0, W - M, ry1], fill=(255, 255, 255),
                outline=RULE, width=2)
    d.rectangle([M + col_w + G, ry0, W - M, ry0 + 6], fill=TEAL)
    draw_solomon(d, [M + col_w + G + 2, ry0 + 8, W - M - 2, ry0 + 118])
    headline(d, M + col_w + G + 14, ry0 + 122, col_w - 28,
             "Solomon Islands signs security treaty with Australia",
             "Canberra becomes the Pacific nation's main security partner; "
             "the treaty rules out foreign bases.",
             title_size=24, body_size=17)

    # ---- bottom strip: SpaceX + footer, 920-1000 ----
    by0, by1 = 920, 1000
    d.rectangle([M, by0, W - M, by1], fill=(12, 16, 40))
    d.text((M + 16, by0 + 8),
           "SPACE:  FCC clears SpaceX to launch 1,000,000 satellites",
           font=font(FONT_BOLD, 20), fill=(255, 255, 255))
    d.text((M + 16, by0 + 34),
           "for AI data centres in orbit  •  Also: Macy's Thanksgiving parade "
           "postponed by storms",
           font=font(FONT_REG, 17), fill=(200, 200, 200))
    d.text((M + 16, by0 + 58),
           "Sources: Reuters, AP, KCNA, NPR  •  26 November 2026",
           font=font(FONT_REG, 15), fill=(160, 160, 160))

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
