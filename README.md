# Dhaka on Edge — The World Today, Friday 27 November 2026
[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/cahya23/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/cahya23/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A one-page newspaper front page summing up the world's news of
Friday 27 November 2026, drawn from scratch in pure Python with PIL
(no photos, no network, no randomness).

## The image

- Lead story: Bangladesh shuts down ahead of Hasina's return — the
  banned Awami League begins a two-day nationwide shutdown, 49
  vehicles torched and bomb blasts at 59 places in 10 days, 108
  Border Guard platoons deployed in Dhaka and eight districts.
- Britain writes to about 100,000 strategic reservists, the first
  such letters since the Cold War — a precaution, not a mobilisation
  order.
- Gaza: Defence Minister Israel Katz threatens a new operation,
  Gideon's Chariots II, evacuating one million residents southward
  if Hamas does not disarm voluntarily.
- Trade: Brazil condemns Trump's proposed new tariffs on 14 trading
  partners; China responds; world stocks fall.
- Hong Kong marks one year since the Wang Fuk Court fire
  (26 November 2025, 168 killed) with white chrysanthemums in Tai Po.
- Sport: world No. 2 Jannik Sinner will miss the Australian Open in
  January 2027 after knee surgery; he won the title in 2024 and 2025.
- Also today: the ECB picks Pablo Hernandez de Cos as its next
  president; EU leaders split over the budget and a 45-billion-euro
  Ukraine loan; a FedEx cargo plane veered off the runway at Miami
  airport, and flights resumed.

## Build

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies the shipped `entry.png` (1024x1024) to the output
directory. Two runs produce identical bytes.
