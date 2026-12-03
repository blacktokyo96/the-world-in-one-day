"""Front-page layout: masthead, numbers strip, day timeline, 12 illustrated
cards, 20 one-line briefs and the date-exclusion strip.
"""

import data
import font

W = 1024
H = 1024
M = 14
CW = W - 2 * M            # 996
GUT = 8.0
COL = (CW - 2 * GUT) / 3.0

PAPER = (250, 246, 238)
CARD = (255, 253, 249)
INK = (26, 30, 38)
NAVY = (22, 38, 66)
RED = (170, 40, 38)
GREY = (118, 122, 130)
RULE = (198, 193, 183)
DIM = (86, 90, 98)
CREAM = (246, 240, 228)


def hline(cv, x, y, w, color=RULE, h=1):
    cv.rect(x, y, w, h, color)


def chip(cv, x, y, label, fg, bg, cap=4.4, pad=3.2):
    w = font.width(label, cap) + 2 * pad
    cv.rect(x, y, w, cap + 2 * pad - 0.8, bg)
    cv.text(label, x + pad, y + pad - 0.6, cap, fg)
    return w


def tag_color(tag):
    if tag == "CONFIRMED":
        return (34, 88, 62)
    if tag == "OFFICIAL":
        return (32, 62, 104)
    if tag == "REPORTED":
        return (104, 74, 32)
    if tag == "CLAIM":
        return (128, 60, 40)
    return (72, 54, 96)


# --------------------------------------------------------------- motifs
def motif(cv, kind, x, y, w, h):
    """A small flat scene drawn into one card's band."""
    cx = x + w / 2.0
    if kind == "war":
        cv.rect(x, y, w, h, (58, 64, 78))
        for bx, bw, bh in [(0.03, 0.10, 0.34), (0.14, 0.09, 0.24),
                           (0.24, 0.11, 0.40), (0.36, 0.08, 0.28),
                           (0.62, 0.10, 0.36), (0.73, 0.09, 0.26),
                           (0.83, 0.12, 0.42)]:
            cv.rect(x + bx * w, y + h - bh * h, bw * w, bh * h, (32, 36, 48))
        for i in range(5):
            r = (7 + i * 3.4) * h / 54.0
            cv.disc(cx - w * 0.10 + i * 3.4, y + h * 0.62 - i * 6.4, r, (128, 126, 126))
        cv.rect(x + w * 0.46, y + h * 0.34, w * 0.05, h * 0.66, (22, 26, 36))
        cv.disc(x + w * 0.475, y + h * 0.66, h * 0.14, (232, 134, 54))
    elif kind == "chart":
        cv.rect(x, y, w, h, (240, 235, 224))
        bars = [0.18, 0.24, 0.21, 0.32, 0.37, 0.46, 0.56, 0.72]
        for i, b in enumerate(bars):
            bx = x + w * 0.08 + i * w * 0.106
            cv.rect(bx, y + h - b * h * 0.90 - h * 0.10, w * 0.070, b * h * 0.90,
                    RED if i >= 6 else (200, 154, 74))
        cv.rect(x + w * 0.06, y + h * 0.13, w * 0.88, 1.4, (152, 60, 52))
        cv.rect(x + w * 0.06, y + h * 0.90, w * 0.88, 1.0, (28, 34, 48))
    elif kind == "train":
        cv.rect(x, y, w, h, (220, 228, 236))
        cv.rect(x, y + h * 0.72, w, h * 0.07, (172, 180, 190))
        cv.rect(x + w * 0.16, y + h * 0.26, w * 0.66, h * 0.44, NAVY)
        for i in range(5):
            cv.rect(x + w * 0.20 + i * w * 0.115, y + h * 0.33, w * 0.075, h * 0.19, CREAM)
        cv.rect(x + w * 0.16, y + h * 0.68, w * 0.66, h * 0.06, (46, 62, 96))
        for i in range(3):
            cv.rect(x + w * 0.02, y + h * (0.36 + i * 0.11), w * 0.11, 1.6, (124, 134, 144))
    elif kind == "boat":
        cv.rect(x, y, w, h * 0.56, (206, 224, 234))
        cv.rect(x, y + h * 0.56, w, h * 0.44, (46, 86, 116))
        cv.disc(x + w * 0.82, y + h * 0.22, h * 0.10, (240, 206, 120))
        cv.poly([(x + w * 0.18, y + h * 0.56), (x + w * 0.80, y + h * 0.56),
                 (x + w * 0.70, y + h * 0.76), (x + w * 0.28, y + h * 0.76)],
                (236, 238, 240))
        cv.rect(x + w * 0.47, y + h * 0.36, 2.4, h * 0.20, (60, 66, 78))
        for i in range(3):
            cv.rect(x + w * (0.05 + i * 0.04), y + h * (0.80 + i * 0.06),
                    w * (0.88 - i * 0.06), 1.4, (152, 192, 216))
    elif kind == "tower":
        cv.rect(x, y, w, h, (232, 226, 214))
        cv.rect(x + w * 0.44, y + h * 0.10, w * 0.15, h * 0.80, (74, 82, 96))
        for i in range(6):
            cv.rect(x + w * 0.47, y + h * (0.17 + i * 0.11), w * 0.09, 1.2, (212, 210, 202))
        cv.rect(x + w * 0.18, y + h * 0.60, w * 0.11, h * 0.30, (122, 126, 134))
        cv.rect(x + w * 0.74, y + h * 0.50, w * 0.14, h * 0.40, (142, 144, 150))
        cv.seg(x + w * 0.14, y + h * 0.18, x + w * 0.42, y + h * 0.34, 1.3, (198, 94, 62))
        cv.disc(x + w * 0.44, y + h * 0.34, 3.6, (230, 122, 62))
    elif kind == "senate":
        cv.rect(x, y, w, h, (240, 235, 224))
        for i in range(6):
            cv.rect(x + w * (0.19 + i * 0.115), y + h * 0.34, w * 0.058, h * 0.40,
                    (236, 230, 218))
        cv.poly([(x + w * 0.13, y + h * 0.38), (x + w * 0.50, y + h * 0.12),
                 (x + w * 0.87, y + h * 0.38)], (226, 218, 202))
        cv.rect(x + w * 0.12, y + h * 0.34, w * 0.76, 2.0, (58, 64, 76))
        cv.rect(x + w * 0.12, y + h * 0.74, w * 0.76, 2.4, (58, 64, 76))
    elif kind == "tanker":
        cv.rect(x, y, w, h * 0.62, (216, 220, 212))
        cv.rect(x, y + h * 0.62, w, h * 0.38, (38, 62, 78))
        cv.poly([(x + w * 0.05, y + h * 0.62), (x + w * 0.95, y + h * 0.62),
                 (x + w * 0.87, y + h * 0.78), (x + w * 0.13, y + h * 0.78)],
                (178, 74, 52))
        cv.rect(x + w * 0.68, y + h * 0.40, w * 0.17, h * 0.22, (238, 240, 242))
        for i in range(3):
            cv.disc(x + w * (0.28 + i * 0.13), y + h * 0.52, h * 0.05, (222, 224, 226))
        cv.rect(x + w * 0.05, y + h * 0.87, w * 0.90, 1.4, (96, 150, 178))
    elif kind == "church":
        cv.rect(x, y, w, h, (228, 222, 208))
        cv.rect(x + w * 0.30, y + h * 0.42, w * 0.40, h * 0.48, (234, 228, 214))
        cv.poly([(x + w * 0.26, y + h * 0.42), (x + w * 0.50, y + h * 0.18),
                 (x + w * 0.74, y + h * 0.42)], (198, 176, 148))
        cv.rect(x + w * 0.478, y + h * 0.04, w * 0.045, h * 0.16, (88, 82, 74))
        cv.rect(x + w * 0.425, y + h * 0.09, w * 0.15, 2.2, (88, 82, 74))
        cv.rect(x + w * 0.465, y + h * 0.54, w * 0.07, h * 0.36, (110, 92, 74))
        cv.poly([(x + w * 0.08, y + h * 0.90), (x + w * 0.17, y + h * 0.58),
                 (x + w * 0.26, y + h * 0.90)], (204, 98, 56))
    elif kind == "helmet":
        cv.rect(x, y, w, h, (190, 206, 170))
        cv.disc(x + w * 0.5, y + h * 0.60, h * 0.30, (74, 88, 62))
        cv.rect(x + w * 0.5 - h * 0.34, y + h * 0.58, h * 0.68, h * 0.22, (74, 88, 62))
        cv.rect(x + w * 0.32, y + h * 0.78, w * 0.36, h * 0.08, (46, 56, 38))
        for i in range(3):
            cv.rect(x + w * (0.24 + i * 0.21), y + h * 0.30, 1.6, h * 0.12, (124, 138, 108))
    elif kind == "planet":
        cv.rect(x, y, w, h, (16, 20, 34))
        cv.disc(x + w * 0.46, y + h * 0.50, h * 0.25, (104, 162, 208))
        cv.disc(x + w * 0.39, y + h * 0.43, h * 0.10, (148, 192, 224))
        cv.seg(x + w * 0.14, y + h * 0.68, x + w * 0.80, y + h * 0.34, 1.2, (188, 206, 232))
        for sx, sy, sr in [(0.10, 0.20, 1.3), (0.86, 0.18, 1.6), (0.72, 0.82, 1.2),
                           (0.26, 0.86, 1.4), (0.92, 0.58, 1.1)]:
            cv.disc(x + sx * w, y + sy * h, sr, (226, 232, 244))
        cv.disc(x + w * 0.30, y + h * 0.72, 2.6, (240, 176, 96))
    elif kind == "hunger":
        cv.rect(x, y, w, h, (234, 220, 194))
        cv.poly([(x + w * 0.22, y + h * 0.54), (x + w * 0.78, y + h * 0.54),
                 (x + w * 0.66, y + h * 0.84), (x + w * 0.34, y + h * 0.84)],
                (172, 124, 76))
        cv.rect(x + w * 0.17, y + h * 0.49, w * 0.66, h * 0.07, (140, 96, 56))
        for i in range(7):
            sx = x + w * (0.30 + i * 0.065)
            cv.seg(sx, y + h * 0.44, sx + w * 0.035, y + h * 0.16, 1.3, (152, 122, 62))
            cv.disc(sx - w * 0.005, y + h * 0.16, 2.3, (200, 166, 86))
    else:  # jets
        cv.rect(x, y, w, h, (198, 214, 228))
        for i in range(2):
            ox = x + w * (0.16 + i * 0.34)
            oy = y + h * (0.26 + i * 0.28)
            cv.poly([(ox, oy), (ox + w * 0.28, oy + h * 0.10),
                     (ox + w * 0.02, oy + h * 0.16)], (52, 62, 78))
            cv.rect(ox - w * 0.22, oy + h * 0.12, w * 0.24, 1.5, (152, 170, 188))


# --------------------------------------------------------------- blocks
def masthead(cv):
    cv.rect(0, 0, W, 26, NAVY)
    cv.text(data.MASTHEAD_L, M, 8, 7.4, CREAM, weight=0.09)
    cv.text(data.MASTHEAD_R, W - M, 8.6, 5.4, (208, 200, 186), align="right")
    cv.text(data.DATE, W / 2.0, 30, font.fit(data.DATE, 46, CW - 20), INK,
            weight=0.10, align="center")
    cv.block(data.DECK, W / 2.0, 80, 8.6, (98, 62, 58), CW - 40, 2, lh=1.15,
             weight=0.075, align="center")
    hline(cv, M, 106, CW, NAVY, 2)
    hline(cv, M, 110, CW, NAVY, 1)


def numbers(cv, y, h=44):
    cv.rect(M, y, CW, h, NAVY)
    cw = CW / 6.0
    for i, (num, label) in enumerate(data.NUMBERS):
        x = M + i * cw + 8
        if i:
            cv.rect(M + i * cw, y + 6, 1, h - 12, (74, 88, 114))
        cv.text(num, x, y + 4, 15, CREAM, weight=0.11)
        cv.block(label, x, y + 24, 4.1, (208, 202, 190), cw - 14, 2, lh=1.12, weight=0.07)


def timeline(cv, y):
    cw = CW / 6.0
    for i, (t, place, line) in enumerate(data.TIMELINE):
        x = M + i * cw + 7
        if i:
            cv.rect(M + i * cw - 4, y, 1, 26, RULE)
        cv.text(t + " \u00b7 " + place, x, y, 4.9, RED, weight=0.085, maxw=cw - 15)
        cv.block(line, x, y + 6.8, 4.7, INK, cw - 16, 2, lh=1.14, weight=0.07)


def card(cv, x, y, w, h, item):
    num, kicker, headline, deck, source, tag, kind = item
    cv.rect(x, y, w, h, (224, 218, 206))
    cv.rect(x + 1, y + 1, w - 2, h - 2, CARD)
    motif(cv, kind, x + 1, y + 1, w - 2, 62)
    cv.rect(x + 4, y + 4, 14, 10.4, NAVY)
    cv.text(str(num), x + 11, y + 5.2, 6.0, CREAM, align="center", weight=0.09)

    tx = x + 8
    tw = w - 16
    yy = y + 68
    cv.text(kicker, tx, yy, 6.0, RED, weight=0.09, maxw=tw)
    yy += 9.2
    yy += cv.block(headline, tx, yy, 12.0, INK, tw, 3, lh=1.15, weight=0.095) + 2.2
    yy += cv.block(deck, tx, yy, 6.0, DIM, tw, 3, lh=1.19, weight=0.07) + 3.0
    hline(cv, tx, yy, tw, RULE, 1)
    yy += 3.8
    chip_w = font.width(tag, 4.4) + 6.8
    cv.text(source, tx, yy, 4.9, GREY, maxw=tw - chip_w - 5, weight=0.075)
    chip(cv, x + w - chip_w - 6, yy - 1.8, tag, CREAM, tag_color(tag), cap=4.4)


def brief_cap():
    """One size for every brief line, so the columns stay even."""
    cap = 4.7
    for _num, _region, line, src in data.BRIEFS:
        avail = COL - 16 - font.width(src, cap * 0.86) - 4
        cap = min(cap, font.fit(line, cap, avail))
        if cap < 4.0:
            return 4.0
    return cap


def briefs(cv, y):
    head = "ALSO ON THURSDAY 3 DECEMBER"
    cv.text(head, M, y, 6.4, INK, weight=0.095)
    cv.text(str(len(data.BRIEFS)) + " MORE STORIES",
            M + font.width(head, 6.4) + 7, y + 0.9, 4.7, GREY)
    hline(cv, M, y + 9.0, CW, INK, 1)

    cap = brief_cap()
    rows = 7
    step = 6.3
    top = y + 13.0
    for i, (num, _region, line, src) in enumerate(data.BRIEFS):
        c = i // rows
        r = i % rows
        x = M + c * (COL + GUT) + 1
        ry = top + r * step
        cv.text(str(num), x, ry, cap * 0.97, RED, weight=0.09)
        cv.text(src, x + COL - 2, ry, cap * 0.86, GREY, align="right", weight=0.07)
        inner = COL - 16 - font.width(src, cap * 0.86) - 4
        cv.text(line, x + 13, ry, cap, INK, maxw=inner, weight=0.07)


def excluded(cv, y):
    cv.rect(M, y, CW, 22, (240, 232, 226))
    cv.rect(M, y, 2.4, 22, RED)
    cv.text(data.EXCLUDED_HEAD, M + 7, y + 3.8, 4.9, RED, weight=0.095)
    lead = font.width(data.EXCLUDED_HEAD + " ", 4.9) + 5
    cv.block(data.EXCLUDED, M + 7 + lead, y + 3.6, 4.5, (98, 62, 58),
             CW - 14 - lead, 2, lh=1.16, weight=0.07)


def footer(cv, y):
    cv.block(data.NOTE, M, y, 4.4, DIM, CW, 1, lh=1.16, weight=0.07)
    cv.block(data.LEGEND, M, y + 11, 4.1, GREY, CW, 1, lh=1.16, weight=0.07)


def render(cv):
    masthead(cv)
    numbers(cv, 116)
    timeline(cv, 168)
    hline(cv, M, 200, CW, RULE, 1)

    top, bottom, rows, gap = 206.0, 906.0, 4, 8.0
    ch = (bottom - top - (rows - 1) * gap) / float(rows)
    for i, item in enumerate(data.CARDS):
        card(cv, M + (i % 3) * (COL + GUT), top + (i // 3) * (ch + gap), COL, ch, item)

    briefs(cv, 911)
    excluded(cv, 966)
    footer(cv, 992)
