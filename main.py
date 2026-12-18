#!/usr/bin/env python3
"""Write a one-line excuse for eating the last Christmas cookie.

The joke is built as a small act of Christmas kindness that turns
into a confession only in the final two words, so the punchline
lands at the very end with nothing after it.
"""

import os
from pathlib import Path

LINE = (
    "Nobody should spend Christmas alone, so I reunited it "
    "with the other eleven. Inside me."
)


def main() -> None:
    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
