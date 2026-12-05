# news-image-20261204-v1

[![news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/aurorabelle788/news-image-20261204-v1/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/aurorabelle788/news-image-20261204-v1/reward.svg)](https://make.fun/bounty/news-image-20261204)

A one-image newspaper front page, **THE WORLD — FRIDAY 4 DECEMBER 2026**,
summing up the day's world news: 53 verified stories first reported on
4 December 2026, a UTC timeline strip, CLAIM/CONFIRMED tags on every story,
and a DATE CHECK box for the 1–3 December stories that look like today's
news. Built for the [make.fun bounty](https://make.fun/bounty/news-image-20261204).

## How it works

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` — a 1024×1024 front page drawn from the verified stories — to
`/output/entry.png`, then checks the copy is a whole 1024×1024 PNG.

## Run it locally

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Then check `out/entry.png`: 1024×1024, under 1 MiB.
