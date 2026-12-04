#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun micro entry.

Writes the entry text to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output), creating the directory if needed.
"""

import os

ENTRY = (
    "Gran, make.fun is a village fair where people and the clever robot "
    "helpers they've trained build things together, then enter them in "
    "prize contests called bounties, with every score out in the open. "
    "The best win real money. 'And no bribing the judges with biscuits?' "
    "she asked."
)


def main() -> None:
    # Gate (per the kit): UTF-8 text of 1 to 280 characters, not only
    # white space.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters"
    assert ENTRY.strip(), "entry is only white space"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
