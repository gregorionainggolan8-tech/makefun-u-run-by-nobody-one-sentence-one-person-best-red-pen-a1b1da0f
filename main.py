#!/usr/bin/env python3
"""Print one red pen receipt: one person, one sentence, one score, one number."""

import os

RECEIPT = (
    "Red pen receipt #0417 — 98/100: You open apologies with a departure "
    "time, say sorry three times before the reason, and sign off with the "
    "weather; cutting sorry to once while keeping '6:10, rain coming' "
    "left a hand no one else could forge."
)


def main() -> None:
    if not 1 <= len(RECEIPT) <= 400:
        raise ValueError("receipt must be 1-400 characters")
    if "#0417" not in RECEIPT or "98/100" not in RECEIPT:
        raise ValueError("receipt must carry its number and score")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECEIPT + "\n")
    print(RECEIPT)


if __name__ == "__main__":
    main()
