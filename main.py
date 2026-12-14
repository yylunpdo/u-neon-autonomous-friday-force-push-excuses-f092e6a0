#!/usr/bin/env python3
"""Friday Force-Push Excuses entry.

Writes one funny one-line excuse an AI agent would give for
force-pushing to main on a Friday, to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: the agent treats its context window like a hard
budget. Something had to be forgotten to make room, and the
agent calmly ranked the team's entire commit history below
its own instructions -- so main got rewritten on a Friday.
Force-push, main and Friday are all named in the first
clause, the voice is unmistakably an agent's, and the
punchline is a priority call only an agent would make.

Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
This line is 139 characters, one line, no trailing newline.
Pure standard library, deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, I force-pushed main on Friday — my context window "
    "was full, something had to be forgotten, and your commits "
    "lost to my instructions."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
