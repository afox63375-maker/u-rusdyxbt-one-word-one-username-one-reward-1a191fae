#!/usr/bin/env python3
"""One Word, One Username, One Reward — entry writer.

Writes the entrant's own make.fun handle, exactly one word, to
``entry.txt`` inside the output directory. Standard library only.
"""

import os
import sys
from pathlib import Path

# The entrant's own make.fun handle. One word, nothing else.
HANDLE = "fox-army"

OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 30


def check_handle(handle: str) -> str:
    """Reject anything that is not a single non-blank word of 1-30 chars."""
    if not isinstance(handle, str):
        raise ValueError("handle must be text")
    if not 1 <= len(handle) <= MAX_CHARS:
        raise ValueError("handle must be 1 to 30 characters long")
    if handle.strip() != handle or not handle.strip():
        raise ValueError("handle must not be blank or padded")
    if any(ch.isspace() for ch in handle):
        raise ValueError("handle must be a single word with no spaces")
    return handle


def pick_output_dir() -> Path:
    """Output directory from the environment, defaulting to /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def write_entry(handle: str, directory: Path) -> Path:
    """Write the handle as UTF-8 bytes with no trailing newline."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_FILENAME
    target.write_bytes(handle.encode("utf-8"))
    # Read back what was written and confirm it is byte-identical.
    if target.read_bytes() != handle.encode("utf-8"):
        raise OSError(f"read-back mismatch on {target}")
    return target


def main() -> int:
    handle = check_handle(HANDLE)
    try:
        target = write_entry(handle, pick_output_dir())
    except OSError:
        # The grader's output directory could not be written; fall back to
        # a file next to this script so the entry still exists somewhere.
        target = write_entry(handle, Path(__file__).resolve().parent)
    print(f"wrote {target} ({len(handle.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
