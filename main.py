#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Slowly, Confidently, and Wrong": the funniest single line a CAPTCHA challenge says to a human proving they are not a robot. 157 characters, inside the
competition gate of 1-200 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Select all squares containing a traffic light. You have failed this three times, which is exactly how a robot would fail it — slowly, confidently, and wrong."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
