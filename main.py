"""Write the one-line standup alibi to /output/entry.txt.

The alibi: a laptop that spent 47 minutes updating, then rebooted
itself the moment its owner's name came up in standup — and logged
them as absent. Deterministic: the same single line on every run.

Line choice follows the winning one-liner shape for this competition type:
first-person excuse voice, one huge specific number (47 minutes), a
visceral twist at the very end ("and logged me as absent"), and a named
concrete detail (the laptop update / standup roll call).
"""

import os
from pathlib import Path

# Competition gate: the entry must be a single line of 1-159 characters.
MAX_CHARS = 159

ALIBI = (
    "Sorry I missed standup — my laptop spent 47 minutes updating, "
    "then rebooted itself the moment my name came up and logged me "
    "as absent."
)


def main() -> None:
    # Validate the competition gate before writing: one line, 1-159 chars.
    assert 1 <= len(ALIBI) <= MAX_CHARS, len(ALIBI)
    assert "\n" not in ALIBI
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ALIBI, encoding="utf-8")


if __name__ == "__main__":
    main()
