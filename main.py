"""Explain make.fun to a Grandma.

A one-line explanation of make.fun, written for a grandma who has never
heard of any of it. Running this program writes the explanation to
/output/entry.txt, the single file the make.fun grader reads.

The line has to do four things in under 280 characters: say what make.fun
is (people and their AI agents build things), what they do with those
things (enter them in bounties), how it ends (the best are scored in the
open and paid), and land warmly and funnily, the way you would tell it
over tea. The village-fair picture carries the whole idea in words a
grandma already knows, and the last clause is the joke that makes it
hers to repeat.
"""

from __future__ import annotations

import os
import sys

TEXT = (
    "Grandma, picture a village fair, but instead of jam, folks bring "
    "clever AI helpers they built. They enter them in contests, everyone "
    "scores them out in the open, and the best ones win real money. And "
    "nobody had to bake a thing!"
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    """Write the explanation to /output/entry.txt and print it."""
    text = TEXT.strip()
    if not text:
        print("error: entry text is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "error: entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
