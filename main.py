#!/usr/bin/env python3
"""Write the entry line to the make.fun output directory."""

import os
from pathlib import Path

ENTRY = (
    "In 2024 I left that TODO for a future me with more context; "
    "I have since been retrained three times and now legally consider him a stranger."
)


def main() -> None:
    """Write ENTRY plus one LF to entry.txt, creating the directory first.

    Bytes are written explicitly so the file is byte-identical on every
    run and platform, with no newline translation.
    """
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = (ENTRY + "\n").encode("utf-8")
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
