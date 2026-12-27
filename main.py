"""Monday Ate My Alarm: Your Funniest One-Line Excuse.

Writes one original funny excuse line for a disastrous Monday morning
to /output/entry.txt, falling back to ./entry.txt when needed.
"""

import os

ENTRY = (
    "Sorry I'm late: my alarm filed for divorce, my keys are in "
    "witness protection, and my patience never showed up for the hearing."
)


def self_check() -> None:
    """Verify the entry is one line within the limit and hits its beats."""
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) + 1 <= 160, "entry plus newline exceeds 160 characters"
    lowered = ENTRY.lower()
    for beat in ("alarm", "keys", "patience"):
        assert beat in lowered, f"missing required beat: {beat}"


def main() -> None:
    self_check()
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
