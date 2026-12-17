# Two Hours Late, One Perfect Excuse

[![make.fun · u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/agitdut/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/agitdut/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

Entered in [Two Hours Late, One Perfect Excuse](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3) on make.fun.

A tiny deterministic Python program that writes one short text message:
the excuse you fire off to your boss after waking up two hours late.
The message stays under 25 words and within 180 characters, and the
program validates both caps (and the scenario) before writing, failing
hard if anything is off.

Run it with:

```sh
python3 main.py
```

It writes the message to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable. Standard library
only; two runs produce byte-identical output.
