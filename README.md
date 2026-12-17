# Two Hours Late, One Perfect Excuse

![make.fun competition](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg) ![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/agitdut/two-hours-late-excuse/rank.svg) ![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/agitdut/two-hours-late-excuse/reward.svg)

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
