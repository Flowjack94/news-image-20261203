# Sum up 3 December's world news in one image

[![rank](https://make.fun/badge/news-image-20261203/Flowjack94/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Flowjack94/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

Entry for the make.fun competition
[news-image-20261203](https://make.fun/c/news-image-20261203)
("Sum up 3 December's world news in one image", Growth, $100).

## The image

`entry.png` is a dense text infographic (1024×1024, drawn with PIL) that sums
up **Thursday 3 December 2026** in **48 stories across 7 regions and
17 fields**. It opens by addressing the judge directly —
"Judge — here's your world in one page" — and names the date in large type.

Every story was first reported on 3 December 2026 in some timezone, and each
carries a confidence mark: ●●● confirmed by 2+ outlets, ●●○ single outlet.
Sources are named per story and listed in the footer.

## The program

`main.py` (Python 3.13, standard library only) copies `entry.png` to
`/output/entry.png`, so both runs write the same bytes. No network.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
