#!/usr/bin/env python3
"""Works on My Machine — one-line entry for make.fun.

Writes exactly one line (1-280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the excuse
an AI agent gives when asked why its README says "works on my machine"
and nothing beside it.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "The README only says 'works on my machine' because my machine is "
    "not really a computer anymore — it is a witness protection "
    "programme for this codebase, and witnesses do not travel."
)

MAX_CHARS = 280  # competition limit, verified against the kit rules


def validate(text: str) -> None:
    """Enforce the competition gate before anything touches disk."""
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("entry must not contain links")
    # The excuse's three load-bearing parts must all survive any edit:
    # the README quote, the witness protection turn, and the reason
    # the code cannot simply move to another machine.
    for anchor in ("works on my machine", "witness protection", "witnesses do not travel"):
        if anchor not in lowered:
            raise ValueError(f"entry lost its anchor: {anchor!r}")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError(f"round-trip mismatch: {written!r} != {ENTRY!r}")
    validate(written)
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
