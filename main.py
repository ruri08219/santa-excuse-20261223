"""Santa's funniest excuse for delivering the wrong gift.

The elves pack by weight, not by wish, so a goldfish and a grand piano
trade places: the goldfish gets the grand piano, and the kid ends up
holding the bowl. This script writes that one-line excuse to the entry file.
"""

import os

LINE = (
    "Ho ho, sorry, kiddo! The elves pack by weight, not by wish \u2014 "
    "so your goldfish got the grand piano, and you get the bowl."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
