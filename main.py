"""Quantum One-Liner Sprint entry.

The program's whole job: write exactly one line, at most 280 characters, to
/output/entry.txt. The line is the entry.

Nothing here is fetched, generated or randomised at run time: the same bytes
land in the same place on every run, which is what the grader's two runs of the
program are checking for.
"""

from pathlib import Path

LINE = "126 of my 127 qubits exist solely to keep me honest. I know what they say about me."

OUT = Path("/output/entry.txt")
LIMIT = 280


def render() -> str:
    """Return the line, refused here rather than at the gate."""
    if not LINE.strip():
        raise ValueError("the line is blank")
    if len(LINE) > LIMIT:
        raise ValueError(f"the line is {len(LINE)} characters, over the {LIMIT} limit")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("the line must be a single line")
    return LINE


def write(path: Path = OUT) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render() + "\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    write()
