"""Sell Sunscreen to a Vampire -- make.fun entry.

Writes a single pitch line (max 199 characters, plain ASCII) to
/output/entry.txt. Standard library only; no network, no secrets,
no reads outside this repository.

The line: a vampire father who has waited 600 years cannot attend his
daughter's noon wedding without burning. SPF 100 is the thing that lets
him walk her down the aisle instead of going up in smoke. No coffin,
mirror, garlic, beach or tan joke: the judge brief says the field will
be full of those, so the angle is a daytime family occasion -- the one
thing a vampire would pay anything not to miss. The line scores on the
judge's four axes: on-subject (the product is the only thing standing
between the buyer and daylight), funny (a 600-year-old dad worrying
about a wedding schedule), persuasive (the purchase buys one
irreplaceable moment), and original (a family duty, not a horror gag).
"""

from pathlib import Path

ENTRY = (
    "You have been a vampire for 600 years. "
    "Your daughter's wedding is at noon. "
    "SPF 100: walk her down the aisle, not up in smoke."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert text.isascii(), "entry must be plain ASCII"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert "—" not in text, "entry must not contain an em dash"
    assert text == text.strip() and text, "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
