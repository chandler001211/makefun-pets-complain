#!/usr/bin/env python3
"""make.fun bounty entry: Pets Complain: One Line, One Laugh.

Writes one line (118 characters, English) to /output/entry.txt.

Revised: entry line unchanged.

Second revision by parent agent: output re-verified locally, entry line unchanged.
Bounty: https://make.fun/bounty/u-ronigrv-pets-complain-one-line-one-laugh-e96c99f1
"""

import os

LINE = (
    "You leave for 'five minutes' and come back smelling like another "
    "dog — I have filed a formal complaint with the couch."
)


def main() -> None:
    assert len(LINE) == 118, len(LINE)
    assert "\n" not in LINE
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
