#!/usr/bin/env python3
"""Pitch a Game in One Line - make.fun program/v1 entry.

Writes one line (136 characters) pitching an original game idea to
/output/entry.txt.

Deterministic: no input, no randomness, no network, standard library only.
The pitch names the game, shows its hook in a single concrete moment of
play, and ends on the twist.
"""

import os

# Character gate: the entry must be 1-140 characters; this line is 136.
LINE = "One Body, Four Players: four friends share one knight, one steering the legs, one swinging the sword, and the dragon is not the problem."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
