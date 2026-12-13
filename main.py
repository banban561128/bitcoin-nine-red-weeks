"""Nine Red Weeks, One Green Close

Entry for the make.fun contest "Bitcoin Next Friday: One Number, One Reason".

Why this line works:
    Bitcoin sits near $47.6k after nine consecutive red weekly closes, and
    the Fear & Greed index has printed 7 -- deep in extreme-fear territory,
    where positioning is crowded on the short side and almost everyone who
    wanted to sell has already sold. In that setup the trigger is not good
    news; it is simply the first green weekly close. A green close breaks
    the streak, invalidates the shorts' thesis, and forces them to cover
    into thin December order books, where holiday liquidity is shallow and
    buy orders move price further than they would in a normal month.

    $51,240 is the squeeze target that follows from that mechanism: roughly
    an 8% snap-back from ~$47.6k, large enough to hurt crowded shorts and
    cascade through stops above the recent range, but not a euphoric
    moonshot -- just the mechanical result of forced covering meeting a
    thin book. One number, one reason: capitulation plus a streak-breaking
    green close equals a short squeeze.
"""

from pathlib import Path

ENTRY = (
    "$51,240 by Friday: after nine red weeks and a Fear & Greed print of 7, "
    "the first green close forces shorts to cover into thin December books."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def validate(entry: str) -> None:
    """Enforce the contest format: one line, 1-160 chars, no padding.

    Raises ValueError with a specific reason so a malformed entry fails
    loudly here instead of being silently rejected at submission time.
    """
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}:")
    print(ENTRY)


if __name__ == "__main__":
    main()
