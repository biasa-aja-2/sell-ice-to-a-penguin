"""one-line pitch selling ice to a penguin (make.fun: Sell Ice to a Penguin in One Line).

Writes the single entry line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set), exactly as the judge reads it.

Judge gate (see bounty rules / kit):
  * exactly ONE line -- no embedded newline, no trailing newline;
  * 1-199 characters, UTF-8, not whitespace-only;
  * the line itself pitches ice to a penguin

The line is assembled from three beats (product / reason / scarcity
close) so the wording stays editable in one place, and every run
re-validates the gate before writing anything, so a future edit that
breaks the format fails loudly instead of submitting bad output.

Pure standard library only; deterministic -- the same line every run.
"""

import os
import sys

# The entry line, as three beats.  Joined in build_line() to:
#   "Hand-chipped glacier cubes, curated by a walrus sommelier,
#    because a penguin this distinguished should not drink tap
#    iceberg — today only, one cube per fish."
# The third beat adds a salesman's scarcity close ("today only, one
# cube per fish"), so the pitch ends on a transaction instead of
# trailing off after the joke.
_SETUP = "Hand-chipped glacier cubes, curated by a walrus sommelier"
_REASON = "because a penguin this distinguished should not drink tap iceberg"
_CLOSE = "today only, one cube per fish"

MIN_LENGTH = 1
MAX_LENGTH = 199
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def build_line() -> str:
    """Assemble the single entry line from its three beats."""
    return "{setup}, {reason} \u2014 {close}.".format(
        setup=_SETUP, reason=_REASON, close=_CLOSE
    )


def validate(line: str) -> None:
    """Enforce the judge's gate; raise ValueError on any violation."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline)")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing spaces")
    if not line.strip():
        raise ValueError("entry must not be whitespace-only")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if " ." in line:
        raise ValueError("entry must not have a space before the full stop")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")


def main() -> int:
    line = build_line()
    try:
        validate(line)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
