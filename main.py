"""Sum up Thursday 3 December 2026's world news in one image.

Runs with the Python 3 standard library only, no network, in a few seconds,
and writes the same bytes on every run.
"""

import os

from canvas import Canvas, write_png
import layout


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass

    cv = Canvas(layout.W, layout.H, layout.PAPER)
    layout.render(cv)

    path = os.path.join(out_dir, "entry.png")
    write_png(path, cv.w, cv.h, cv.px)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
