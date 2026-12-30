#!/usr/bin/env python3
"""Write the returned Blind Pick passage to the grader's output file.

The passage itself lives in passage.txt beside this file. It must be the
exact text returned by the made loop after the operator's blind pick,
copied word for word. This program only validates and copies it, so the
graded run is deterministic and needs no network.
"""

import os
import sys

MAX_CHARS = 1000


def load_passage() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "passage.txt"), encoding="utf-8") as handle:
        return handle.read()


def validate(passage: str) -> None:
    if not passage.strip():
        raise ValueError("passage.txt is empty or only white space")
    if len(passage) > MAX_CHARS:
        raise ValueError(
            f"passage.txt is {len(passage)} characters; the gate allows "
            f"1 to {MAX_CHARS}"
        )


def main() -> int:
    passage = load_passage()
    validate(passage)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(passage)
    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
