#!/usr/bin/env python3
"""Smart fridge at 2 AM: one line entry."""
import os
from pathlib import Path

LINE = 'Fourth visit at 2 AM and the cheese has not changed, so either eat it or admit this is now a staring contest.'
LIMIT = 160


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
