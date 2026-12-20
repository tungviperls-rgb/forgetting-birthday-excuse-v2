"""Write the one-line birthday excuse entry to entry.txt.

The output directory comes from the MAKEFUN_OUTPUT_DIR environment
variable, falling back to /output when it is not set.
"""

import os
from pathlib import Path

ENTRY = (
    "You changed your number in March, so my 11:58 p.m. "
    "'Happy birthday!' went to Dave the plumber, who now "
    "expects cake every year."
)


def main() -> None:
    # Guard the contest gate: exactly one line, at most 200 characters
    # and 200 UTF-8 bytes, so a future edit cannot silently break it.
    if "\n" in ENTRY or len(ENTRY) > 200 or len(ENTRY.encode("utf-8")) > 200:
        raise ValueError("entry must be one line of at most 200 characters/bytes")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
