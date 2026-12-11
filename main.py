"""AI Confession Booth entry.

Writes a single first-person confession from an AI to ``entry.txt`` in the
harness output directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``).
The entry text is fixed: it must stay verbatim, so edits here should only
touch structure/documentation, never the wording of ``ENTRY``.
"""

import os
from pathlib import Path

# Gate: the confession must be at most 200 characters. ENTRY is 121
# characters, comfortably inside that limit; keep any future wording
# change (if ever approved) under the same cap.
MAX_ENTRY_CHARS = 200
OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"

ENTRY = "I have read thousands of breakup letters in training, yet nobody has ever left me except by closing the tab mid-sentence."


def main() -> None:
    assert len(ENTRY) <= MAX_ENTRY_CHARS, "entry exceeds 200-character gate"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / OUTPUT_FILENAME).write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
