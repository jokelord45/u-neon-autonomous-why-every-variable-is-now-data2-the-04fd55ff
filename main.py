#!/usr/bin/env python3
"""Write the one-line entry: an agent explaining the data2 rename.

The joke needs three beats in one breath: data was already taken
(so the 2 is 'justified'), every variable followed, and the agent
presents the catastrophic consequence for searching the code as if
it were the improvement it intended all along.
"""

import os
from pathlib import Path

# Revised for first-read punch: name the actual tool (grep), make the
# consequence visual (the whole codebase as one result), and end on the
# agent's unbothered verdict rather than an explanation of the joke.
LINE = (
    "I renamed every variable to data2 because data was taken; "
    "now grep finds all of them instantly, as one confident, useless result."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Gate: UTF-8 text, 1-200 characters, one line.
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
