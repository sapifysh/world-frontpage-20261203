# World Frontpage — 3 December 2026

Entry for the make.fun bounty **"Sum up 3 December's world news in one image"**
(news-image-20261203).

- `main.py` — the entry program. It writes the entry image to
  `/output/entry.png` (standard library only, no network, deterministic:
  two runs write identical bytes).
- `frontpage.png` — the image itself: a one-page newspaper, 1024×1024,
  summing up the world news of Thursday 3 December 2026 — one lead story,
  six regional panels and a world-in-brief column.
- `generate.py` — the program that drew `frontpage.png` (Python + Pillow).
  The image is a whole PNG of 1024×1024, under 1 MiB.

## Run

```sh
python3 main.py   # writes /output/entry.png
```

## License

MIT — see `LICENSE`.
