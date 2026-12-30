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
    if "\x00" in passage:
        raise ValueError("passage.txt contains a NUL character")
    if len(passage) > MAX_CHARS:
        raise ValueError(
            f"passage.txt is {len(passage)} characters; the gate allows "
            f"1 to {MAX_CHARS}"
        )
    # The gate reads the output as UTF-8; fail here, not in the grader,
    # if the passage cannot be encoded exactly as written.
    passage.encode("utf-8")


def main() -> int:
    passage = load_passage()
    validate(passage)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # Write bytes, not text, so no newline translation can alter the
    # passage the loop returned; never chmod output_dir itself, which
    # the grader owns.
    with open(output_path, "wb") as handle:
        handle.write(passage.encode("utf-8"))
    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
