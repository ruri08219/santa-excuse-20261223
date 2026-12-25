"""Santa's funniest excuse for delivering the wrong gift.

Writes one funny line in English to /output/entry.txt: Santa
blames the elves, who pack by weight rather than by wish, so
the goldfish ended up with the grand piano and the kid gets
the bowl. The line is 120 characters, inside the 1-200 limit,
and is written as UTF-8. Falls back to ./output/entry.txt
when /output is not writable (local test).
"""

import os

LINE = (
    "Ho ho, sorry, kiddo! The elves pack by weight, not by wish "
    "\u2014 so your goldfish got the grand piano, and you get the bowl."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
