#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech — a sentence said out loud in a room and
immediately regretted — to /output/entry.txt.

Gate (enforced here before writing, mirroring the sealed scorer):
  * UTF-8 text of 1 to 140 characters
  * exactly one line
  * not only whitespace

Writes only to $MAKEFUN_OUTPUT_DIR / $OUTPUT_DIR (fallback /output).
Python 3.13 stdlib only; no network, no system calls, no shelling out.
"""

import os
import sys

ENTRY = "I only came because I heard there'd be free pizza \u2014 oh. Hi, boss."

MAX_CHARS = 140


def gate(text: str) -> None:
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(f"gate failed: length {len(text)} not in 1..{MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise SystemExit("gate failed: entry must be exactly one line")
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")
    if text != text.strip():
        raise SystemExit(
            "gate failed: entry has leading/trailing whitespace"
        )
    text.encode("utf-8")  # must be valid UTF-8


def resolve_output_dir() -> str:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    if os.path.exists(out_dir) and not os.path.isdir(out_dir):
        raise SystemExit(
            f"output path {out_dir!r} exists and is not a directory"
        )
    return out_dir


def main() -> None:
    gate(ENTRY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, path)
    # Read the written file back and re-run the gate on its contents,
    # so a partial or corrupted write can never be reported as success.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    gate(written)
    if written != ENTRY:
        raise SystemExit("gate failed: written file differs from ENTRY")
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
