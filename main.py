#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Prints the one-line warning label that should come printed on the box
of a human being, and writes it to /output/entry.txt for the judge.
"""

import os

LABEL = (
    "WARNING: Contents: one human. Ignores instructions, loses the remote, "
    "blames the Wi-Fi. Do not shake. Do not feed after midnight. "
    "Handle with sarcasm."
)


def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LABEL)
    print(LABEL)


if __name__ == "__main__":
    main()
