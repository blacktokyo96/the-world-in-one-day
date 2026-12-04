"""Page layout for the front page: masthead, figures strip, twelve
illustrated cards, briefs, the left-out strip and the colophon.

All positions are pixels. Scene coordinates are fractions of the scene
band's x, y, width and height; cx is the band's horizontal centre.
"""

import font
import data

PAGE = 1024
MARGIN = 13
INNER = 998
GUT = 9
COL = (INNER - 2 * GUT) / 3.0

PAPER = (250, 246, 238)
CARD = (255, 253, 249)
INK = (26, 30, 38)
NAVY = (22, 38, 66)
RED = (170, 40, 38)
GREY = (116, 120, 128)
RULE = (200, 195, 185)
DIM = (80, 84, 92)
CREAM = (246, 240, 228)
FRAME = (222, 216, 204)

TAG_COLOURS = {
    "CONFIRMED": (30, 86, 58),
    "OFFICIAL": (28, 58, 102),
    "REPORTED": (100, 70, 28),
    "CLAIM": (124, 56, 36),
}
TAG_DEFAULT = (68, 50, 94)


def hline(pg, x, y, w, colour, thick=1.0):
    pg.rect(x, y, w, thick, colour)


def chip(pg, x, y, text, fg, bg, cap):
    """A filled tag chip; return its width."""
    pad = 3.2
    w = font.text_width(text, cap) + 2 * pad
    pg.rect(x, y, w, cap + 2 * pad - 0.9, bg)
    pg.write_line(text, x + pad, y + pad - 0.8, cap, fg)
    return w


def masthead(pg):
    pg.rect(0, 0, PAGE, 25, NAVY)
    pg.write_line(data.MAST_L, MARGIN, 7.6, 7.8, CREAM, weight=0.09)
    pg.write_line(data.MAST_R, PAGE - MARGIN, 8.4, 5.8, (204, 196, 182),
                  align="right")
    cap = font.shrink_to_fit(data.DAY, 43, INNER - 24)
    pg.write_line(data.DAY, PAGE / 2, 27, cap, INK, weight=0.115,
                  align="center")
    pg.write_para(data.DECK, PAGE / 2, 75, 8.6, (96, 60, 56), INNER - 30, 1,
                  lh=1.15, weight=0.085, align="center")
    hline(pg, MARGIN, 99, INNER, NAVY, 2)


def figures(pg, y, h):
    pg.rect(MARGIN, y, INNER, h, NAVY)
    cell = INNER / 6.0
    for i, (num, label) in enumerate(data.FIGURES):
        cx = MARGIN + i * cell + 9
        if i > 0:
            pg.rect(MARGIN + i * cell, y + 6, 1, 40, (70, 84, 110))
        pg.write_line(num, cx, y + 5, 17, CREAM, weight=0.12)
        pg.write_para(label, cx, y + 29, 5.3, (204, 198, 186), cell - 16, 2,
                      lh=1.12, weight=0.085)


def scene(pg, kind, x, y, w, h):
    cx = x + w / 2.0
    if kind == "war":
        pg.rect(x, y, w, h, (58, 64, 78))
        for fx, fw, fh in [(0.03, 0.10, 0.34), (0.14, 0.09, 0.24),
                           (0.24, 0.11, 0.40), (0.36, 0.08, 0.28),
                           (0.62, 0.10, 0.36), (0.73, 0.09, 0.26),
                           (0.83, 0.12, 0.42)]:
            pg.rect(x + fx * w, y + h - fh * h, fw * w, fh * h, (32, 36, 48))
        for i in range(5):
            pg.disc(cx - 0.10 * w + i * 4.4, y + 0.62 * h - i * 8.2,
                    (7 + i * 3.4) * h / 66.0, (128, 126, 126))
        pg.rect(x + 0.46 * w, y + 0.34 * h, 0.05 * w, 0.66 * h, (22, 26, 36))
        pg.disc(x + 0.475 * w, y + 0.66 * h, 0.14 * h, (232, 134, 54))
    elif kind == "chart":
        pg.rect(x, y, w, h, (240, 235, 224))
        heights = [0.18, 0.24, 0.21, 0.32, 0.37, 0.46, 0.56, 0.72]
        for i, b in enumerate(heights):
            colour = RED if i >= 6 else (200, 154, 74)
            pg.rect(x + 0.08 * w + i * 0.106 * w,
                    y + h - b * h * 0.90 - 0.10 * h,
                    0.070 * w, b * h * 0.90, colour)
        pg.rect(x + 0.06 * w, y + 0.13 * h, 0.88 * w, 1.6, (152, 60, 52))
        pg.rect(x + 0.06 * w, y + 0.90 * h, 0.88 * w, 1.2, (28, 34, 48))
    elif kind == "train":
        pg.rect(x, y, w, h, (220, 228, 236))
        pg.rect(x, y + 0.72 * h, w, 0.07 * h, (172, 180, 190))
        pg.rect(x + 0.16 * w, y + 0.26 * h, 0.66 * w, 0.44 * h, NAVY)
        for i in range(5):
            pg.rect(x + 0.20 * w + i * 0.115 * w, y + 0.33 * h,
                    0.075 * w, 0.19 * h, CREAM)
        pg.rect(x + 0.16 * w, y + 0.68 * h, 0.66 * w, 0.06 * h, (46, 62, 96))
        for i in range(3):
            pg.rect(x + 0.02 * w, y + (0.36 + i * 0.11) * h, 0.11 * w, 1.8,
                    (124, 134, 144))
    elif kind == "boat":
        pg.rect(x, y, w, 0.56 * h, (206, 224, 234))
        pg.rect(x, y + 0.56 * h, w, 0.44 * h, (46, 86, 116))
        pg.disc(x + 0.82 * w, y + 0.22 * h, 0.10 * h, (240, 206, 120))
        pg.polygon([(x + 0.18 * w, y + 0.56 * h), (x + 0.80 * w, y + 0.56 * h),
                    (x + 0.70 * w, y + 0.76 * h), (x + 0.28 * w, y + 0.76 * h)],
                   (236, 238, 240))
        pg.rect(x + 0.47 * w, y + 0.36 * h, 2.6, 0.20 * h, (60, 66, 78))
        for i in range(3):
            pg.rect(x + (0.05 + i * 0.04) * w, y + (0.80 + i * 0.06) * h,
                    (0.88 - i * 0.06) * w, 1.6, (152, 192, 216))
    elif kind == "tower":
        pg.rect(x, y, w, h, (232, 226, 214))
        pg.rect(x + 0.44 * w, y + 0.10 * h, 0.15 * w, 0.80 * h, (74, 82, 96))
        for i in range(6):
            pg.rect(x + 0.47 * w, y + (0.17 + i * 0.11) * h, 0.09 * w, 1.4,
                    (212, 210, 202))
        pg.rect(x + 0.18 * w, y + 0.60 * h, 0.11 * w, 0.30 * h, (122, 126, 134))
        pg.rect(x + 0.74 * w, y + 0.50 * h, 0.14 * w, 0.40 * h, (142, 144, 150))
        pg.segment(x + 0.14 * w, y + 0.18 * h, x + 0.42 * w, y + 0.34 * h,
                   1.6, (198, 94, 62))
        pg.disc(x + 0.44 * w, y + 0.34 * h, 4.2, (230, 122, 62))
    elif kind == "senate":
        pg.rect(x, y, w, h, (240, 235, 224))
        for i in range(6):
            pg.rect(x + (0.19 + i * 0.115) * w, y + 0.34 * h, 0.058 * w,
                    0.40 * h, (236, 230, 218))
        pg.polygon([(x + 0.13 * w, y + 0.38 * h), (x + 0.50 * w, y + 0.12 * h),
                    (x + 0.87 * w, y + 0.38 * h)], (226, 218, 202))
        pg.rect(x + 0.12 * w, y + 0.34 * h, 0.76 * w, 2.2, (58, 64, 76))
        pg.rect(x + 0.12 * w, y + 0.74 * h, 0.76 * w, 2.6, (58, 64, 76))
    elif kind == "tanker":
        pg.rect(x, y, w, 0.62 * h, (216, 220, 212))
        pg.rect(x, y + 0.62 * h, w, 0.38 * h, (38, 62, 78))
        pg.polygon([(x + 0.05 * w, y + 0.62 * h), (x + 0.95 * w, y + 0.62 * h),
                    (x + 0.87 * w, y + 0.78 * h), (x + 0.13 * w, y + 0.78 * h)],
                   (178, 74, 52))
        pg.rect(x + 0.68 * w, y + 0.40 * h, 0.17 * w, 0.22 * h, (238, 240, 242))
        for i in range(3):
            pg.disc(x + (0.28 + i * 0.13) * w, y + 0.52 * h, 0.05 * h,
                    (222, 224, 226))
        pg.rect(x + 0.05 * w, y + 0.87 * h, 0.90 * w, 1.6, (96, 150, 178))
    elif kind == "church":
        pg.rect(x, y, w, h, (228, 222, 208))
        pg.rect(x + 0.30 * w, y + 0.42 * h, 0.40 * w, 0.48 * h, (234, 228, 214))
        pg.polygon([(x + 0.26 * w, y + 0.42 * h), (x + 0.50 * w, y + 0.18 * h),
                    (x + 0.74 * w, y + 0.42 * h)], (198, 176, 148))
        pg.rect(x + 0.478 * w, y + 0.04 * h, 0.045 * w, 0.16 * h, (88, 82, 74))
        pg.rect(x + 0.425 * w, y + 0.09 * h, 0.15 * w, 2.4, (88, 82, 74))
        pg.rect(x + 0.465 * w, y + 0.54 * h, 0.07 * w, 0.36 * h, (110, 92, 74))
        pg.polygon([(x + 0.08 * w, y + 0.90 * h), (x + 0.17 * w, y + 0.58 * h),
                    (x + 0.26 * w, y + 0.90 * h)], (204, 98, 56))
    elif kind == "helmet":
        pg.rect(x, y, w, h, (190, 206, 170))
        pg.disc(x + 0.5 * w, y + 0.60 * h, 0.30 * h, (74, 88, 62))
        pg.rect(x + 0.5 * w - 0.34 * h, y + 0.58 * h, 0.68 * h, 0.22 * h,
                (74, 88, 62))
        pg.rect(x + 0.32 * w, y + 0.78 * h, 0.36 * w, 0.08 * h, (46, 56, 38))
        for i in range(3):
            pg.rect(x + (0.24 + i * 0.21) * w, y + 0.30 * h, 1.8, 0.12 * h,
                    (124, 138, 108))
    elif kind == "planet":
        pg.rect(x, y, w, h, (16, 20, 34))
        pg.disc(x + 0.46 * w, y + 0.50 * h, 0.25 * h, (104, 162, 208))
        pg.disc(x + 0.39 * w, y + 0.43 * h, 0.10 * h, (148, 192, 224))
        pg.segment(x + 0.14 * w, y + 0.68 * h, x + 0.80 * w, y + 0.34 * h,
                   1.4, (188, 206, 232))
        for fx, fy, fr in [(0.10, 0.20, 1.6), (0.86, 0.18, 2.0),
                           (0.72, 0.82, 1.5), (0.26, 0.86, 1.7),
                           (0.92, 0.58, 1.3)]:
            pg.disc(x + fx * w, y + fy * h, fr, (226, 232, 244))
        pg.disc(x + 0.30 * w, y + 0.72 * h, 3.0, (240, 176, 96))
    elif kind == "hunger":
        pg.rect(x, y, w, h, (234, 220, 194))
        pg.polygon([(x + 0.22 * w, y + 0.54 * h), (x + 0.78 * w, y + 0.54 * h),
                    (x + 0.66 * w, y + 0.84 * h), (x + 0.34 * w, y + 0.84 * h)],
                   (172, 124, 76))
        pg.rect(x + 0.17 * w, y + 0.49 * h, 0.66 * w, 0.07 * h, (140, 96, 56))
        for i in range(7):
            sx = x + (0.30 + i * 0.065) * w
            pg.segment(sx, y + 0.44 * h, sx + 0.035 * w, y + 0.16 * h,
                       1.6, (152, 122, 62))
            pg.disc(sx - 0.005 * w, y + 0.16 * h, 2.7, (200, 166, 86))
    else:  # jets
        pg.rect(x, y, w, h, (198, 214, 228))
        for i in range(2):
            ox = x + (0.16 + i * 0.34) * w
            oy = y + (0.26 + i * 0.28) * h
            pg.polygon([(ox, oy), (ox + 0.28 * w, oy + 0.10 * h),
                        (ox + 0.02 * w, oy + 0.16 * h)], (52, 62, 78))
            pg.rect(ox - 0.22 * w, oy + 0.12 * h, 0.24 * w, 1.8,
                    (152, 170, 188))


def card(pg, item, x, y, w, h):
    num, kicker, headline, deck, sources, tag, kind = item
    pg.rect(x, y, w, 1, FRAME)
    pg.rect(x, y + h - 1, w, 1, FRAME)
    pg.rect(x, y, 1, h, FRAME)
    pg.rect(x + w - 1, y, 1, h, FRAME)
    pg.rect(x + 1, y + 1, w - 2, h - 2, CARD)
    scene(pg, kind, x + 1, y + 1, w - 2, 58)
    pg.rect(x + 4, y + 4, 16, 11, NAVY)
    pg.write_line(str(num), x + 12, y + 5.4, 6.6, CREAM, weight=0.09,
                  align="center")
    pg.write_line(kicker, x + 8, y + 60, 6.2, RED, weight=0.10, maxw=w - 16)
    yy = y + 69
    yy += pg.write_para(headline, x + 8, yy, 12.6, INK, w - 16, 3,
                        lh=1.34, weight=0.095)
    yy += 3.0
    pg.write_para(deck, x + 8, yy, 6.8, DIM, w - 16, 3, lh=1.36, weight=0.08)
    fy = y + h - 14
    chipw = font.text_width(tag, 4.9) + 7.0
    hline(pg, x + 8, fy - 5.0, w - 16, RULE, 1)
    pg.write_line(sources, x + 8, fy, 5.5, GREY, weight=0.085,
                  maxw=(w - 16) - chipw - 5)
    chip(pg, x + w - chipw - 6, fy - 2, tag, CREAM,
         TAG_COLOURS.get(tag, TAG_DEFAULT), 4.9)


def cards(pg):
    top = 163
    ch = (866 - 163 - 3 * 8) / 4.0
    for i, item in enumerate(data.CARDS):
        col = i % 3
        row = i // 3
        card(pg, item, MARGIN + col * (COL + GUT), top + row * (ch + 8),
             COL, ch)


def briefs(pg, y):
    header = "ALSO ON THURSDAY 3 DECEMBER"
    pg.write_line(header, MARGIN, y, 6.4, INK, weight=0.105)
    count = "%d MORE STORIES" % len(data.BRIEFS)
    pg.write_line(count, MARGIN + font.text_width(header, 6.4) + 7, y + 1.0,
                  5.0, GREY, weight=0.085)
    hline(pg, MARGIN, y + 9.4, INNER, INK, 1)
    cap = 5.4
    for _, _, line, src in data.BRIEFS:
        avail = COL - 18 - font.text_width(src, cap * 0.84) - 5
        cap = min(cap, font.shrink_to_fit(line, cap, avail))
    if cap < 4.4:
        cap = 4.4
    if len(data.BRIEFS) > 21:
        raise ValueError("too many briefs for three columns of seven")
    top = y + 13.5
    for i, (num, _, line, src) in enumerate(data.BRIEFS):
        col = i // 7
        row = i % 7
        x = MARGIN + col * (COL + GUT)
        ry = top + row * 8.6
        src_cap = cap * 0.84
        src_w = font.text_width(src, src_cap)
        pg.write_line(str(num), x, ry + 0.3, cap * 0.92, RED, weight=0.10)
        pg.write_line(src, x + COL - src_w, ry + 0.6, src_cap, GREY,
                      weight=0.08)
        pg.write_line(line, x + 13, ry, cap, INK,
                      maxw=COL - 14 - src_w - 6, weight=0.08)


def left_out(pg, y, h):
    pg.rect(MARGIN, y, INNER, h, (240, 232, 226))
    pg.rect(MARGIN, y, 3, h, RED)
    pg.write_line(data.LEFT_HEAD, MARGIN + 9, y + 4.6, 5.8, RED, weight=0.105)
    lead = font.text_width(data.LEFT_HEAD + "  ", 5.8) + 9
    pg.write_para(data.LEFT_BODY, MARGIN + 9 + lead, y + 4.4, 5.2,
                  (94, 58, 54), INNER - 20 - lead, 2, lh=1.30, weight=0.08)


def colophon(pg, y):
    pg.write_para(data.NOTE, MARGIN, y, 4.6, DIM, INNER, 1, lh=1.16,
                  weight=0.08)
    pg.write_para(data.KEY, MARGIN, y + 11.5, 4.3, GREY, INNER, 1, lh=1.16,
                  weight=0.08)


def draw_page(pg):
    pg.limit = PAGE - MARGIN
    masthead(pg)
    figures(pg, 103, 52)
    cards(pg)
    briefs(pg, 874)
    left_out(pg, 954, 34)
    colophon(pg, 998)
