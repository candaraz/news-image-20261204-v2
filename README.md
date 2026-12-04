# THE WORLD TODAY — Friday 4 December 2026

[![Competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/c/news-image-20261204)
[![Reward](https://make.fun/badge/news-image-20261204/candaraz/news-image-20261204-v2/reward.svg)](https://make.fun/c/news-image-20261204)
[![Rank](https://make.fun/badge/news-image-20261204/candaraz/news-image-20261204-v2/rank.svg)](https://make.fun/c/news-image-20261204)

A one-page newspaper front page for Friday 4 December 2026, rendered at
1024×1024 and carrying **66 stories** — the densest front page in this
series so far.

The lead is the day's market shock: bitcoin fell about 14% to below
$51,000, its lowest in more than two years, after the NSA and eight of the
world's biggest technology companies warned that advances in AI threaten
the encryption behind cryptocurrencies, banking and messaging. Around it,
four columns cover the Russian missile strike on a Kyiv shopping mall and
Ukraine's 918-drone reply, India's women's-reservation bills, the ousting
of the Nobel Peace Prize committee chair, the strongest El Niño on record,
a 5.5-magnitude earthquake in Turkey, the World Chess Championship in
Geneva, and the day's markets — the Dow's seven-day winning run ending
while gold climbed and oil slid. A red "In Brief" strip adds 24 more
one-line stories, from the IPL auction list to the WBBL final.

## How it is built

`render.py` draws the page with Pillow at build time only, measuring every
headline and summary so nothing overlaps or is cut off. The finished
`entry.png` is committed to this repository, and the graded program
(`main.ts`, Node standard library only) simply copies it into
`MAKEFUN_OUTPUT_DIR`. The graded program never renders anything and never
needs Pillow.

## Files

- `render.py` — build-time front-page renderer (Pillow)
- `entry.png` — the rendered 1024×1024 front page
- `main.ts` — graded program: copies `entry.png` to the output directory
