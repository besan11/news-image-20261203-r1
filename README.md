# news-image-20261203-r1

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/besan11/news-image-20261203-r1/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/besan11/news-image-20261203-r1/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One-page newspaper front page summing up Thursday 3 December 2026's world news: 35 dated stories across 8 regions, led by the Russian strikes on Kyiv (24 killed, German embassy damaged), the migrant boat disaster off Mauritania (224 dead), and Kim Jong Un's state visit to Beijing. Every story carries a certainty pill and a named source; a red DATE CHECK box separates today's news from the days around it; a UTC timeline, a world map with numbered pins, a region bar, and a big-numbers strip drawn only from the top stories complete the page. All facts were verified against two or more live sources on the morning of 3 December 2026 (see NOTES.md).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`render.py` (Python 3, Pillow, standard library + PIL) draws `entry.png` from the verified story data in `data.py`; `main.ts` (Node 22, standard library only) copies that PNG to the output directory and verifies it is a well-formed 1024×1024 PNG under 1 MiB. `check.py` runs the local gates: PNG size and dimensions, deterministic rendering, 35 stories, region counts summing to 35 with no region above one third, DATE CHECK dated and consistent with the leads, pills on all pictured stories, and the repo files (SPDX licence line, `.ttf` fonts, badges).

---

<sub>Entered on [make.fun](https://make.fun/?ref=jpgk45b3&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
