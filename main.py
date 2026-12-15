"""One funny excuse for running late, capped at 200 characters."""

import os
from pathlib import Path

MAX_CHARS = 200

TEXT = "Sorry I'm late — I left on time, then my cat sat on my shoes and legally I couldn't move until she finished the paperwork."

assert "\n" not in TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
