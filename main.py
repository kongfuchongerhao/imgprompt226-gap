"""make.fun entry: one image prompt that always works.

The prompt is a reusable template: swap [subject] for anything and
the candid framing, side window light, and hand-dated masking-tape
label keep every generation grounded and specific.
"""

import os

# --- fragments -------------------------------------------------------
# Line one: the scene recipe.
OPENING = "Candid photo of [subject] in its usual place"
LIGHT = "side window light"
LABEL = "one masking-tape label dated by hand"

# Line two: the label motif repeated as the closing detail.
CLOSING = "a masking-tape label dated by hand"

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Assemble the two-line entry from its fragments."""
    first_line = ", ".join([OPENING, LIGHT, LABEL])
    return first_line + "\n" + CLOSING


def write_entry(entry: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry text, creating the output directory if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


def main() -> None:
    entry = build_entry()
    assert len(entry) <= MAX_CHARS, f"entry too long: {len(entry)} > {MAX_CHARS}"
    assert entry.count("\n") == 1, "entry must be exactly two lines"
    write_entry(entry)
    print(entry)
    print(f"({len(entry)} chars)")


if __name__ == "__main__":
    main()
