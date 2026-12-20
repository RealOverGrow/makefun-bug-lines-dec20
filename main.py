#!/usr/bin/env python3
"""Self-incriminating bug-report subject line entry.

Gate: /output/entry.txt is UTF-8 text of 1 to 200 characters, not only
white space. Writes ONLY to $OUTPUT_DIR/entry.txt (default /output).
"""
import os

LINE = (
    "BUG: Site deleted itself at 2:13 a.m. because my 2019 note said "
    "TEMP_FIX_DELETE_ME=1 and I finally obeyed it, so Marcus is restoring "
    "8,400 photos from his phone"
)


def main() -> None:
    assert LINE.isascii(), "line must be ASCII"
    assert "\n" not in LINE, "one subject line only"
    assert 1 <= len(LINE) <= 200, f"gate: 1-200 chars, got {len(LINE)}"
    assert LINE.strip(), "not only white space"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    assert os.path.isfile(path) and os.path.getsize(path) == len(LINE)


if __name__ == "__main__":
    main()
