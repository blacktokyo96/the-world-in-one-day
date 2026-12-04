"""The pixel sheet and the PNG writer.

One class holds a 1024 by 1024 RGB image as a flat bytearray and offers
the drawing primitives the layout needs: rectangles, discs, thick
segments, polygons and stroke text. The PNG writer emits filter-0
scanlines compressed at zlib level 9. Standard library only.
"""

import math
import struct
import zlib

import font


def _chunk(tag, data):
    body = tag + data
    return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF)


def save_png(path, width, height, pixels):
    """Write an RGB PNG (8-bit, colour type 2) to path."""
    raw = bytearray()
    stride = width * 3
    for row in range(height):
        raw.append(0)
        raw += pixels[row * stride:(row + 1) * stride]
    out = bytearray(b"\x89PNG\r\n\x1a\n")
    out += _chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
    out += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    out += _chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(bytes(out))


class Page:
    """A sheet of pixels with overrun and drawn-line records."""

    def __init__(self, width, height, background):
        self.width = width
        self.height = height
        self.px = bytearray(background) * (width * height)
        self.spills = []
        self.drawn = []
        self.palette = set()
        self.limit = width

    def blend(self, x, y, colour, alpha):
        """Blend one pixel toward colour by alpha (0..1)."""
        if alpha <= 0:
            return
        xi = int(x)
        yi = int(y)
        if xi < 0 or xi >= self.width or yi < 0 or yi >= self.height:
            return
        i = (yi * self.width + xi) * 3
        if alpha >= 1:
            self.px[i] = colour[0]
            self.px[i + 1] = colour[1]
            self.px[i + 2] = colour[2]
            return
        keep = 1.0 - alpha
        self.px[i] = int(self.px[i] * keep + colour[0] * alpha + 0.5)
        self.px[i + 1] = int(self.px[i + 1] * keep + colour[1] * alpha + 0.5)
        self.px[i + 2] = int(self.px[i + 2] * keep + colour[2] * alpha + 0.5)

    def rect(self, x, y, w, h, colour):
        """Fill a rectangle, clamped to the sheet."""
        self.palette.add(colour)
        x0 = max(0, round(x))
        y0 = max(0, round(y))
        x1 = min(self.width, round(x + w))
        y1 = min(self.height, round(y + h))
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(colour) * (x1 - x0)
        for yy in range(y0, y1):
            start = (yy * self.width + x0) * 3
            self.px[start:start + len(row)] = row

    def rect_soft(self, x, y, w, h, colour, alpha):
        """Blend a rectangle toward a colour; does not record the colour."""
        x0 = max(0, round(x))
        y0 = max(0, round(y))
        x1 = min(self.width, round(x + w))
        y1 = min(self.height, round(y + h))
        for yy in range(y0, y1):
            for xx in range(x0, x1):
                self.blend(xx, yy, colour, alpha)

    def disc(self, cx, cy, r, colour):
        """A filled disc with a half-pixel soft edge."""
        self.palette.add(colour)
        x0 = int(math.floor(cx - r - 1))
        x1 = int(math.floor(cx + r + 2))
        y0 = int(math.floor(cy - r - 1))
        y1 = int(math.floor(cy + r + 2))
        for yy in range(y0, y1 + 1):
            for xx in range(x0, x1 + 1):
                d = math.hypot(xx + 0.5 - cx, yy + 0.5 - cy)
                a = r - d + 0.5
                if a > 0:
                    self.blend(xx, yy, colour, min(a, 1.0))

    def segment(self, x1, y1, x2, y2, r, colour):
        """A round-capped thick segment, antialiased."""
        self.palette.add(colour)
        if r <= 0:
            return
        lo_x = int(math.floor(min(x1, x2) - r - 1))
        hi_x = int(math.floor(max(x1, x2) + r + 2))
        lo_y = int(math.floor(min(y1, y2) - r - 1))
        hi_y = int(math.floor(max(y1, y2) + r + 2))
        dx = x2 - x1
        dy = y2 - y1
        denom = dx * dx + dy * dy
        for yy in range(lo_y, hi_y + 1):
            for xx in range(lo_x, hi_x + 1):
                px = xx + 0.5
                py = yy + 0.5
                if denom == 0:
                    t = 0.0
                else:
                    t = ((px - x1) * dx + (py - y1) * dy) / denom
                    if t < 0.0:
                        t = 0.0
                    elif t > 1.0:
                        t = 1.0
                nx = x1 + t * dx
                ny = y1 + t * dy
                d = math.hypot(px - nx, py - ny)
                a = r - d + 0.5
                if a > 0:
                    self.blend(xx, yy, colour, min(a, 1.0))

    def polygon(self, points, colour):
        """Even-odd scanline fill of a polygon."""
        self.palette.add(colour)
        ys = [p[1] for p in points]
        y0 = int(min(ys))
        y1 = int(max(ys))
        n = len(points)
        for yy in range(y0, y1 + 1):
            sy = yy + 0.5
            crossings = []
            for k in range(n):
                ax, ay = points[k]
                bx, by = points[(k + 1) % n]
                if (ay <= sy < by) or (by <= sy < ay):
                    crossings.append(ax + (sy - ay) * (bx - ax) / (by - ay))
            crossings.sort()
            for k in range(0, len(crossings) - 1, 2):
                x0 = max(0, round(crossings[k]))
                x1 = min(self.width, round(crossings[k + 1]))
                if x1 <= x0:
                    continue
                row = bytes(colour) * (x1 - x0)
                start = (yy * self.width + x0) * 3
                self.px[start:start + len(row)] = row

    def write_line(self, text, x, top, cap, colour, weight=0.085,
                   align="left", maxw=None, tracking=0.0):
        """Draw one line of stroke text; top is the top of the capitals."""
        if maxw is not None:
            cap = font.shrink_to_fit(text, cap, maxw)
        w = font.text_width(text, cap)
        if align == "right":
            x -= w
        elif align == "center":
            x -= w / 2.0
        cleaned = font.clean_text(text)
        scale = cap / font.CAP_H
        radius = max(cap * weight, 0.92) / 2.0
        base = top + cap
        cx = x
        for ch in cleaned:
            adv, strokes = font.GLYPHS[ch]
            for poly in strokes:
                for k in range(len(poly) - 1):
                    ax, ay = poly[k]
                    bx, by = poly[k + 1]
                    self.segment(cx + ax * scale, base - ay * scale,
                                 cx + bx * scale, base - by * scale,
                                 radius, colour)
            cx += (adv + font.TRACK + tracking) * scale
        self.drawn.append((cap, x + w, top, cleaned))
        if x < -0.5 or x + w > self.limit + 0.5:
            self.spills.append(("margin", cleaned[:44], round(x + w, 1)))
        return w

    def write_para(self, text, x, top, cap, colour, maxw, maxlines,
                   lh=1.22, weight=0.085, align="left"):
        """Draw a wrapped paragraph; return its height in pixels."""
        lines, fitted = font.fit_block(text, cap, maxw, maxlines)
        step = fitted * lh
        y = top
        for line in lines:
            self.write_line(line, x, y, fitted, colour,
                            weight=weight, align=align)
            y += step
        if maxw is not None and lines:
            widest = max(font.text_width(line, fitted) for line in lines)
            if widest > maxw + 0.5:
                self.spills.append(("box", text[:44], round(widest, 1)))
        if not lines:
            return 0.0
        return (len(lines) - 1) * step + fitted
