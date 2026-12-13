"""Entry for make.fun: "Bitcoin Next Friday: One Number, One Reason".

Title: Nine Red Weeks, One Green Close

One number, one mechanism. BTC sits near $47.6k after nine straight red weeks with sentiment at extreme fear; a first green weekly close into thin December books forces short covering, and $51,240 is the level that squeeze reaches before Friday. The numbers (nine weeks, a print of 7) are the verifiable anchors, not decoration.

Running this module writes exactly that line to /output/entry.txt, after
checking it is a single line of 1-160 characters (the competition
gate). The line is 141 characters.
"""

import os

ENTRY = '$51,240 by Friday: after nine red weeks and a Fear & Greed print of 7, the first green close forces shorts to cover into thin December books.'

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate_entry(text: str) -> None:
    """Check the entry against the competition gate: one line, in range, no padding."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
