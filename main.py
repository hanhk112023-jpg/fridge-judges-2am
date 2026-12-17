"""Smart fridge group-chat entry.

The joke is built as a status report that turns into a verdict. The
setup borrows the fridge's own voice ("your fridge here") and the very
specific, relatable detail of a fourth 2 AM visit where nothing inside
has changed. The punchline lands last: what has changed is the fridge's
opinion of the visitor, and "in high definition" gives the smart
appliance a camera-eye twist that a plain fridge could not claim. One
sentence keeps the timing tight, like a single message dropped into the
family group chat.
"""

import os
import sys

ENTRY = (
    "Family, your fridge here: fourth visit at 2 AM, the leftovers "
    "have not changed, but my opinion of your life choices has, "
    "in high definition."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(line: str) -> None:
    """Verify the entry fits the format: one short ASCII sentence."""
    assert line.isascii(), "entry must be plain ASCII"
    assert "\n" not in line and line == line.strip(), "entry must be one line"
    assert len(line) <= 180, f"entry is {len(line)} chars, limit is 180"
    assert line.endswith(".") and line.count(".") == 1, "entry must be one sentence"
    for token in ("fridge", "fourth", "2 AM"):
        assert token in line, f"entry is missing {token!r}"


def main() -> int:
    self_check(ENTRY)
    try:
        with open(OUTPUT_PATH, "w", encoding="ascii") as handle:
            handle.write(ENTRY + "\n")
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError as exc:
        print(f"warning: could not write {OUTPUT_PATH}: {exc}", file=sys.stderr)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
