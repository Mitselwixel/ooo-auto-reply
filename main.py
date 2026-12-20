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
    assert 1 <= len(LINE) <= 200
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
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
