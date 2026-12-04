"""A small pixel sheet plus a byte-exact PNG encoder, stdlib only."""

import math
import struct
import zlib

import font


class Sheet:
    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))
        self.spills = []      # text wider than its box, or past the right edge
        self.drawn = []       # (cap, right_edge, top, text) of every line drawn
        self.palette = set()  # every colour the page actually uses
        self.edge = w         # the margin text may not cross

    # ---------------------------------------------------------------- pixels
    def mix(self, x, y, col, a):
        if a <= 0.0:
            return
        xi = int(x)
        yi = int(y)
        if xi < 0 or yi < 0 or xi >= self.w or yi >= self.h:
            return
        i = (yi * self.w + xi) * 3
        px = self.px
        if a >= 1.0:
            px[i] = col[0]
            px[i + 1] = col[1]
            px[i + 2] = col[2]
            return
        ia = 1.0 - a
        px[i] = int(px[i] * ia + col[0] * a + 0.5)
        px[i + 1] = int(px[i + 1] * ia + col[1] * a + 0.5)
        px[i + 2] = int(px[i + 2] * ia + col[2] * a + 0.5)

    def fill(self, x, y, w, h, col):
        self.palette.add(col)
        x0 = max(0, int(round(x)))
        y0 = max(0, int(round(y)))
        x1 = min(self.w, int(round(x + w)))
        y1 = min(self.h, int(round(y + h)))
        if x1 <= x0:
            return
        row = bytes(col) * (x1 - x0)
        stride = self.w * 3
        for yy in range(y0, y1):
            i = yy * stride + x0 * 3
            self.px[i:i + len(row)] = row

    def fill_soft(self, x, y, w, h, col, a):
        x0 = max(0, int(round(x)))
        y0 = max(0, int(round(y)))
        x1 = min(self.w, int(round(x + w)))
        y1 = min(self.h, int(round(y + h)))
        for yy in range(y0, y1):
            for xx in range(x0, x1):
                self.mix(xx, yy, col, a)

    # --------------------------------------------------------------- shapes
    def dot(self, cx, cy, r, col):
        self.palette.add(col)
        self._round(cx, cy, r, col)

    def _round(self, cx, cy, r, col):
        x0 = max(0, int(cx - r - 1))
        x1 = min(self.w, int(cx + r + 2))
        y0 = max(0, int(cy - r - 1))
        y1 = min(self.h, int(cy + r + 2))
        for yy in range(y0, y1):
            dy = yy + 0.5 - cy
            for xx in range(x0, x1):
                dx = xx + 0.5 - cx
                d = math.hypot(dx, dy)
                a = r - d + 0.5
                if a > 0.0:
                    self.mix(xx, yy, col, 1.0 if a >= 1.0 else a)

    def stroke(self, x1, y1, x2, y2, r, col):
        """Round-capped thick segment, antialiased."""
        self.palette.add(col)
        if r <= 0.0:
            return
        lo_x = max(0, int(min(x1, x2) - r - 1))
        hi_x = min(self.w, int(max(x1, x2) + r + 2))
        lo_y = max(0, int(min(y1, y2) - r - 1))
        hi_y = min(self.h, int(max(y1, y2) + r + 2))
        dx = x2 - x1
        dy = y2 - y1
        ll = dx * dx + dy * dy
        for yy in range(lo_y, hi_y):
            py = yy + 0.5
            for xx in range(lo_x, hi_x):
                pxx = xx + 0.5
                if ll <= 1e-9:
                    t = 0.0
                else:
                    t = ((pxx - x1) * dx + (py - y1) * dy) / ll
                    if t < 0.0:
                        t = 0.0
                    elif t > 1.0:
                        t = 1.0
                d = math.hypot(pxx - (x1 + t * dx), py - (y1 + t * dy))
                a = r - d + 0.5
                if a > 0.0:
                    self.mix(xx, yy, col, 1.0 if a >= 1.0 else a)

    def fill_poly(self, pts, col):
        """Filled axis-aligned-ish polygon by even-odd scanlines."""
        self.palette.add(col)
        ys = [p[1] for p in pts]
        y0 = max(0, int(min(ys)))
        y1 = min(self.h, int(max(ys)) + 1)
        n = len(pts)
        for yy in range(y0, y1):
            sy = yy + 0.5
            xs = []
            for i in range(n):
                ax, ay = pts[i]
                bx, by = pts[(i + 1) % n]
                if (ay <= sy < by) or (by <= sy < ay):
                    xs.append(ax + (sy - ay) * (bx - ax) / (by - ay))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                xa = max(0, int(round(xs[i])))
                xb = min(self.w, int(round(xs[i + 1])))
                if xb > xa:
                    stride = self.w * 3
                    i0 = yy * stride + xa * 3
                    self.px[i0:i0 + (xb - xa) * 3] = bytes(col) * (xb - xa)

    # ----------------------------------------------------------------- text
    def line(self, s, x, top, cap, col, weight=0.085, align="left", maxw=None,
             tracking=0.0):
        """Draw one line. `top` is the top of the capitals."""
        cap = float(cap)
        if maxw is not None:
            cap = font.shrink_to(s, cap, maxw)
        w = font.measure(s, cap)
        if align == "right":
            x = x - w
        elif align == "center":
            x = x - w / 2.0
        s = font.clean(s)
        sc = cap / font.CAP_H
        r = max(cap * weight, 0.92) / 2.0
        base = top + cap
        cx = x
        gap = font.TRACK + tracking
        for ch in s:
            gw, strokes = font.GLYPHS[ch]
            for stroke in strokes:
                pts = [(cx + gx * sc, base - gy * sc) for gx, gy in stroke]
                for i in range(len(pts) - 1):
                    self.stroke(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], r, col)
            cx += (gw + gap) * sc
        self.drawn.append((cap, x + w, top, s))
        if x < -0.5 or x + w > self.edge + 0.5:
            self.spills.append(("margin", s[:44], round(x + w, 1)))
        return w

    def para(self, s, x, top, cap, col, maxw, maxlines, lh=1.22, weight=0.085,
             align="left"):
        """Wrap to maxlines, shrinking the size until it fits. Returns the exact
        height the block occupies, so the next block can be placed beneath it."""
        lines, cap = font.block_for(s, cap, maxw, maxlines)
        step = cap * lh
        y = top
        for ln in lines:
            self.line(ln, x, y, cap, col, weight=weight, align=align)
            y += step
        if not lines:
            return 0.0
        height = (len(lines) - 1) * step + cap
        if maxw is not None and lines:
            widest = max(font.measure(ln, font.shrink_to(ln, cap, maxw)) for ln in lines)
            if widest > maxw + 0.5:
                self.spills.append(("box", s[:44], round(widest, 1)))
        return height


def save_png(path, w, h, px):
    raw = bytearray()
    stride = w * 3
    for y in range(h):
        raw.append(0)
        raw += px[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    body = (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(body)
