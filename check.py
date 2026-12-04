"""Offline check of the entry: renders twice and reports what a grader would
look at - identical bytes, size, dimensions, and the text a 300 px viewer sees.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import canvas as sheet_mod  # noqa: E402
import data  # noqa: E402
import layout  # noqa: E402


def build_png():
    sheet = sheet_mod.Sheet(layout.PAGE_W, layout.PAGE_H, layout.SHEET_BG)
    layout.draw_page(sheet)
    out_dir = os.path.join(HERE, "_out")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    sheet_mod.save_png(out, sheet.w, sheet.h, sheet.px)
    os.chmod(out, 0o644)
    with open(out, "rb") as fh:
        blob = fh.read()
    return blob, sheet.spills


def png_head(blob):
    if blob[:8] != b"\x89PNG\r\n\x1a\n" or blob[12:16] != b"IHDR":
        raise SystemExit("not a PNG")
    w, h = struct.unpack(">II", blob[16:24])
    return w, h, blob[24], blob[25]


def main():
    first, spills_first = build_png()
    second, _ = build_png()
    w, h, depth, colour = png_head(first)
    print("bytes      :", len(first))
    print("size       :", w, "x", h, "depth", depth, "colour-type", colour)
    print("sha256     :", hashlib.sha256(first).hexdigest())
    print("determinism:", "identical" if first == second else "DIFFERENT BYTES")
    print("stories    :", len(data.FEATURES) + len(data.SHORTS))
    print("overruns   :", len(spills_first))
    for kind, text, value in spills_first:
        print("   too wide:", kind, repr(text), round(value, 1))
    ok = (first == second and w <= 1024 and h <= 1024 and len(first) <= 1048576
          and colour == 2 and depth == 8 and not spills_first)
    print("gate       :", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
