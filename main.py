"""The Honest Excuse — one line for make.fun.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Priya — I marked it 'in progress' at 9:12 Tuesday morning, "
    "believed my own update by Wednesday, and only met the actual work "
    "at 4:58 on Friday, like a stranger."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
