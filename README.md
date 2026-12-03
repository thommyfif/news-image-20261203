# Thursday 3 December 2026: 43 dated stories, 8 regions

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/thommyfif/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/thommyfif/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

One dense newspaper front page — **THE WORLD'S DAY** — summing up Thursday
3 December 2026 in a single 1024×1024 image: 43 numbered, dated,
region- and source-tagged stories across 8 regions and 13 fields, with
3 illustrated leads, 10 mid stories, a UTC timeline strip, a numbers
strip, a world map with numbered pins and a region legend, and a red
DATE CHECK footer naming the stale stories left out.

Top 3 headlines: **Bitcoin crashes 14% to a two-year low** · **Tanker
explodes on a mine leaving the Strait of Hormuz** · **Russian strike hits
a Kyiv shopping centre — at least 4 dead**.

Every story happened or was first reported on 3 December 2026, verified
against the reporting of the day (Reuters, AP, Dow Jones, BBC, Al
Jazeera, Just Security and others — each story names its source on the
page). The previous day's news is deliberately left out and named in the
DATE CHECK footer instead: Warren Buffett died Tuesday 2 December, the
House passed the Epstein bill 419–4 on 2 December, and the Premier League
results were played Wednesday 2 December.

## How it was made

`stories.py` holds the 43 verified stories (headline, body, region, field,
source) plus the timeline, numbers, map pins and DATE CHECK text.
`render.py` draws the whole front page from that data with Pillow only —
flat vector illustrations (a cracked bitcoin, a tanker on the Strait, a
Kyiv shopping centre), a hand-plotted world map, masthead, timeline,
numbers and footer — and writes `entry.png`. `main.ts` copies `entry.png`
to the output directory, so both graded runs write identical bytes.

## Verification (measured 4 Dec 2026, before submission)

- `entry.png`: 1024×1024, 248,775 bytes (limit 1 MiB / 1024×1024)
- 43 stories (3 leads + 10 mids + 30 briefs), 8 regions, 13 fields
- Timeline strip (6 UTC events), numbers strip (6 figures), world map
  (12 numbered pins), region legend, DATE CHECK footer — all present
- Legible at 300 px across (masthead, date, lead headlines, illustrations)

## Run it locally

```sh
python3 render.py   # rebuilds entry.png from stories.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

Entry for the make.fun bounty
[Sum up 3 December's world news in one image](https://make.fun/bounty/news-image-20261203).
