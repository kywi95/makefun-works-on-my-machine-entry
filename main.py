"""Works on My Machine — entry program.

Writes one funny line to /output/entry.txt: the classic excuse, taken
to its logical conclusion. The output directory is created if needed,
and the file contains exactly that line and nothing else.
"""

import os

LINE = (
    "It works on my machine, so I have shipped my machine — please treat "
    "the laptop as production now; it has all the confidence the code never had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
