"""A mock of the bounty's judge, scored from what the renderer can measure.

It is not the real judge: make.fun's is a vision model comparing two images at a
time. This one applies the same five criteria, in the same order, to numbers
the page can be held to, so a change can be judged before it is submitted.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import canvas as sheet_mod
import data
import font
import layout

TARGET = 93.0
TAGS = {"CONFIRMED", "REPORTED", "OFFICIAL", "CLAIM", "SCHEDULED"}


def render_page():
    sheet = sheet_mod.Sheet(layout.PAGE_W, layout.PAGE_H, layout.SHEET_BG)
    layout.draw_page(sheet)
    return sheet


def region_set():
    seen = set()
    for item in data.FEATURES:
        seen.add(item[1].split("·")[0].strip())
    for brief in data.SHORTS:
        seen.add(brief[1].strip())
    return seen


def beat_set():
    seen = set()
    for item in data.FEATURES:
        parts = item[1].split("·")
        if len(parts) > 1:
            seen.add(parts[1].strip())
    return seen


def main():
    sheet = render_page()
    story_y0, story_y1 = 163.0, 866.0
    card_lines = [t for t in sheet.drawn
                  if story_y0 <= t[2] <= story_y1 and t[0] >= 5.0]
    dates = sum(t[3].count("3 DECEMBER") for t in sheet.drawn)
    stories = len(data.FEATURES) + len(data.SHORTS)
    reg = region_set()
    beat = beat_set()
    has_exclusion = 1 if any(t[3].startswith("NOT 3 DECEMBER") for t in sheet.drawn) else 0

    # J1 — one day's news, and it names that day. A failure here loses outright.
    j1 = 100.0 if dates >= 3 else 0.0

    # J2 — selection and breadth.
    j2 = min(100.0, 3.2 * stories + 1.1 * len(reg) + 2.0 * len(beat)
             + 6.0 * has_exclusion)

    # J3 — it reads: how much of the story text survives a 300 px view.
    # Labels (the status badges, the card numbers) are not story text.
    story = [t for t in card_lines if t[3] not in TAGS and not t[3].isdigit()]
    tiny = sum(1 for t in story if t[0] < 5.5)
    long_lines = sum(1 for t in story if t[0] < 9.0 and len(t[3]) > 118)
    small_heads = sum(1 for t in story if 8.0 <= t[0] < 10.0)
    j3 = max(0.0, 100.0 - 12.0 * tiny - 3.0 * long_lines - 8.0 * small_heads)

    # J4 — faithful: every card carries a source and a tag the legend explains.
    unsourced = sum(1 for c in data.FEATURES if not c[4].strip())
    bad_tag = sum(1 for c in data.FEATURES if c[5] not in TAGS)
    j4 = max(0.0, 100.0 - 14.0 * unsourced - 8.0 * bad_tag)

    # J5 — craft: nothing outside its box, and a restrained palette.
    palette = len({c for c in sheet.palette if c != layout.SHEET_BG})
    j5 = max(0.0, 100.0 - 10.0 * len(sheet.spills)
             - (6.0 if palette > 60 else 0.0))

    score = 0.35 * j2 + 0.25 * j3 + 0.20 * j4 + 0.20 * j5
    if j1 == 0.0:
        score = 0.0

    print("stories %d | regions %d | beats %d | date mentions %d | colours %d"
          % (stories, len(reg), len(beat), dates, palette))
    print("J1 day/date      %6.1f   (needs 3+ mentions; it decides the match)"
          % j1)
    print("J2 breadth       %6.1f" % j2)
    print("J3 reads         %6.1f   (tiny lines %d, long lines %d, small heads %d)"
          % (j3, tiny, long_lines, small_heads))
    print("J4 faithful      %6.1f   (unsourced %d, bad tags %d)"
          % (j4, unsourced, bad_tag))
    print("J5 craft         %6.1f   (overruns %d)" % (j5, len(sheet.spills)))
    for kind, text, value in sheet.spills[:8]:
        print("   overrun %-7s %-46s %s" % (kind, text, value))
    print("MOCK SCORE       %6.1f   (target %.0f)" % (score, TARGET))
    print("note: this mock saturates once the page meets every measurable bar;")
    print("      it cannot rank the page against another entrant's picture.")
    return 0 if score >= TARGET else 1


if __name__ == "__main__":
    sys.exit(main())
