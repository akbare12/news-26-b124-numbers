# The World in One Page — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b124-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b124-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10 regions, drawn as a single front page.

## The day in three stories

1. **Macy's 100th Thanksgiving Parade postponed** — New York's 100th
   Thanksgiving parade is postponed by a fierce East Coast storm, the
   first weather delay in its history, and moves to Saturday 28 Nov,
   08:30 ET. Philadelphia's oldest US parade is cancelled as well.
2. **Two tankers hit by mines, IRGC claims** — Iran's Revolutionary
   Guard claims two tankers, one a supertanker with over 2 million
   barrels of crude, struck mines near Khasab in the Strait of Hormuz.
3. **Trump tariffs: markets rebound** — Global markets rebound after
   Washington's tariff salvo on 14 partners proves milder than feared;
   Europe's STOXX 600 jumps 1.6%.

Below the heroes: a DATE CHECK that names seven stories which are
deliberately NOT today's news (COP31 failed 22 Nov, Shenzhou-24 launched
25 Nov, the Cairo tanker blast 25 Nov, the Cartagena hostages freed
25 Nov, the Australia–Solomon pact 25 Nov, UK energy prices +26%
announced 25 Nov, the Huawei verdict 24 Nov), then 37 more stories,
ten stories in depth (including the flooded Bogor gold mine: 13 dead,
13 missing), a world map with ten regions, and a timeline of the day
from the Riyadh intercepts at 00:30 to the Gaza overnight toll at 20:00.

## How it is built

- `gen.py` renders `entry.png` (1024×1024, under 1 MiB) with Pillow at
  build time. It asserts every line of text fits its box, every map dot
  sits on land (point-in-polygon over seven continent polygons), dots
  stay at least 18 px apart, map labels never overlap and no dot covers
  a label, and every timeline label is short and fits.
- `main.py` is standard library only: it copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR` and verifies the copy byte for byte (size and
  SHA-256). It imports no Pillow, no numpy, nothing third-party.
- Sources: Reuters, AP, BBC, CNN, NPR, UKMTO, ONS, FCC.

## Run

```sh
python3 gen.py            # rebuild entry.png
python3 main.py           # copy entry.png into out/
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Licence

MIT — see `LICENSE`.
