"""The Midnight Toast Recipe Contest -- make.fun entry.

Writes one short toast recipe to /output/entry.txt: one thick slice
of white bread plus three ordinary pantry ingredients (crunchy peanut
butter, honey, chilli flakes) -- inside the four-ingredient limit --
with measured quantities and steps in order.
The text is a single constant: no input is read, nothing is generated
at run time, so two runs always produce byte-identical output.
"""

import os
import sys

ENTRY_TEXT = (
    "Midnight Honey-Chilli Peanut Toast\n"
    "\n"
    "Toast 1 thick slice of white bread in a dry pan over medium heat, "
    "2 minutes a side, until deeply golden and crisp at the edges. "
    "While it is still hot, spread 2 tablespoons of crunchy peanut "
    "butter edge to edge so it melts into the crumb. Drizzle "
    "1 tablespoon of honey in slow zigzags, then scatter a good pinch "
    "of chilli flakes over the top. Eat it standing in the kitchen, "
    "warm and salty-sweet, the heat building gently bite after bite."
)

MIN_CHARS = 1
MAX_CHARS = 600


def main() -> int:
    """Validate the recipe against the competition gate, then write it."""
    text = ENTRY_TEXT
    if not text.strip() or not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            "entry out of gate: %d chars (must be %d-%d)"
            % (len(text), MIN_CHARS, MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
