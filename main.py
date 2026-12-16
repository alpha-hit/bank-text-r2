"""2 A.M. Bank Text one-liner, round 2 polish.

Brief: one text from a bank account to its owner at 2 A.M. after an
impulse purchase, under 180 characters, in the account's own voice.
Judge weighs comedic punch first, then specificity, then surprise.
Gate: /output/entry.txt must be UTF-8 text of 1 to 179 characters.

Round 1 ranked 439 of 3372 with a self-incriminating-purchase angle,
so round 2 keeps that energy but changes the purchase, amount, time
and twist, and tightens the wording.

Original variants drafted this session:
1. "2:06 AM fraud check: $92.17 for a trophy engraved 'World's
   Okayest Spender,' shipped to your door. Balance $18.44.
   Investigation closed -- it's already accurate."
   CHOSEN: the engraving plus shipping to the owner's door makes the
   purchase self-incriminating evidence, the fraud-check framing is
   pure bank voice, every figure is concrete, and the last clause
   turns the trophy into the verdict on the purchase itself.
2. "2:13 AM: $39.95 for a mug reading 'I Make Great 2 A.M.
   Decisions.' Balance $52.10. It arrives Thursday to judge you in
   person, since I can't."
   Rejected: slogan mugs are a familiar impulse buy and the judging
   twist, while cute, needs the account to explain its own limits.
3. "2:11 AM: $86.40 to a pet psychic who said your cat 'needs
   space.' Balance $112.18. I froze the card; the cat just sent a
   thank-you note."
   Rejected: pet-psychic and freeze-the-card beats are well worn,
   and the cat's note steals the punch from the account's voice.
"""

import os
from pathlib import Path

ENTRY = (
    "2:06 AM fraud check: $92.17 for a trophy engraved 'World's "
    "Okayest Spender,' shipped to your door. Balance $18.44. "
    "Investigation closed \u2014 it's already accurate."
)


def output_path() -> Path:
    """Return where the grader expects the entry text.

    The harness names the output directory in OUTPUT_DIR and the
    judged file is entry.txt inside it; /output is the default.
    """
    out_dir = os.environ.get("OUTPUT_DIR") or os.environ.get(
        "OUTPUT", "/output"
    )
    return Path(out_dir) / "entry.txt"


def check_entry(text: str) -> str:
    """Hold the line to the gate: one line, 1 to 179 characters."""
    if not 1 <= len(text) <= 179:
        raise ValueError(f"entry is {len(text)} characters")
    if "\n" in text or not text.strip():
        raise ValueError("entry must be one non-blank line")
    return text


def main() -> None:
    check_entry(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
