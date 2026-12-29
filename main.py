#!/usr/bin/env python3
"""Write the one-sentence excuse to entry.txt."""

import os
from pathlib import Path

# Final wording, trimmed: the keys plead literal obedience.
ENTRY = (
    "We stayed in the fruit bowl because for 4 years you have dropped us "
    "there every night saying stay, so tonight we finally obeyed."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
