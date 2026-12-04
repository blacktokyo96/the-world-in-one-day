"""Sum up Thursday 3 December 2026's world news in one image.

Runs on the Python 3 standard library only, no network, in a few seconds,
and writes the same bytes on every run.
"""

import os
import sys

# Resolve sibling modules from this file's own directory, however the
# grader invokes the program (another working directory, or -P safe-path
# mode, which does not put the script's directory on sys.path).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from canvas import Sheet, save_png
import layout


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    sheet = Sheet(layout.PAGE_W, layout.PAGE_H, layout.SHEET_BG)
    layout.draw_page(sheet)

    path = os.path.join(out_dir, "entry.png")
    save_png(path, sheet.w, sheet.h, sheet.px)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
