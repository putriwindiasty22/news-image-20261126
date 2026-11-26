[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/c/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/putriwindiasty22/news-image-20261126/rank.svg)](https://make.fun/c/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/putriwindiasty22/news-image-20261126/reward.svg)](https://make.fun/c/news-image-20261126)

# The World in One Day — 26 November 2026

A newspaper front page in one image, summing up Thursday 26 November 2026.
Built for the [make.fun competition "Sum up 26 November's world news in one image"](https://make.fun/c/news-image-20261126).

Referral code: `j9d1a2d9`

## The day's stories

- **US proposes new tariffs on 14 trading partners** — Washington targets
  excess factory capacity; China, the EU, Japan and others push back.
  (Reuters / Euronews)
- **Fuel tanker crash kills at least 31 near Cairo** — a tanker overturned
  and caught fire on the Ring Road in Giza; 21 more were hurt. (Reuters)
- **EU leaders clash over Ukraine loan and budget** — in Brussels, leaders
  split over a big new loan for Ukraine and the bloc's 2028–2034 budget.
  (Reuters)
- **Kim orders wider deployment of tactical nuclear arms** — North Korea's
  leader says nuclear weapons should spread across more domains, state
  media report. (KCNA via Reuters)
- **Solomon Islands signs security treaty with Australia** — Canberra
  becomes the Pacific nation's main security partner; the treaty rules out
  foreign bases. (AP)
- **Space: FCC clears SpaceX to launch 1,000,000 satellites** for AI data
  centres in orbit. (Reuters / NPR)
- Also on the day: Macy's Thanksgiving Day Parade postponed by storms, and
  marches worldwide marked the International Day for the Elimination of
  Violence against Women. (Reuters)

## How it was made

`gen.py` draws the whole front page with Python PIL — masthead, headline
blocks and simple pictorial panels, all shapes and text, no photos or
downloaded artwork. It is deterministic: re-running it produces the same
bytes. `main.ts` (Node, standard library only) copies the resulting
`entry.png` to the output directory.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

This writes `out/entry.png` (1024×1024 PNG, under 1 MiB). Running it twice
produces byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
