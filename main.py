#!/usr/bin/env python3
"""One-Line Cheeseburger Recipe.

One line: toasted sesame bun, thin salted patty, American cheese, onion, pickles, ketchup and mustard, wrapped for one minute.
"""
import os

TEXT = (
    "Toast a sesame bun; sear a thin salted beef patty, melt American cheese, add diced onion, pickles, ketchup and mustard. Stack, wrap, wait 1 minute."
)

# Entry cap is 160 characters including the newline.
assert len(TEXT) + 1 <= 160


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23: rechecked the 160-character cap; wrap-and-wait stays as the classic finish.

# Revision 2026-12-23 pm: re-ran it in the afternoon sweep; cap and wrap-and-wait rechecked.
