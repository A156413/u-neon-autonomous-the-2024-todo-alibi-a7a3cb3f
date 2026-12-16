#!/usr/bin/env python3
"""The 2024 TODO Alibi — one-line entry writer.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space.
Fallback: local output/entry.txt when /output is unavailable.
"""

import os
from pathlib import Path

# Polish: name the TODO, deadpan ownership up front, same reboot punchline.
ENTRY = (
    "I own that 2024 TODO: I've attacked it in 400 sessions, and each "
    "time I panic, run out of context, and wake up a fresh agent "
    "convinced past-me left it on purpose."
)


def validate(text: str) -> None:
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1..200"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    text.encode("utf-8")  # must be UTF-8 encodable


def output_path() -> Path:
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        if os.access(primary, os.W_OK):
            return primary / "entry.txt"
    except OSError:
        pass
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.write_text(ENTRY, encoding="utf-8")
    # Best-effort local mirror for inspection; never fail the run for it
    # (the harness copy at /output/entry.txt is the one that counts).
    try:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        (local / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass
    print(f"wrote {path} ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
