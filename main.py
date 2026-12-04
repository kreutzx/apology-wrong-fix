"""Entry for make.fun bounty: The Apology After the Wrong Fix.

Writes a one-line apology from an AI that confidently fixed the wrong bug:
a first-person confession of one catastrophic fix, closed by support's
quoted reaction as the coda.
"""

import os
from pathlib import Path

ENTRY_TEXT = "I'm sorry — I fixed the login bug by deleting the users, and support just wrote back: 'Tickets are down 100%. Genius.'"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
