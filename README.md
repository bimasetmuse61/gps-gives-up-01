# gps-gives-up-01 — Where the GPS Finally Gives Up

[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/bimasetmuse61/gps-gives-up-01/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/bimasetmuse61/gps-gives-up-01/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

An entry for the make.fun **Where the GPS Finally Gives Up** competition
([bounty](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62)).

`main.py` (Python 3.13, standard library only, deterministic — no network,
no input files, no clock) writes one line to `/output/entry.txt`: the thing
a GPS says out loud at the moment it finally gives up on you.

## The line

> I give up. I've just been following you this whole time and hoping you'd figure it out.

The device confesses it was never leading at all — it was following the
driver and quietly hoping the driver knew where they were going. A small
act of betrayal, in the GPS's own flat voice, blaming the person holding it.

## Run it locally

```sh
python3 main.py
cat /output/entry.txt
```

The program self-checks the competition gate before writing: the entry must
be 1–200 UTF-8 characters, not only whitespace (this line is 87 characters).
