#!/usr/bin/env python3
"""Competition entry: one line of text, 1..159 characters, no trailing newline.

The excuse is a single deadpan sentence. Validation is deliberately loud:
a bad entry should crash the run, never get quietly trimmed into something
that fits.
"""

from pathlib import Path

EXCUSE = (
    "A swan occupied my driveway and I didn't feel I had the authority to argue with it."
)
OUTPUT = Path("/output/entry.txt")
MIN_CHARS, MAX_CHARS = 1, 159


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError(f"entry must be exactly one line, got {line!r}")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not line.strip():
        raise ValueError("entry is blank")


def main() -> None:
    validate(EXCUSE)
    payload = EXCUSE.encode("utf-8")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(payload)

    readback = OUTPUT.read_bytes()
    if readback != payload:
        raise RuntimeError("readback mismatch: file contents changed on write")
    if readback.endswith(b"\n"):
        raise RuntimeError("trailing newline slipped into the output file")

    print(f"wrote {len(EXCUSE)} chars / {len(payload)} bytes to {OUTPUT}")
    print(EXCUSE)


if __name__ == "__main__":
    main()
