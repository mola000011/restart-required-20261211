#!/usr/bin/env python3
"""Restart Required — one honest update notice (1-199 chars, one line)."""
import os

TEXT = (
    "Restart required: this update fixes nothing you'll notice, moves one "
    "button two pixels left, and will ask again tomorrow. Your half-written "
    "email has been notified of its sacrifice."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 199, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
