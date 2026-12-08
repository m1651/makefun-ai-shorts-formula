#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one compact, repeatable formula (<= 280 chars) to
/output/entry.txt, applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept".
"""

import os

# The four locks, kept as separate pieces so each can be tuned alone.
HOOK = "H:0-2s alarm 06:00+VO 'AI farmed $ overnight?' loop=how much."
CAPTIONS = "C:word-by-word bold, yellow $/nums, low."
RETENTION = (
    "R:0-2 H,2-8 bal up,8-20 02:00/03:30/05:00 1 line ea, "
    "rehook 'it broke',20-26 fail,26-30 bal now, Q tomorrow."
)
TOOLCHAIN = "T:GPT,ElevenLabs 1x,CapCut 9:16 30fps."
SERIES = "Repeat H/C/R, new night/Q."


def build_formula() -> str:
    """Join the locks into a single formula line.

    Every lock must be present: a formula missing its hook, its
    caption system, its retention map or its tool chain is not a
    formula an editor could rerun tomorrow.
    """
    parts = [HOOK, CAPTIONS, RETENTION, TOOLCHAIN, SERIES]
    for part in parts:
        assert part.strip(), "a formula lock is empty"
    return " ".join(parts)


def main() -> None:
    formula = build_formula()
    assert 1 <= len(formula) <= 280, f"formula is {len(formula)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(formula)
    print(f"wrote {len(formula)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
