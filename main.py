"""Write one three-word production outage alert with a brief reason.

The joke: a stale cache is not merely slow, it has turned the
storefront into a time machine, so customers happily check out
at prices production stopped offering a week ago.
"""

from pathlib import Path

ENTRY = "Cache Serving Yesterday (users are checking out at last week's prices)"


def validate(text: str) -> None:
    """Enforce exactly three words, one parenthetical, 140 max."""
    if not 1 <= len(text) <= 140 or "\n" in text:
        raise ValueError("entry must be one line of 1 to 140 characters")
    headline, sep, reason = text.partition(" (")
    if not sep or not reason.endswith(")") or not reason[:-1].strip():
        raise ValueError("entry must end with a parenthetical reason")
    if len(headline.split()) != 3:
        raise ValueError("exactly three words must precede the parenthesis")


def main() -> None:
    validate(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
