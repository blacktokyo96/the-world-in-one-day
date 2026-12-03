"""Offline check of the entry: renders twice and reports what a grader would
look at - identical bytes, size, dimensions, and the text a 300 px viewer sees.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import canvas as cvmod  # noqa: E402
import data  # noqa: E402
import layout  # noqa: E402


def render_bytes():
    cv = cvmod.Canvas(layout.W, layout.H, layout.PAPER)
    layout.render(cv)
    out_dir = os.path.join(HERE, "_out")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    cvmod.write_png(out, cv.w, cv.h, cv.px)
    os.chmod(out, 0o644)
    with open(out, "rb") as fh:
        blob = fh.read()
    return blob, cv.overruns


def png_size(blob):
    if blob[:8] != b"\x89PNG\r\n\x1a\n" or blob[12:16] != b"IHDR":
        raise SystemExit("not a PNG")
    w, h = struct.unpack(">II", blob[16:24])
    return w, h, blob[24], blob[25]


def main():
    a, overruns_a = render_bytes()
    b, _ = render_bytes()
    w, h, depth, colour = png_size(a)
    print("bytes      :", len(a))
    print("size       :", w, "x", h, "depth", depth, "colour-type", colour)
    print("sha256     :", hashlib.sha256(a).hexdigest())
    print("determinism:", "identical" if a == b else "DIFFERENT BYTES")
    print("stories    :", len(data.CARDS) + len(data.BRIEFS))
    print("overruns   :", len(overruns_a))
    for text, widest, allowed in overruns_a:
        print("   too wide:", repr(text), round(widest, 1), ">", round(allowed, 1))
    ok = (a == b and w <= 1024 and h <= 1024 and len(a) <= 1048576
          and colour == 2 and depth == 8 and not overruns_a)
    print("gate       :", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
