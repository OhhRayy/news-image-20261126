# Thursday Full Edition — news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/OhhRayy/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/OhhRayy/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

A one-day newspaper front page: **"THE WORLD IN ONE DAY — THURSDAY, 26 NOVEMBER 2026"**.
**19 dated stories across 8 regions**, all first reported on Thursday
26 November 2026, drawn as a 1024×1024 front page — one big lead panel,
18 story cards, a UTC timeline strip, and a date-check audit panel.
(26 November was Thanksgiving Day in the US, so the news day was thin —
19 verified stories is the honest count, not 30.)

![Thursday Full Edition](entry.png)

## The 19 stories (all first reported Thu 26 Nov 2026)

1. **Bank of Korea raises rate to 3.25%** — East Asia. Final 2026 meeting;
   5–2 vote; 2027 growth forecast raised to 4.1%.
2. **How China got Nvidia AI chips despite US rules** — East Asia.
   Reuters explainer on export-rule gaps.
3. **Japan data-centre boom faces local backlash** — East Asia.
4. **BTS tops Melon's first Global-K Chart** — East Asia.
5. **Ukraine hits Savasleyka airbase, 5 jets struck** — Europe.
6. **"London Falling" wins Waterstones Book of the Year** — Europe.
7. **ISIL suicide bombing kills 2 in Hasakah, Syria** — Middle East.
8. **Zambia bans protests over term-limit push** — Africa.
9. **Indonesia mine flood death toll rises to 13** — SE Asia.
   UPDATE 26 Nov (the mine flooding was first reported 25 Nov).
10. **Australia set to miss 2035 emissions target** — Pacific.
    Only 48% cut projected vs the 62–70% goal.
11. **Kurtley Beale returns to Wallabies after 5 years** — Pacific.
12. **Flinders Island fire: 6 homes lost, 10% burned** — Pacific.
    UPDATE 26 Nov (the fire itself started earlier in the week).
13. **Puerto Rico court voids Luma Energy contract** — Latin America.
14. **Brazil "indignant" over new US tariff plan** — Latin America.
15. **Canada student cap tests PM Carney** — North America.
16. **King tides smash California coast on Thanksgiving** — North America.
    Pier collapses; record tides; evacuations (Thursday developments).
17. **Oil prices rise on supply worries** — Global.
18. **Asia stocks rebound as US tariffs look softer** — Global.
19. **Air cargo demand surges on AI data-centre boom** — Global.

## How it is built

- `draw.py` (Pillow, build time only) draws `entry.png` from flat shapes and
  short factual text — no photos, no network.
- `main.py` (Python standard library only) copies `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (fallback `/output/entry.png`).
  It never deletes anything — it only copies one file.
  Deterministic: two runs produce byte-identical output.
