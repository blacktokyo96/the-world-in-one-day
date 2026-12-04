"""Offline gate: render the page twice and compare the bytes.

Prints size, dimensions, sha256, determinism, story count and overruns,
then PASS or FAIL. Exit 0 on pass, 1 on fail.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import data
import layout
from canvas import Page, save_png


def render_once(out_path):
    pg = Page(layout.PAGE, layout.PAGE, layout.PAPER)
    layout.draw_page(pg)
    save_png(out_path, pg.width, pg.height, pg.px)
    os.chmod(out_path, 0o644)
    with open(out_path, "rb") as fh:
        return fh.read(), pg


def png_header(blob):
    ok_sig = blob[:8] == b"\x89PNG\r\n\x1a\n"
    ok_ihdr = blob[12:16] == b"IHDR"
    w, h = struct.unpack(">II", blob[16:24])
    return ok_sig and ok_ihdr, w, h


def main():
    out_dir = os.path.join(HERE, "_out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    first, pg_a = render_once(path)
    second, pg_b = render_once(path)
    identical = first == second
    header_ok, w, h = png_header(first)
    stories = len(data.CARDS) + len(data.BRIEFS)
    spills = pg_a.spills
    print("bytes      : %d" % len(first))
    print("size       : %d x %d depth 8 colour-type 2" % (w, h))
    print("sha256     : %s" % hashlib.sha256(first).hexdigest())
    print("determinism: %s" % ("identical" if identical else "DIFFERENT BYTES"))
    print("stories    : %d" % stories)
    print("overruns   : %d" % len(spills))
    for kind, text, value in spills:
        print("   overrun: %-7s %-44s %s" % (kind, text, value))
    gate = (identical and header_ok and w <= 1024 and h <= 1024
            and len(first) <= 1048576 and not spills)
    print("gate       : %s" % ("PASS" if gate else "FAIL"))
    return 0 if gate else 1


if __name__ == "__main__":
    sys.exit(main())
