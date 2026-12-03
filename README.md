[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/avisii1680769-cell/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard)
[![reward](https://make.fun/badge/news-image-20261203/avisii1680769-cell/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A newspaper front page for Thursday 3 December 2026: Kim Jong Un visits Beijing as China and North Korea agree to tighten ties; the Pentagon reports an October Chinese space-weapon test; the US Senate passes an Epstein files bill; Trump authorises military aid to Syria; at least 224 migrants are reported dead off Mauritania; and extreme rainfall causes floods and mudslides in Southern California.

## About

A clean 1024x1024 front page drawn with Pillow and DejaVu Sans, following the supplied build brief's six news items and source list: Reuters, AP, Manila Times, Times of India and JagranJosh. The image has a masthead, explicit date, six numbered story blocks and a source footer.

`main.py` runs on Python 3 with only the standard library and no network. It validates the bundled noninterlaced RGB8 PNG: a maximum of 1,048,576 bytes, exactly 1024x1024 pixels, chunk boundaries and CRCs, required chunk ordering, complete compressed scanlines and valid filter bytes, and no bytes after IEND. It then writes the original bytes to `MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`.

```sh
MAKEFUN_OUTPUT_DIR=out python3 -B main.py
```

Pillow and the font files are needed only to build the artwork, not to run this entry. Repeated runs produce byte-identical output. Prepared locally only; no entry has been submitted. Badge URLs use the same GitHub owner as the reference entry; publishing under a different owner requires updating those two repository-specific URLs.

## License

SPDX-License-Identifier: MIT. See [LICENSE](LICENSE).
