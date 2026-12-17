"""One line: the worst advice I ever actually followed.

The advice was to wing it because confidence is everything. It was
followed at the worst possible moment — the wedding vows — and the
cost landed in a single name: the ex got thanked, out loud, in
front of everyone.
"""

import os

LINE = (
    "'Just wing it, confidence is everything' — I winged my "
    "wedding vows and thanked my ex by name."
)


def main():
    # Competition gate: one line, at most 140 characters.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
