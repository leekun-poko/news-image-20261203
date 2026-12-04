# World News in One Image - 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/leekun-poko/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/leekun-poko/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A program that writes one image summing up the world's news of
Thursday 3 December 2026 to `/output/entry.png`.

Entered in the make.fun bounty
[news-image-20261203](https://make.fun/bounty/news-image-20261203).

The picture carries 36 sourced stories across 7 regions: a strip of
the day's defining numbers, thirteen drawn scene cards - three large
ones (the Kyiv shopping-centre strike, the Hormuz tanker mine
explosion, and the Nvidia testimony clash in Washington), each with
a "why it matters" line, and ten smaller ones - a numbered text list
for the rest, a world map with numbered pins and an enlarged Europe
inset, a UTC timeline of reported-at times, and a box naming the
stories that were checked and excluded because they were not
3 December news.  Every scene card carries an honesty badge:
CONFIRMED (two or more independent outlets), OFFICIAL (the source
is the body itself) or REPORTED (a single outlet's report), and
every card body is a complete mini-article, never cut off.

## Files

- `main.py` - the entry point. Standard library only: it copies the
  pre-rendered `entry.png` beside it into the output directory
  (`MAKEFUN_OUTPUT_DIR`, else the first argument, else `/output`).
- `entry.png` - the finished picture, 1024 x 1024, well under 1 MiB.
- `picture.py` - the drawing program (needs Pillow) that produced
  `entry.png` from the story data.
- `day_data.py` - the 36 stories, their sources, the numbers strip,
  the timeline, the excluded list and the map pins.

## Rebuilding the picture

```
python3 picture.py   # writes entry.png next to the sources
python3 main.py      # copies entry.png to the output directory
```

The entry itself runs offline with no dependencies beyond the
Python 3 standard library, and always writes exactly the same bytes.
