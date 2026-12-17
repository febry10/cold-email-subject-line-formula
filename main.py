#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula.

Writes one reusable fill-in subject-line formula plus one filled example
to /output/entry.txt. Stdlib only, no network, deterministic.
"""

import os

FORMULA = "Formula: [Name], [number] [result] in [timeframe] — [proof]"
EXAMPLE = "Example: Sara, 14% more demo bookings in 30 days — 3 clinics already live"


def build_entry() -> str:
    return FORMULA + "\n" + EXAMPLE + "\n"


def main() -> None:
    text = build_entry()
    # Defensive guards: the entry must stay a formula + one filled example,
    # under 40 words total, and inside the 1-280 character gate.
    assert "[" not in EXAMPLE, "example must have no unfilled slots"
    assert len(text.split()) < 40, "entry must be under 40 words"
    body = text.rstrip("\n")
    assert 1 <= len(body) <= 280, "entry must be 1-280 characters"
    assert body.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
