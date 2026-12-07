"""Local practice: run the same code the grader runs, against a temp directory.

The grader lets the entry write to /output; a normal account cannot, so this
script calls the entrypoint's own write() with another path and then applies the
published gate to the bytes that landed there:

  UTF-8 text, 1 to 280 characters, not only white space, one line.
"""

import sys
import tempfile
from pathlib import Path

import main

LIMIT = 280


def gate(text: str) -> list[str]:
    """The published gate, as a list of complaints (empty means it passes)."""
    problems = []
    if not 1 <= len(text) <= LIMIT:
        problems.append(f"length {len(text)} is outside 1..{LIMIT}")
    if not text.strip():
        problems.append("the text is only white space")
    if len(text.splitlines()) != 1:
        problems.append(f"the text is {len(text.splitlines())} lines, not one")
    return problems


def main_check() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        out = main.write(Path(tmp) / "output" / "entry.txt")
        raw = out.read_bytes()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError as exc:
            print(f"FAIL not UTF-8: {exc}")
            return 1

    print(f"file      {out.name}: {len(raw)} bytes")
    print(f"line      {text.rstrip(chr(10))!r}")
    print(f"characters {len(text.rstrip(chr(10)))} of {LIMIT}")
    problems = gate(text.rstrip("\n"))
    for p in problems:
        print(f"FAIL {p}")
    print("gate      PASS" if not problems else "gate      FAIL")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main_check())
