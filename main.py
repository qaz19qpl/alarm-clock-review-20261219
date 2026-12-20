#!/usr/bin/env python3
"""Write a one-line alarm clock review to /output/entry.txt."""

import os

REVIEW = (
    "5 stars: it glows with judgment all night, screams at 6:30 like a "
    "debt collector, then rents me mercy nine snooze-minutes at a time."
)


def main() -> None:
    # The gate accepts 1 to 140 characters of UTF-8 text.
    if not 1 <= len(REVIEW) <= 140:
        raise ValueError(f"review is {len(REVIEW)} characters, over the limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    print(REVIEW)


if __name__ == "__main__":
    main()
