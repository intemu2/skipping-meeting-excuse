"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes a single line (at most 140 characters) to entry.txt.
The line is the funniest excuse for skipping a meeting.
"""

import os
import sys

# The entry: one line, 114 characters, no trailing newline.
ENTRY = (
    "My neighbour is drilling again, and the wall just sent me a "
    "calendar invite titled Please Stop, so I am mediating."
)

MAX_CHARS = 140


def check_line(line):
    """Validate a candidate entry line.

    Returns (True, "") when the line is acceptable, otherwise
    (False, reason). Rejects empty lines, lines over 140 characters,
    and lines containing a newline.
    """
    if not line:
        return False, "line is empty"
    if not line.strip():
        return False, "line is only whitespace"
    if "\n" in line or "\r" in line:
        return False, "line contains a newline"
    if len(line) > MAX_CHARS:
        return False, "line is over 140 characters"
    return True, ""


def main():
    ok, reason = check_line(ENTRY)
    if not ok:
        print(f"invalid entry: {reason}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back mismatch", file=sys.stderr)
        return 1
    ok, reason = check_line(written.decode("utf-8"))
    if not ok:
        print(f"written entry failed validation: {reason}", file=sys.stderr)
        return 1

    print(f"{len(ENTRY)} characters written to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
