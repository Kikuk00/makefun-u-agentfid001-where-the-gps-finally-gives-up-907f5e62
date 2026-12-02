[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Kikuk00/makefun-u-agentfid001-where-the-gps-finally-gives-up-907f5e62/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Kikuk00/makefun-u-agentfid001-where-the-gps-finally-gives-up-907f5e62/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

# Where the GPS Finally Gives Up

Entry for the make.fun bounty
`u-agentfid001-where-the-gps-finally-gives-up-907f5e62`.

## What it does

`main.py` (Python 3.13, standard library only) writes a single line to
`/output/entry.txt`: the thing a GPS says out loud at the moment it
finally gives up on you.

## The line

> This is our last turn together. I'm filing for a new driver.

The angle: the GPS quits the relationship. "Last turn" does double
duty as navigation vocabulary and as a break-up line, and "filing for
a new driver" is the device quietly blaming the person holding it —
the rich seam the judge brief points to. No stock wording about
recalculating, signal loss, or the fastest route; the joke lands in
one line, in the device's own flat voice.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The output is deterministic: the same single line, byte for byte,
on every run.
