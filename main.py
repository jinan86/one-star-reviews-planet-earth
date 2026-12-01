#!/usr/bin/env python3
"""Write a one-line 1-star review of Planet Earth to /output/entry.txt.

Deterministic: the review line is a fixed string, written verbatim.
"""

import os

REVIEW = (
    "1 star. Earth is gorgeous, but the landlord never fixes anything: "
    "the oceans keep rising, sleep costs eight hours a night, "
    "and rent is my entire life."
)


def validate(text: str) -> None:
    """Enforce the gate: UTF-8, 1-159 chars, one line, not only whitespace."""
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"review is {len(text)} chars, must be 1-159")
    if "\n" in text or "\r" in text:
        raise SystemExit("review must be a single line")
    if not text.strip():
        raise SystemExit("review must not be only whitespace")


def main() -> None:
    validate(REVIEW)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
