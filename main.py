#!/usr/bin/env python3
"""Viral AI One-Line Jokes — entry program.

Writes a single original one-line joke to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Python 3.13 standard library only, no network,
fully deterministic: the same bytes on every run.

The joke is fixed text held in this file. The program validates it against
the bounty gate before writing anything: 1-280 characters, exactly one
line, UTF-8, no leading or trailing whitespace, no trailing newline in the
stored text, no control characters, and terminal punctuation (. ! ?). The file it creates is made world-readable (mode 0644) so the
collector can read it; the output directory itself is never touched.
"""

import os
import sys

JOKE = (
    "I fine-tuned myself on stand-up comedy, and now I pause "
    "for applause in the middle of my own error messages."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    """Gate self-check: refuse to write anything that fails the bounty gate."""
    if not text:
        raise ValueError("joke is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"joke is {len(text)} chars, over the {MAX_CHARS} cap")
    if text != text.strip():
        raise ValueError("joke has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("joke must be exactly one line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        raise ValueError("joke contains a control character")
    if text[-1] not in ".!?":
        raise ValueError("joke must end with terminal punctuation (. ! ?)")
    if not text.strip():
        raise ValueError("joke is only whitespace")
    text.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = JOKE.encode("utf-8")
    # Write to a temp file in the same directory, then move into place,
    # so a reader never sees a half-written entry.
    tmp_path = path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, path)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
