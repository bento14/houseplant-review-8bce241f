#!/usr/bin/env python3
"""Write the one-line houseplant performance review to /output/entry.txt."""
import os

ENTRY = (
    "Overall rating: needs improvement \u2014 the plastic fern got the "
    "sunny windowsill and Sunday waterings; I got leftover tea, "
    "eleven dry days, and a pep talk in March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
