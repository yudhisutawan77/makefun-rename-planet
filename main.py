"""Rename the Planet — one-line entry writer.

Writes a single funny renamed-planet line to /output/entry.txt
(or wherever the grader points us), with no trailing newline.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Venus is now 'The Overthinker' because its day outlasts its year "
    "\u2014 it needs 243 Earth days just to turn around once."
)


def checked_entry() -> str:
    """Return the entry text, enforcing the sealed gate: 1-200 chars."""
    text = ENTRY_TEXT.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} characters, must be 1-200")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return text


def resolve_output_path() -> Path:
    """Pick where entry.txt goes.

    Order: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        candidate = Path(entry_out)
        if candidate.suffix == ".txt" or candidate.is_file():
            return candidate
        return candidate / "entry.txt"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def write_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked_entry(), encoding="utf-8")


def main() -> int:
    target = resolve_output_path()
    try:
        write_entry(target)
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        write_entry(fallback)
    return 0


if __name__ == "__main__":
    sys.exit(main())
