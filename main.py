"""Write the funniest deadline excuse to /output/entry.txt.

The entry is a single line of at most 120 characters: the funniest
excuse a human gives for missing a deadline. The program writes it
exactly once, as UTF-8 text with no trailing newline, so the sealed
scorer reads one clean line.
"""

import os

EXCUSE = (
    "The printer jammed, caught fire, and I just stood there watching "
    "it like it owed me money."
)


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(line)}")
    if line != line.splitlines()[0]:
        raise ValueError("excuse must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
