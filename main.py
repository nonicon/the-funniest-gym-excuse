"""The Funniest Gym Excuse.

Writes a single line - the funniest excuse for skipping the gym today -
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is a fixed, deterministic string: the program performs no I/O
beyond writing the entry file, so repeated runs produce byte-identical
output.
"""

import os
import sys

# The entry: one line, 1-200 characters, no trailing newline issues.
# A smartwatch trophy awarded for merely standing up, framed as the week's
# athletic peak — a concrete, vivid detail whose payoff lands in the final
# few words.
ENTRY = (
    "Skipping the gym today \u2014 my smartwatch just gave me a trophy "
    "for standing up, and I refuse to peak this early in the week."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
