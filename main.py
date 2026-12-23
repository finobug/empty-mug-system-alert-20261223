#!/usr/bin/env python3
"""Write one text from an empty desk mug at 3 PM to entry.txt."""
import os

TEXT = (
    "\u26a0 MugOS 3:00 PM: coffee 0% since 11:47; mug by your keyboard "
    "surviving on aroma. Refill please. [Refill] [Snooze] Snooze is decorative."
)


MAX_CHARS = 160


def validate(text: str) -> bytes:
    """Return the UTF-8 encoding, rejecting text that breaks entry rules."""
    if not text:
        raise ValueError("entry text must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    encoded = text.encode("utf-8")  # raises on lone surrogates
    if encoded.decode("utf-8") != text:
        raise ValueError("entry text does not round-trip as UTF-8")
    return encoded


def main() -> None:
    encoded = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(encoded)


if __name__ == "__main__":
    main()
