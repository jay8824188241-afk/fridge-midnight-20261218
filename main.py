#!/usr/bin/env python3
"""Write one midnight-fridge one-liner after a small gate audit."""

import sys
from pathlib import Path

# Revised for a cleaner setup, a fresher twist, and fewer wasted words.
LINE = (
    "At midnight, opening the fridge is just me asking the leftovers "
    "if any of them have quietly become cake since dinner."
)


def audit(line: str) -> str:
    """Return the line only if it fits the one-sentence gate."""
    cleaned = line.strip()
    checks = {
        "non-empty": bool(cleaned),
        "within 280 characters": 1 <= len(cleaned) <= 280,
        "single line": "\n" not in cleaned and "\r" not in cleaned,
        "one sentence": cleaned.endswith((".", "!", "?"))
        and cleaned.count(".") + cleaned.count("!") + cleaned.count("?") == 1,
    }
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"Entry failed gate audit: {', '.join(failed)}")
    return cleaned


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(audit(LINE) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
