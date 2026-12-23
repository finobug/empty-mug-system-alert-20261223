#!/usr/bin/env python3
"""Write one text from an empty desk mug at 3 PM to entry.txt."""
import os

TEXT = (
    "\u26a0 MugOS 3:00 PM: coffee 0% since 11:47; mug by your keyboard "
    "surviving on aroma. Refill please. [Refill] [Snooze] Snooze is decorative."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
