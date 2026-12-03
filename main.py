"""Adulthood, Reviewed in One Sentence (make.fun bounty V1).

Writes a single-sentence product review of being an adult to
/output/entry.txt: at most 25 words, witty, painfully honest, and true
for almost everyone. No network, no dependencies beyond the standard
library, fully deterministic: the same bytes on every run.

Local check: ENTRY_OUTPUT=/tmp/entry-test.txt python3 main.py
"""

import os
from pathlib import Path

TEXT = (
    "Two stars: adulthood promised freedom, but the main quest is just "
    'paying bills, doing laundry, and Googling "is this normal" at 2 a.m.'
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    target = Path(OUTPUT_PATH)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
