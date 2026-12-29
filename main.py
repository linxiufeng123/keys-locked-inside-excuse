#!/usr/bin/env python3
"""Write a one-sentence excuse from the key that locked itself inside."""

import os
from pathlib import Path

SENTENCE = (
    "Yes, I locked myself in — go dig up the spare key under the doormat, "
    "since you clearly trust a fake rock more than the key that has "
    "carried this household for years."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
