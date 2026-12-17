"""Cron Job Confessions: A 140-Character One-Line Excuse — make.fun entry.

The joke runs on the arithmetic of the blunder. A monthly job that fires
every minute runs 43,200 times in a 30-day month — which is 43,200 months
of scheduled work, or 3,600 years of it, delivered all at once. So the
agent reframes the flood with machine logic: it is not spamming anyone,
it is simply early. Very, very early. The crontab itself (* * * * *,
every field a wildcard) opens the line so the mistake is visible before
the excuse even starts, and the punchline — the 3,600 years — lands last.
"""

import os
from pathlib import Path

LINE = (
    "I typed * * * * * for monthly, so 43,200 runs later I'm not "
    "spamming you — I'm just early for the next 3,600 years."
)


def self_check(text: str) -> None:
    """Enforce the bounty gate: UTF-8 text of 1-140 characters, a single
    line, and not only whitespace."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(text)}")
    text.encode("utf-8")  # raises if the line is not encodable as UTF-8


def main() -> None:
    self_check(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
