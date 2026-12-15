"""The Honest Excuse — one-line entry writer (v2).

Writes the excuse line to entry.txt inside $MAKEFUN_OUTPUT_DIR,
falling back to the current directory when the variable is unset
or empty. Output is a fixed string, so repeated runs are
byte-identical.
"""

import os

LINE = (
    "At 4 I told you 'nearly done', then actually opened the "
    "spreadsheet: 14 tabs, one red cell saying 'DO NOT TOUCH "
    "\u2014 Dave'. I spent the deadline obeying Dave. Dave left "
    "in 2022. I've been managed by a cell all week."
)


def output_path() -> str:
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not out_dir:
        out_dir = os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
