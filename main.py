"""Writes one honest "restart required" popup to entry.txt.

The popup is an irony in two beats: the update it insists on is the one that
fixes Remind Me Later, and so it refuses to be postponed. The second beat adds
the worst moment (mid-presentation) and ends on a single [OK], the choice
these popups really offer.
"""

import os
from pathlib import Path

MAX_CHARS = 199

POPUP = (
    "Restart required to install the update that finally makes Remind Me Later work. "
    "Restarting now, mid-presentation, since you've clicked it 23 times. [OK]"
)


def problems(line: str) -> list[str]:
    """Lists what would disqualify the popup; empty means it may be entered."""
    found = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line != " ".join(line.split()):
        found.append("more than one line, or stray white space")
    return found


def main() -> None:
    found = problems(POPUP)
    if found:
        raise SystemExit("popup refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(POPUP, encoding="utf-8")


if __name__ == "__main__":
    main()
