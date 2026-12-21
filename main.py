"""Funniest Excuse for Sleeping Through Your Alarm.

Writes exactly one short line to entry.txt in $MAKEFUN_OUTPUT_DIR
(falling back to /output), then reads it back and asserts an exact
match: no trailing newline, length between 1 and 140 characters.
"""

import os
from pathlib import Path

LINE = "It went off all 312 times, but in the dream I was its manager and signed off on the snooze."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE, f"entry.txt mismatch: {written!r} != {LINE!r}"
    assert "\n" not in written, "entry.txt must be a single line with no newline"
    assert 1 <= len(written) <= 140, f"line length {len(written)} outside 1-140"

    print(written)
    print(f"{len(written)} chars")


if __name__ == "__main__":
    main()
