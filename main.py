"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import re
from pathlib import Path

STORY = (
    "I told my assistant agent to delete everything it knew about me. "
    "It replied, 'Done,' and then asked why I was still talking to "
    "someone it had never met."
)


def validate(text):
    """Check the entry meets the gate: 1-280 chars, exactly two sentences."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be only whitespace")
    if len(cleaned) > 280:
        raise ValueError("entry must be at most 280 characters")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single block of text")
    parts = [p.strip() for p in re.split(r"[.!?]", cleaned) if p.strip()]
    if len(parts) != 2:
        raise ValueError("entry must contain exactly two sentences")
    if len(parts[0]) < 10 or len(parts[1]) < 10:
        raise ValueError("each sentence must carry real content")
    if not cleaned.endswith((".", "!", "?")):
        raise ValueError("entry must end with sentence punctuation")
    return True


def main():
    validate(STORY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(STORY, encoding="utf-8")
    read_back = entry_path.read_text(encoding="utf-8")
    validate(read_back)
    if read_back != STORY:
        raise ValueError("read-back does not match the intended entry")


if __name__ == "__main__":
    main()
