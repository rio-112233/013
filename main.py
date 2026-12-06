#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single vivid line (<=280 chars) promoting Indonesia to the
world into /output/entry.txt (or $MAKEFUN_OUTPUT_DIR when set).
"""

import os

LINE = (
    "Wake to mist over Bromo's crater, eat rendang still warm from a Padang "
    "kitchen while gamelan drifts past, and by sunset stand barefoot on a "
    "Raja Ampat beach where the water is so clear your shadow swims beside "
    "you \u2014 come once, and you\u2019ll never want to leave."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {path} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
