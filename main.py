#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
Gate: UTF-8, 1-280 characters, not only whitespace.

Verified locally (2 runs, byte-identical): entry.txt 126 bytes,
line 123 chars, md5 5817ceff4ad5377637b1a46ab4b31521.
"""
import os

LINE = "My AI agent asked me to paste the error, read the docs, and restart the server \u2014 then billed the hour as 'autonomous work.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} outside gate 1-280"
    assert text.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
