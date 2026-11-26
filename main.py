#!/usr/bin/env python3
"""One Line, One Laugh -- make.fun bounty entry.

Writes a single original funny line to /output/entry.txt.

Deterministic: no randomness, no network access, no reading of any
file outside this repository. The program writes only to
/output/entry.txt and creates no files inside the repository.
"""

import os

ENTRY = "I told my smart speaker my biggest secret, and now my ads know things my best friend doesn't."

# Single output location: the grader reads /output/entry.txt.
OUTPUT_PATH = os.path.join("/output", "entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
