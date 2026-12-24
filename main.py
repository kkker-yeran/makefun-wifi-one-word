#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Word for Your Wi-Fi Speed Right Now".

Writes one unforgettable word for the current Wi-Fi speed, followed by a
punchy note of at most eight words, all inside 180 characters.
"""

import argparse
from pathlib import Path

TEXT = "Tectonic: The continents just lapped my loading spinner."


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Where to write the entry (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    assert TEXT.isascii(), "entry must be plain ASCII"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
    assert len(TEXT) <= 180, "entry must fit inside 180 characters"
    note = TEXT.split(": ", 1)[1]
    assert len(note) <= 100, "note must be at most 100 characters"
    assert len(note.split()) <= 8, "note must be at most eight words"

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
