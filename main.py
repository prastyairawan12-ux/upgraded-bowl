#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Pack, One Seriously Upgraded Bowl".

Writes the chosen one-line entry to /output/entry.txt as UTF-8,
enforcing the 1-1000 character gate and verifying the file afterwards.

The entry line is byte-for-byte fixed: do not edit ENTRY_LINE.
"""

import os
import sys

# The exact entry line. Must stay byte-for-byte identical, including the
# em-dash (U+2014). The line has no leading/trailing whitespace and no
# trailing newline; the output file must contain exactly these bytes.
ENTRY_LINE = (
    "One pack of instant noodles, one egg, and a handful of greens "
    "\u2014 five minutes later it is no longer instant food, it is a "
    "restaurant bowl that happens to live in my kitchen."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 1000


def fail(message: str) -> "SystemExit":
    """Return an exit error with a clear, actionable message."""
    return SystemExit(f"error: {message}")


def validate_entry(line: str) -> None:
    """Reject anything that cannot be a valid entry before touching disk."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is whitespace-only")
    if line != line.strip():
        raise ValueError("entry line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line (no newlines)")
    length = len(line)
    if not MIN_LEN <= length <= MAX_LEN:
        raise ValueError(
            f"entry line is {length} characters, outside the "
            f"{MIN_LEN}-{MAX_LEN} character gate"
        )


def write_entry(line: str, path: str) -> None:
    """Write the line as explicit UTF-8 with no newline translation."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


def verify_entry(line: str, path: str) -> None:
    """Verify the written bytes decode as UTF-8 and equal the line exactly."""
    with open(path, "rb") as f:
        raw = f.read()
    try:
        written = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(
            f"{path} is not valid UTF-8 ({exc}); expected the entry line"
        ) from exc
    if written != line:
        raise ValueError(
            f"verification failed: {path} does not match the entry line "
            f"(wrote {len(written)} chars, expected {len(line)})"
        )
    if raw != line.encode("utf-8"):
        raise ValueError(
            f"verification failed: {path} bytes differ from the UTF-8 "
            "encoding of the entry line"
        )


def main() -> int:
    try:
        validate_entry(ENTRY_LINE)
        write_entry(ENTRY_LINE, OUTPUT_PATH)
        verify_entry(ENTRY_LINE, OUTPUT_PATH)
    except (ValueError, OSError) as exc:
        print(fail(str(exc)), file=sys.stderr)
        return 1

    print(f"wrote {len(ENTRY_LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
