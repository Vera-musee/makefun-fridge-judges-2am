#!/usr/bin/env python3
"""Late-night fridge judgement, condensed to one sentence."""
import os
from pathlib import Path

VERDICT = "Fourth visit at 2 AM and the cheese has not changed, so either eat it or admit this is now a staring contest."
MAX_CHARS = 160


def validate(sentence):
    """Reject anything blank, overlong, multiline, or unpunctuated."""
    assert sentence.strip(), "sentence is blank"
    assert len(sentence) <= MAX_CHARS, "sentence is too long"
    assert sentence.count("\n") == 0, "sentence spans lines"
    assert sentence.endswith("."), "sentence needs a final period"
    return sentence


def destination():
    """Resolve where entry.txt belongs from the environment."""
    raw = os.getenv("OUTPUT_DIR") or os.getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(raw)


def run():
    text = validate(VERDICT)
    target_dir = destination()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_dir.joinpath("entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    run()
