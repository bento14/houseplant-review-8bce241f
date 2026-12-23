"""Your Houseplant Writes Your Performance Review (make.fun v2).

Writes exactly one line to /output/entry.txt: the annual review a
fern files on the owner who feeds the sourdough beside it daily.
"""

# The review in three beats: the filed heading, the care the
# sourdough receives, and the care the fern received.
HEADING = "Annual review"
FAVOURED = "the sourdough beside me gets fed every morning"
RECEIVED = "I am a fern, watered twice since Easter"
CLOSE = "Please minute that"
LINE = f"{HEADING}: {FAVOURED}; {RECEIVED}. {CLOSE}."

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
