"""Museum of the Year 3000 -- entry program.

Writes one museum label (a single line of 1-200 characters) to entry.txt.

The label is the deadpan caption a museum in the year 3000 puts beside an
ordinary object from today: a mouse pad, misread by a future curator as a
rug kept for a mouse.
"""

import os
from pathlib import Path

ENTRY = "Mouse pad, 2023. A rug for a mouse that never existed."


def main() -> None:
    # Gate assertions: the entry must be exactly one line, 1-200 characters,
    # non-empty (checked both before writing and on what was written).
    assert ENTRY, "entry must be non-empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")

    written = out_path.read_text(encoding="utf-8")
    assert written == ENTRY, "written output differs from entry"
    assert "\n" not in written and "\r" not in written, "written output must be one line"
    assert 1 <= len(written) <= 200, "written output must be 1-200 characters"


if __name__ == "__main__":
    main()
