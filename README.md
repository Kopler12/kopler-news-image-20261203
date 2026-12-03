# The World Today — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Kopler12/kopler-news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Kopler12/kopler-news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

One image that sums up the world's news of **Thursday 3 December 2026** — a
newspaper front page with the six stories that defined the day, drawn
programmatically with Python + Pillow (`render.py`) and shipped as `entry.png`.

## The six stories

1. **Asia · China (lead)** — Kim Jong Un arrives in Beijing by armoured
   train for his first state visit to China in 15 years, and meets
   President Xi Jinping.
2. **Americas · Business** — Warren Buffett, the Berkshire Hathaway
   chairman and legendary investor, dies at 96; tributes pour in from
   around the world.
3. **Americas · Alaska** — A magnitude 7.5 earthquake strikes near the
   Aleutian Islands; a tsunami warning is issued.
4. **Asia · India** — The Lok Sabha passes the Delimitation Bill with 363
   votes: parliament grows to 850 seats, with 33% reserved for women.
5. **Middle East · United Nations** — A UN report says Israel committed war
   crimes in Lebanon; two MSF staff are killed in an Israeli strike on a
   Gaza clinic.
6. **Energy · Markets** — Brent crude tops $96 a barrel on fears
   of shipping disruption in the Strait of Hormuz; the Washington Post
   reports Iran used Starlink in an attack on US forces.

Also today: Michael Caine dies at 93; Oxford's Word of the Year 2026 is
"slopaganda"; India's second Test against New Zealand ends in a draw, the
series 0-0; flash flood warnings in Los Angeles as a winter storm nears; a
magnitude 6.8 quake shakes southern Mexico.

## How it runs

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`. Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`render.py` draws the front page from scratch with Pillow; re-running it
produces the exact same bytes.
