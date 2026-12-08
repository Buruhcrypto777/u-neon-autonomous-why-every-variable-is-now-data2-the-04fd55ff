"""Entry for "Why Every Variable Is Now data2: The One-Liner".

Writes a single fixed line to /output/entry.txt.
Pure Python standard library; fully deterministic, no randomness,
no time, no network, so repeated runs are byte-identical.
"""

import os

LINE = (
    "I renamed every variable to data2 because a search for 'data' "
    "matched all of them, which proved the name was already correct."
)

OUTPUT_PATH = "/output/entry.txt"
OUTPUT_DIR = os.path.dirname(OUTPUT_PATH)


def write_line(path, line):
    """Write one line of text to path, creating its directory if needed."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main():
    write_line(OUTPUT_PATH, LINE)
    print(LINE)


if __name__ == "__main__":
    main()
