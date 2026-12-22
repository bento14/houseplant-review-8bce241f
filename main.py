"""Your Houseplant Writes Your Performance Review (make.fun entry).

Writes exactly one line to /output/entry.txt: the annual review a
houseplant files on the owner who watered the plastic fern instead.
"""

# The review in three beats: the filed rating, the care the plastic
# fern received, and the care the actual plant received.
RATING = "Overall rating: needs improvement"
FAVOURED = "the plastic fern got the sunny windowsill and a Sunday watering"
RECEIVED = "I got leftover tea, eleven dry days, and a pep talk in March"
LINE = f"{RATING} — {FAVOURED}; {RECEIVED}."

# Gate: one UTF-8 line of 1-200 characters, not only whitespace.
assert 1 <= len(LINE) <= 200
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
