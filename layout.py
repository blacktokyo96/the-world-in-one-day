"""Front-page layout: masthead, numbers strip, twelve illustrated cards, the
brief list and the date-exclusion strip.  Every block has a fixed budget of
pixels so nothing can collide.
"""

import data
import font

W = 1024
H = 1024
M = 13
CW = W - 2 * M            # 998
GUT = 9.0
COL = (CW - 2 * GUT) / 3.0

PAPER = (250, 246, 238)
CARD = (255, 253, 249)
INK = (26, 30, 38)
NAVY = (22, 38, 66)
RED = (170, 40, 38)
GREY = (116, 120, 128)
RULE = (200, 195, 185)
DIM = (80, 84, 92)
CREAM = (246, 240, 228)


def hline(cv, x, y, w, color=RULE, h=1):
    cv.rect(x, y, w, h, color)


def chip(cv, x, y, label, fg, bg, cap, pad=3.2):
    w = font.width(label, cap) + 2 * pad
    cv.rect(x, y, w, cap + 2 * pad - 0.9, bg)
    cv.text(label, x + pad, y + pad - 0.8, cap, fg)
    return w


def tag_color(tag):
    if tag == "CONFIRMED":
        return (30, 86, 58)
    if tag == "OFFICIAL":
        return (28, 58, 102)
    if tag == "REPORTED":
        return (100, 70, 28)
    if tag == "CLAIM":
        return (124, 56, 36)
    return (68, 50, 94)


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
            r = (7 + i * 3.4) * h / 66.0
            cv.disc(cx - w * 0.10 + i * 4.4, y + h * 0.62 - i * 8.2, r, (128, 126, 126))
        cv.rect(x + w * 0.46, y + h * 0.34, w * 0.05, h * 0.66, (22, 26, 36))
        cv.disc(x + w * 0.475, y + h * 0.66, h * 0.14, (232, 134, 54))
    elif kind == "chart":
        cv.rect(x, y, w, h, (240, 235, 224))
        for i, b in enumerate([0.18, 0.24, 0.21, 0.32, 0.37, 0.46, 0.56, 0.72]):
            cv.rect(x + w * 0.08 + i * w * 0.106, y + h - b * h * 0.90 - h * 0.10,
                    w * 0.070, b * h * 0.90, RED if i >= 6 else (200, 154, 74))
        cv.rect(x + w * 0.06, y + h * 0.13, w * 0.88, 1.6, (152, 60, 52))
        cv.rect(x + w * 0.06, y + h * 0.90, w * 0.88, 1.2, (28, 34, 48))
    elif kind == "train":
        cv.rect(x, y, w, h, (220, 228, 236))
        cv.rect(x, y + h * 0.72, w, h * 0.07, (172, 180, 190))
        cv.rect(x + w * 0.16, y + h * 0.26, w * 0.66, h * 0.44, NAVY)
        for i in range(5):
            cv.rect(x + w * 0.20 + i * w * 0.115, y + h * 0.33, w * 0.075, h * 0.19, CREAM)
        cv.rect(x + w * 0.16, y + h * 0.68, w * 0.66, h * 0.06, (46, 62, 96))
        for i in range(3):
            cv.rect(x + w * 0.02, y + h * (0.36 + i * 0.11), w * 0.11, 1.8, (124, 134, 144))
    elif kind == "boat":
        cv.rect(x, y, w, h * 0.56, (206, 224, 234))
        cv.rect(x, y + h * 0.56, w, h * 0.44, (46, 86, 116))
        cv.disc(x + w * 0.82, y + h * 0.22, h * 0.10, (240, 206, 120))
        cv.poly([(x + w * 0.18, y + h * 0.56), (x + w * 0.80, y + h * 0.56),
                 (x + w * 0.70, y + h * 0.76), (x + w * 0.28, y + h * 0.76)],
                (236, 238, 240))
        cv.rect(x + w * 0.47, y + h * 0.36, 2.6, h * 0.20, (60, 66, 78))
        for i in range(3):
            cv.rect(x + w * (0.05 + i * 0.04), y + h * (0.80 + i * 0.06),
                    w * (0.88 - i * 0.06), 1.6, (152, 192, 216))
    elif kind == "tower":
        cv.rect(x, y, w, h, (232, 226, 214))
        cv.rect(x + w * 0.44, y + h * 0.10, w * 0.15, h * 0.80, (74, 82, 96))
        for i in range(6):
            cv.rect(x + w * 0.47, y + h * (0.17 + i * 0.11), w * 0.09, 1.4, (212, 210, 202))
        cv.rect(x + w * 0.18, y + h * 0.60, w * 0.11, h * 0.30, (122, 126, 134))
        cv.rect(x + w * 0.74, y + h * 0.50, w * 0.14, h * 0.40, (142, 144, 150))
        cv.seg(x + w * 0.14, y + h * 0.18, x + w * 0.42, y + h * 0.34, 1.6, (198, 94, 62))
        cv.disc(x + w * 0.44, y + h * 0.34, 4.2, (230, 122, 62))
    elif kind == "senate":
        cv.rect(x, y, w, h, (240, 235, 224))
        for i in range(6):
            cv.rect(x + w * (0.19 + i * 0.115), y + h * 0.34, w * 0.058, h * 0.40,
                    (236, 230, 218))
        cv.poly([(x + w * 0.13, y + h * 0.38), (x + w * 0.50, y + h * 0.12),
                 (x + w * 0.87, y + h * 0.38)], (226, 218, 202))
        cv.rect(x + w * 0.12, y + h * 0.34, w * 0.76, 2.2, (58, 64, 76))
        cv.rect(x + w * 0.12, y + h * 0.74, w * 0.76, 2.6, (58, 64, 76))
    elif kind == "tanker":
        cv.rect(x, y, w, h * 0.62, (216, 220, 212))
        cv.rect(x, y + h * 0.62, w, h * 0.38, (38, 62, 78))
        cv.poly([(x + w * 0.05, y + h * 0.62), (x + w * 0.95, y + h * 0.62),
                 (x + w * 0.87, y + h * 0.78), (x + w * 0.13, y + h * 0.78)],
                (178, 74, 52))
        cv.rect(x + w * 0.68, y + h * 0.40, w * 0.17, h * 0.22, (238, 240, 242))
        for i in range(3):
            cv.disc(x + w * (0.28 + i * 0.13), y + h * 0.52, h * 0.05, (222, 224, 226))
        cv.rect(x + w * 0.05, y + h * 0.87, w * 0.90, 1.6, (96, 150, 178))
    elif kind == "church":
        cv.rect(x, y, w, h, (228, 222, 208))
        cv.rect(x + w * 0.30, y + h * 0.42, w * 0.40, h * 0.48, (234, 228, 214))
        cv.poly([(x + w * 0.26, y + h * 0.42), (x + w * 0.50, y + h * 0.18),
                 (x + w * 0.74, y + h * 0.42)], (198, 176, 148))
        cv.rect(x + w * 0.478, y + h * 0.04, w * 0.045, h * 0.16, (88, 82, 74))
        cv.rect(x + w * 0.425, y + h * 0.09, w * 0.15, 2.4, (88, 82, 74))
        cv.rect(x + w * 0.465, y + h * 0.54, w * 0.07, h * 0.36, (110, 92, 74))
        cv.poly([(x + w * 0.08, y + h * 0.90), (x + w * 0.17, y + h * 0.58),
                 (x + w * 0.26, y + h * 0.90)], (204, 98, 56))
    elif kind == "helmet":
        cv.rect(x, y, w, h, (190, 206, 170))
        cv.disc(x + w * 0.5, y + h * 0.60, h * 0.30, (74, 88, 62))
        cv.rect(x + w * 0.5 - h * 0.34, y + h * 0.58, h * 0.68, h * 0.22, (74, 88, 62))
        cv.rect(x + w * 0.32, y + h * 0.78, w * 0.36, h * 0.08, (46, 56, 38))
        for i in range(3):
            cv.rect(x + w * (0.24 + i * 0.21), y + h * 0.30, 1.8, h * 0.12, (124, 138, 108))
    elif kind == "planet":
        cv.rect(x, y, w, h, (16, 20, 34))
        cv.disc(x + w * 0.46, y + h * 0.50, h * 0.25, (104, 162, 208))
        cv.disc(x + w * 0.39, y + h * 0.43, h * 0.10, (148, 192, 224))
        cv.seg(x + w * 0.14, y + h * 0.68, x + w * 0.80, y + h * 0.34, 1.4, (188, 206, 232))
        for sx, sy, sr in [(0.10, 0.20, 1.6), (0.86, 0.18, 2.0), (0.72, 0.82, 1.5),
                           (0.26, 0.86, 1.7), (0.92, 0.58, 1.3)]:
            cv.disc(x + sx * w, y + sy * h, sr, (226, 232, 244))
        cv.disc(x + w * 0.30, y + h * 0.72, 3.0, (240, 176, 96))
    elif kind == "hunger":
        cv.rect(x, y, w, h, (234, 220, 194))
        cv.poly([(x + w * 0.22, y + h * 0.54), (x + w * 0.78, y + h * 0.54),
                 (x + w * 0.66, y + h * 0.84), (x + w * 0.34, y + h * 0.84)],
                (172, 124, 76))
        cv.rect(x + w * 0.17, y + h * 0.49, w * 0.66, h * 0.07, (140, 96, 56))
        for i in range(7):
            sx = x + w * (0.30 + i * 0.065)
            cv.seg(sx, y + h * 0.44, sx + w * 0.035, y + h * 0.16, 1.6, (152, 122, 62))
            cv.disc(sx - w * 0.005, y + h * 0.16, 2.7, (200, 166, 86))
    else:  # jets
        cv.rect(x, y, w, h, (198, 214, 228))
        for i in range(2):
            ox = x + w * (0.16 + i * 0.34)
            oy = y + h * (0.26 + i * 0.28)
            cv.poly([(ox, oy), (ox + w * 0.28, oy + h * 0.10),
                     (ox + w * 0.02, oy + h * 0.16)], (52, 62, 78))
            cv.rect(ox - w * 0.22, oy + h * 0.12, w * 0.24, 1.8, (152, 170, 188))


# --------------------------------------------------------------- blocks
def masthead(cv):
    cv.rect(0, 0, W, 25, NAVY)
    cv.text(data.MASTHEAD_L, M, 7.6, 7.8, CREAM, weight=0.09)
    cv.text(data.MASTHEAD_R, W - M, 8.4, 5.8, (204, 196, 182), align="right")
    cv.text(data.DATE, W / 2.0, 27, font.fit(data.DATE, 43, CW - 24), INK,
            weight=0.115, align="center")
    cv.block(data.DECK, W / 2.0, 75, 8.6, (96, 60, 56), CW - 30, 1, lh=1.15,
             weight=0.085, align="center")
    hline(cv, M, 99, CW, NAVY, 2)


def numbers(cv, y, h=54):
    cv.rect(M, y, CW, h, NAVY)
    cw = CW / 6.0
    for i, (num, label) in enumerate(data.NUMBERS):
        x = M + i * cw + 9
        if i:
            cv.rect(M + i * cw, y + 6, 1, h - 12, (70, 84, 110))
        cv.text(num, x, y + 5, 17, CREAM, weight=0.12)
        cv.block(label, x, y + 29, 5.3, (204, 198, 186), cw - 16, 2, lh=1.12,
                 weight=0.085)


def card(cv, x, y, w, h, item):
    num, kicker, headline, deck, source, tag, kind = item
    cv.rect(x, y, w, h, (222, 216, 204))
    cv.rect(x + 1, y + 1, w - 2, h - 2, CARD)
    motif(cv, kind, x + 1, y + 1, w - 2, 58)
    cv.rect(x + 4, y + 4, 16, 11, NAVY)
    cv.text(str(num), x + 12, y + 5.4, 6.6, CREAM, align="center", weight=0.09)

    tx = x + 8
    tw = w - 16
    cv.text(kicker, tx, y + 60, 6.2, RED, weight=0.10, maxw=tw)
    yy = y + 69.0
    yy += cv.block(headline, tx, yy, 12.6, INK, tw, 3, lh=1.34, weight=0.095) + 3.0
    cv.block(deck, tx, yy, 6.8, DIM, tw, 3, lh=1.36, weight=0.08)

    # The source line and the status chip are pinned to the foot of the card.
    chip_w = font.width(tag, 4.9) + 7.0
    fy = y + h - 14
    hline(cv, tx, fy - 5.0, tw, RULE, 1)
    cv.text(source, tx, fy, 5.5, GREY, maxw=tw - chip_w - 5, weight=0.085)
    chip(cv, x + w - chip_w - 6, fy - 2.0, tag, CREAM, tag_color(tag), cap=4.9)


def brief_cap():
    """One size for every brief line, so the columns stay even."""
    cap = 5.4
    for _num, _region, line, src in data.BRIEFS:
        avail = COL - 18 - font.width(src, cap * 0.84) - 5
        cap = min(cap, font.fit(line, cap, avail))
        if cap < 4.4:
            return 4.4
    return cap


def briefs(cv, y):
    head = "ALSO ON THURSDAY 3 DECEMBER"
    cv.text(head, M, y, 6.4, INK, weight=0.105)
    cv.text(str(len(data.BRIEFS)) + " MORE STORIES",
            M + font.width(head, 6.4) + 7, y + 1.0, 5.0, GREY, weight=0.085)
    hline(cv, M, y + 9.4, CW, INK, 1)

    cap = brief_cap()
    src_cap = cap * 0.84
    rows = 7                      # three columns of seven: 21 slots
    step = 8.6
    top = y + 13.5
    assert len(data.BRIEFS) <= 3 * rows, "brief list overflows its three columns"
    # Columns share the full width: each one is a third of CW, with a gutter.
    col_w = (CW - 2 * GUT) / 3.0
    for i, (num, _region, line, src) in enumerate(data.BRIEFS):
        c = i // rows
        r = i % rows
        x = M + c * (col_w + GUT)
        ry = top + r * step
        cv.text(str(num), x, ry + 0.3, cap * 0.92, RED, weight=0.10)
        src_w = font.width(src, src_cap)
        cv.text(src, x + col_w - src_w, ry + 0.6, src_cap, GREY, weight=0.08)
        inner = col_w - 14 - src_w - 6
        cv.text(line, x + 13, ry, cap, INK, maxw=inner, weight=0.08)


def excluded(cv, y, h=34):
    cv.rect(M, y, CW, h, (240, 232, 226))
    cv.rect(M, y, 3.0, h, RED)
    cv.text(data.EXCLUDED_HEAD, M + 9, y + 4.6, 5.8, RED, weight=0.105)
    lead = font.width(data.EXCLUDED_HEAD + "  ", 5.8) + 9
    cv.block(data.EXCLUDED, M + 9 + lead, y + 4.4, 5.2, (94, 58, 54),
             CW - 20 - lead, 2, lh=1.30, weight=0.08)


def footer(cv, y):
    cv.block(data.NOTE, M, y, 4.6, DIM, CW, 1, lh=1.16, weight=0.08)
    cv.block(data.LEGEND, M, y + 11.5, 4.3, GREY, CW, 1, lh=1.16, weight=0.08)


def render(cv):
    cv.right_limit = W - M
    masthead(cv)
    numbers(cv, 103, 52)

    # 163..866: four rows of three cards, 8 px apart
    top, bottom, rows, gap = 163.0, 866.0, 4, 8.0
    ch = (bottom - top - (rows - 1) * gap) / float(rows)
    for i, item in enumerate(data.CARDS):
        card(cv, M + (i % 3) * (COL + GUT), top + (i // 3) * (ch + gap), COL, ch, item)

    briefs(cv, 874)
    excluded(cv, 954, 34)
    footer(cv, 998)
