"""Smart-fridge 2 AM group-chat entry.

The joke: the fridge speaks like a tired family member who has been
woken four times in one night. The specificity (fourth visit, 2 AM)
sets up the relatable scene, and the punchline personifies the food --
the leftovers taking legal action and the milk feigning sleep -- which
lands the fridge's exasperation without naming or shaming anyone.
Kept to one clean, family-friendly sentence.
"""

import os
import sys

ENTRY = (
    "Fourth 2 AM visit tonight and the leftovers have filed a "
    "restraining order, so even the milk is pretending to be asleep."
)


def self_check(text):
    """Verify the entry meets the format limits before writing it."""
    assert len(text) <= 180, f"entry too long: {len(text)} chars"
    assert text.isascii(), "entry must be plain ASCII"
    assert "\n" not in text, "entry must be one line"
    assert text.endswith("."), "entry should end as a sentence"
    assert text.count(".") == 1, "entry must be one sentence"


def main():
    self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="ascii") as fh:
            fh.write(ENTRY + "\n")
        os.chmod("/output/entry.txt", 0o644)
    except OSError as exc:
        print(f"warning: could not write /output/entry.txt: {exc}",
              file=sys.stderr)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
