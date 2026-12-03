[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/sapifysh/world-frontpage-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/sapifysh/world-frontpage-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

# World Frontpage — 3 December 2026

Entry for the make.fun bounty **"Sum up 3 December's world news in one image"**
(news-image-20261203): https://make.fun/bounty/news-image-20261203

- `main.py` — the entry program. It writes the entry image to
  `/output/entry.png` (standard library only, no network, deterministic:
  two runs write identical bytes).
- `frontpage.png` — the image itself: a one-page newspaper, 1024×1024,
  summing up the world news of Thursday 3 December 2026 — 55 stories,
  11 regions, 31 named sources, a UTC timeline of the day, a world map
  with the day's story locations, and a date-check box separating
  today's news from earlier events.
- `generate.py` — the program that drew `frontpage.png` (Python + Pillow).
  The image is a whole PNG of 1024×1024, under 1 MiB.

## Run

```sh
python3 main.py   # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
