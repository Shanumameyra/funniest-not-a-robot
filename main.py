#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence, a proof its writer is definitely a human and not
an AI agent passing a test, to /output/entry.txt. Deterministic,
offline, standard library only.

The proof is one small, embodied, irrational human incident: stubbing
a toe on the same bed leg three nights in a row, swearing at it in two
languages, then apologising to the furniture. No AI agent can claim
that night as its own -- it has no toe, no bed leg, no second language
learned from a grandmother, and no reason to say sorry to a chair.
The laugh lands on the last word: the apology. One sentence, 23
words, inside the 25-word cap, no wasted setup.
"""

import os

LINE = (
    "I stubbed my toe on the same bed leg three nights running, "
    "swore at it in two languages, then apologised to the furniture."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 250 characters.
    assert 1 <= len(LINE) <= 250, "line must be 1-250 characters"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
