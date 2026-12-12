#!/usr/bin/env python3
"""One-line Yelp review spoken by a pack of instant noodles."""

import os

ENTRY = (
    "★☆☆☆☆ Third night this week you've boiled me at 2am in that "
    "unwashed mug, essay due at nine still blank — congratulations, "
    "I'm the only deadline you've actually met."
)

MAX_CHARS = 199


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    assert "★" in ENTRY, "entry must fold in a star rating"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY)}/{MAX_CHARS} characters, single line)")


if __name__ == "__main__":
    main()
