"""Copy the judged entry text to the make.fun output directory.

Reads entry.txt from the repository root, checks it against the
competition gate (UTF-8 text, 1 to 240 characters, not whitespace only),
and writes it byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only: os, sys, pathlib.
"""

import os
import sys
from pathlib import Path

ENTRY_FILENAME = "entry.txt"
OUTPUT_FILENAME = "entry.txt"
MAX_ENTRY_LENGTH = 240


def validate_entry(text: str) -> str:
    """Check the entry against the competition gate.

    Returns a specific error message when the gate fails, or an empty
    string when the entry is valid.
    """
    if not 1 <= len(text) <= MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(text)} characters, "
            f"must be 1-{MAX_ENTRY_LENGTH}"
        )
    if not text.strip():
        return "entry is only whitespace"
    if "\n" in text.strip():
        return "entry must be a single line"
    return ""


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / ENTRY_FILENAME
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"error: {ENTRY_FILENAME} not found in repo root", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print(f"error: {ENTRY_FILENAME} is not valid UTF-8", file=sys.stderr)
        return 1

    gate_error = validate_entry(text)
    if gate_error:
        print(f"error: {gate_error}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = Path(out_dir) / OUTPUT_FILENAME
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
