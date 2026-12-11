"""Writes one honest "restart required" popup to entry.txt.

The setup is the button everybody presses. The popup takes "Remind Me Later" at
its word and picks the one moment nobody could forget, so the worst detail of
the interruption is also the last thing read.
"""

import os
from pathlib import Path

MAX_CHARS = 199

POPUP = (
    "Restart required to install updates. You clicked Remind Me Later 23 times, "
    "so we waited for a time you'd remember: "
    "11:58 p.m., thesis due at midnight, 40 unsaved tabs."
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
