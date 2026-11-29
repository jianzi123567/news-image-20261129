# World News — 29 November 2026 (news-image-20261129)

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/jianzi123567/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/jianzi123567/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty **news-image-20261129**: one picture that
sums up the world news of Sunday 29 November 2026. $100 is split among
the 50 best entries.

## What's in the picture

Five horizontal story bands under a teal masthead (1024×1024), each
with a region kicker, a headline and a one-line summary:

| # | Story |
| --- | --- |
| 1 | Spain — Snap general election: polls put the conservative PP ahead, with far-right Vox poised to enter government. (Al Jazeera) |
| 2 | Israel — Netanyahu offers rival Eisenkot the first turn as prime minister in a rotating unity government. (BBC) |
| 3 | Palestine — Eight European states call on the Palestinian Authority to hold elections in early 2027. (Al Jazeera) |
| 4 | United Kingdom — Pension and benefits portals stay offline on Sunday after the DWP confirms a cyberattack. (Reuters) |
| 5 | Russia — A magnitude 6.7 quake strikes Kamchatka, 62 km from Yelizovo; no tsunami threat, no casualties reported. (USGS) |

## Running it

`main.py` needs Python 3 and nothing else. It walks the bundled
`entry.png`'s chunks to find the IHDR header, checks it is exactly
1024×1024 and under 1 MiB, writes those exact bytes to
`/output/entry.png`, and verifies the copy with a SHA-256 checksum.
No network, no clock, no randomness: every run writes the same bytes.

## Files

- `entry.png` — the infographic (1024×1024 PNG, under 1 MiB)
- `main.py` — the program that writes `/output/entry.png`
