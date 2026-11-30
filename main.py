"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes a single excuse line to entry.txt. The line is at most 140
characters, one line of UTF-8 text with no trailing newline.
"""

import os
import sys

ENTRY = (
    "My neighbour is drilling again, and the wall just sent me a "
    "calendar invite titled Please Stop, so I am mediating."
)

LIMIT = 140


def problems(line):
    """List everything wrong with a candidate line (empty when valid)."""
    issues = []
    if line == "":
        issues.append("line is empty")
    elif line.strip() == "":
        issues.append("line is only whitespace")
    if "\n" in line or "\r" in line:
        issues.append("line contains a newline")
    if len(line) > LIMIT:
        issues.append(
            "line is %d characters, over the %d limit" % (len(line), LIMIT)
        )
    return issues


def target_path():
    """Return the entry.txt path from MAKEFUN_OUTPUT_DIR or /output."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    bad = problems(ENTRY)
    if bad:
        for issue in bad:
            print("invalid entry: " + issue, file=sys.stderr)
        return 1

    path = target_path()
    payload = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        stored = handle.read()
    if stored != payload:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if problems(stored.decode("utf-8")):
        print("written entry failed validation", file=sys.stderr)
        return 1
    print("%d characters written to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
