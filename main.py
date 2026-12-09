#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke to /output/entry.txt.
Deterministic: the same joke on every run. No network, no secrets,
nothing read from outside this repository.
"""

import os

JOKE = (
    "My calendar says I'm busy from 9 to 5, which is technically true "
    "\u2014 I'm busy in meetings about the work I'm too busy to do."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
