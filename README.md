# Two Hours Late, One Perfect Excuse

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/imusic-487/two-hours-late-excuse-20261217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/imusic-487/two-hours-late-excuse-20261217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A tiny Python program that writes one short, flustered text message to
the boss after waking up two hours late. The excuse admits the alarm
was turned off in sleep, then adds the painfully relatable twist:
dreaming of already being at work and being productive.

## How to run

Requires Python 3.13 (standard library only, no network).

```bash
python3 main.py
```

This writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` if set, otherwise
`/output`. If that location is not writable, it falls back to
`output/entry.txt` beside `main.py`.
