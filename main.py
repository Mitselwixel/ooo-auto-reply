#!/usr/bin/env python3
"""One-line out-of-office auto-reply entry.

Writes the single auto-reply line to /output/entry.txt (falling back to a
local output folder when /output is not writable, for local runs).
Standard library only, deterministic, no network.
"""

import os

LINE = (
    "Out of office until Monday. For urgent help, contact whoever last "
    "typed 'quick question?' in the group chat \u2014 they started this."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".probe")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
