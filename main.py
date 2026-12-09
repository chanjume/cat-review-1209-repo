#!/usr/bin/env python3
"""Cat's one-line review of her human's life choices.

Writes a single line (<=199 chars) to /output/entry.txt.
Stdlib only: no network, no third-party imports. The cat's verdict
is final: two stars, and the human still gets fed late.
"""
import os

ENTRY = "Human quit his job at 3AM to 'find himself'; I sat on his laptop, deleted 47 tabs, and still got fed late. Two stars."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 199, f"entry length {len(text)} out of gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
