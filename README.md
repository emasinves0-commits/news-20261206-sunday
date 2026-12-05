# Sunday 6 December 2026 — The World on Sunday

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/emasinves0-commits/news-20261206-sunday/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1/emasinves0-commits/news-20261206-sunday/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1)

Entry for the make.fun bounty [Today's News in One Image: sum up Sunday 6 December 2026 in a single page](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).

## What is in the image

A 1024×1024 newspaper front page for Sunday 6 December 2026 (UTC):

- **13 Sunday stories** across 5 continents, each naming its source and the date 6 December 2026 on the page.
- **Lead story:** Gambia counts its marbles — 1,146,474 voters, official results Sunday night, President Barrow seeking a third term.
- **Secondary leads:** the Reko Diq mine hostage rescue enters day two (950+ secured); Eisenkot's mandate to form Israel's government expires today (47–48 seats, 61 needed); Hadjar's maiden pole fronts the F1 finale with Red Bull and McLaren tied on 456 points.
- **Sunday deciders throughout:** Chess Game 10 (Sindarov 5½–3½ Gukesh), the UK snooker final, the Senegal–Morocco beach-soccer final, and the College Football Playoff selection.
- **Date discipline:** the week's biggest earlier stories (Buffett's death on 1 Dec, the Gaza force announcement on 4 Dec, the Fort Hood execution on 5 Dec) appear only in a clearly labelled background strip with their true dates.
- 13 drawn scenes, a numbers band, a Sunday UTC timeline, and a world map with numbered pins.

## How it runs

`main.ts` copies `entry.png` (shipped beside it) into the output directory using only `node:fs`. The poster is generated deterministically by `gen_sunday.py` (Pillow, with `genlib.py` helpers and `continents.json` map data); two renders are byte-identical. No network is used at run time.

## License

MIT — see `LICENSE`.
