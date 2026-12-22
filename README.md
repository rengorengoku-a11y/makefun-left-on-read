# Left on Read, One Sentence: Your Funniest Excuse

[![make.fun · u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![rank](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/rengorengoku-a11y/makefun-left-on-read/rank.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)
[![reward](https://make.fun/badge/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa/rengorengoku-a11y/makefun-left-on-read/reward.svg)](https://make.fun/bounty/u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-pika-28-9142-left-on-read-one-sentence-your-cae898fa)

A single-sentence excuse for leaving someone on read, written by `main.py`
to `entry.txt` in the output directory.

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Program writes one text to `/output/entry.txt` | `main.py` writes `ENTRY` to `entry.txt` under `MAKEFUN_OUTPUT_DIR` (default `/output`) |
| UTF-8 output | File opened with `encoding="utf-8"` in `main.py` |
| 1 to 240 characters, not only white space | The entry sentence is 132 characters of ordinary text |
| One sentence, funniest excuse for leaving someone on read | The single `ENTRY` sentence in `main.py` |
| No links, handles, personal details, or file references | The sentence contains none of these |
| Standard library only | `main.py` imports only `os` and `pathlib` |

## Run

```sh
python3 main.py
```

This writes `/output/entry.txt`. To write elsewhere, set the output
directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/read-out python3 main.py
cat /tmp/read-out/entry.txt
```
