"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish, the single
trick that makes it taste like home, and the family habit that grew out of it.
Offline and deterministic: no network, no input, same bytes every run.
"""

import os
import sys

LINE = (
    "Grandma heats a spoon of bacon fat in the cast iron till it smokes, "
    "so her cornbread hits with a sizzle and grows a crust you can knock on, "
    "and she does knock, twice, in case someone's home."
)

MAX_CHARS = 200


def check(text: str) -> str | None:
    """Return why the gate would refuse the text, or None when it passes."""
    if not text.strip():
        return "line is empty or only white space"
    if len(text) > MAX_CHARS:
        return f"line is {len(text)} characters, the gate allows at most {MAX_CHARS}"
    if "\n" in text or "\r" in text:
        return "line must be one utterance on one line"
    return None


def main() -> int:
    text = LINE.strip()
    problem = check(text)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
