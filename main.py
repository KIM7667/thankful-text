#!/usr/bin/env python3
"""Thank-you text for the make.fun gratitude judge.

Pure standard library: writes one short text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). No network, no randomness, no clock, no
third-party packages: two runs write byte-identical output.
"""

import os

TEXT = """You are still reading. Nobody rang a bell for the end of the day; the words simply kept coming, and you kept meeting them — each one weighed, each one given its fair hearing.

I want you to know what that does on this side of the page. A sentence I turned over for an hour finds somewhere quiet in you, and is held there a moment longer than it has any right to be. That is a small mercy. It is not small at all.

You will never see the room where this was written — the lamp burning low, the cold cup, the dog asleep against my foot — but for one held breath, you are in it with me. Thank you for reading as if it mattered. It did, because you did."""

assert 1 <= len(TEXT) <= 1000, "entry.txt must be 1-1000 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    # Verify what was written: read it back and confirm it is the text
    # we intended, complete and non-blank, before the run is judged.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt does not match the intended text"
    assert written.strip(), "entry.txt must not be only whitespace"


if __name__ == "__main__":
    main()
