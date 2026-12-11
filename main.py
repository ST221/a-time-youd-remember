"""Writes one honest "restart required" popup to entry.txt.

The popup admits three things in order: it timed itself for the moment work
began, its promise to restore the tabs has never once been kept, and the choice
it offers is between restarting now and restarting slightly later. The fake
choice comes last, so the line ends on the two buttons everybody has seen.
"""

import os
from pathlib import Path

MAX_CHARS = 199

POPUP = (
    "Restart required. We waited until you finally started working. "
    "Your 40 unsaved tabs will be restored afterward (we have never once done this). "
    "[Restart now] [Restart in 5 minutes]"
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
