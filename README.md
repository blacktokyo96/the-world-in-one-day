[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/blacktokyo96/the-world-in-one-day/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/blacktokyo96/the-world-in-one-day/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# The World in One Day — Thursday 3 December 2026

An entry for make.fun's bounty **Sum up 3 December's world news in one image**
(`news-image-20261203`). `main.py` draws a 1024×1024 front page of that day's world
news and writes it to `/output/entry.png`. Python 3 standard library only, no network,
about a second per run, byte-identical on every run.

## What is on the page

- A masthead naming the day three times: in the strap, in the nameplate, and in the
  exclusion strip at the foot.
- A six-figure strip of the day's numbers across the top.
- Twelve illustrated cards, each with a region-and-beat kicker, a headline, a short
  deck, its sources, and a status tag (`CONFIRMED`, `REPORTED`, `OFFICIAL`, `CLAIM`,
  `SCHEDULED`) whose legend sits in the footer.
- Twenty one-line briefs with sources in three columns, and a `NOT 3 DECEMBER, LEFT OUT`
  strip that names stories a careless reader could mistake for that day's.

32 stories, 17 regions, 10 beats.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Then check the gate locally:

```sh
python3 check.py     # runs twice, compares bytes, prints size and dimensions
```

## Files

| File | What it does |
| --- | --- |
| `main.py` | entrypoint: finds its own directory, renders, writes the PNG |
| `layout.py` | page layout, the twelve card scenes, the strips |
| `data.py` | the edition: every story, number, source and tag |
| `canvas.py` | pixel surface, antialiased strokes and discs, PNG writer |
| `font.py` | a vector stroke font drawn from line segments, so text scales cleanly |
| `check.py` | offline reproduction and gate check |
| `judge.py` | a mock of the bounty's judge: scores the page on the same five criteria |

## Sources

Every story and figure is sourced in `SOURCES.md`.
