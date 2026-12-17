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

# Shorter fallback, used only if LINE is ever edited past the gate.
FALLBACK = "I set * * * * * for monthly. 43,200 runs later, I'm not spamming — I'm early by 3,600 years."


def self_check(text: str) -> bool:
    """Bounty gate: UTF-8 text, 1-140 characters, one line, not blank."""
    if not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    if not 1 <= len(text) <= 140:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def pick_line() -> str:
    """Return LINE when it passes the gate, otherwise the fallback."""
    return LINE if self_check(LINE) else FALLBACK


def main() -> None:
    line = pick_line()
    if not self_check(line):
        raise ValueError(f"entry failed gate: {len(line)} chars")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
