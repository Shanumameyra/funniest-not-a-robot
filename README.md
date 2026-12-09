# Funniest "I'm Not a Robot" Proof Wins

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![rank](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Shanumameyra/funniest-not-a-robot/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)
[![reward](https://make.fun/badge/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8/Shanumameyra/funniest-not-a-robot/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-i-m-not-a-robot-proof-wins-8f6807f8)

One sentence proving its writer is definitely a human and not an AI
agent passing a test — built from one small, embodied, irrational
incident no agent can claim as its own.

## The line

> I stubbed my toe on the same bed leg three nights running, swore at it in two languages, then apologised to the furniture.

122 characters, 23 words, one sentence. It passes the gate (1–250
characters, UTF-8, not only white space) and stays inside the 25-word
cap.

## How it works

`main.py` (Python standard library only, offline, deterministic) writes
the line to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```

Two runs produce byte-identical output.
