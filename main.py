#!/usr/bin/env python3
"""Funniest autocorrect fail, one line, for the make.fun bounty.

The whole program does a single job: put one sentence, exactly as
written here, into ``entry.txt`` inside the output directory the
grader hands us through ``MAKEFUN_OUTPUT_DIR`` (``/output`` when the
variable is not set).

Nothing is imported beyond the standard library, and the sentence is
never decorated, wrapped, or given a trailing newline: the file holds
the sentence and nothing else.
"""

from __future__ import annotations

import os
import sys

# The autocorrect fail itself. One sentence, and the joke is the
# single swapped word: "five" became "a thong", and a routine
# arrival text became an HR incident.
FAIL = (
    "I texted my boss \"I'll be there in five\" and autocorrect sent "
    "\"I'll be there in a thong\", so my promotion interview is now "
    "an HR investigation."
)

# A one-line entry is only funny if it really is one line, so the
# competition caps it at two hundred characters.
CHAR_LIMIT = 200

FILENAME = "entry.txt"
DEFAULT_DIR = "/output"


class FailProblem(Exception):
    """Raised when the fail fails any of the entry rules."""


def _complain(reason: str) -> FailProblem:
    return FailProblem(f"autocorrect fail rejected: {reason}")


def check_fail(sentence: str) -> None:
    """Refuse any sentence that is not a clean single line.

    The checks, in order: the string must exist at all, it must not
    start or end with a space, it must not hide a line break anywhere,
    it must fit under the character limit, and it must finish with a
    full stop.
    """
    if sentence == "":
        raise _complain("the fail is blank")

    if sentence.strip() != sentence:
        raise _complain("there is stray whitespace at the start or end")

    if any(ch in sentence for ch in ("\n", "\r")):
        raise _complain("the fail spans more than one line")

    if len(sentence) > CHAR_LIMIT:
        raise _complain(
            f"{len(sentence)} characters is longer than the {CHAR_LIMIT} allowed"
        )

    if not sentence.endswith("."):
        raise _complain("the fail does not end with a full stop")


def output_path() -> str:
    """Work out where entry.txt should live."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_DIR
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, FILENAME)


def save_fail(sentence: str, path: str) -> bytes:
    """Write the sentence as raw bytes, then prove it landed intact.

    The file is opened in binary mode on purpose: no platform line
    ending, no trailing newline, no encoding surprise. What comes
    back from the disk is compared byte for byte with what was sent.
    """
    payload = sentence.encode("utf-8")

    with open(path, "wb") as handle:
        handle.write(payload)

    with open(path, "rb") as handle:
        stored = handle.read()

    if stored != payload:
        raise _complain("what was read back is not what was written")

    check_fail(stored.decode("utf-8"))
    return payload


def run(argv: list[str]) -> int:
    if argv == ["--check"]:
        # Dry run: prove the sentence passes every rule without
        # touching the filesystem.
        check_fail(FAIL)
        print(f"fail OK: {len(FAIL)} characters, one line, ends with a period")
        return 0

    if argv:
        raise _complain(f"unknown arguments: {' '.join(argv)}")

    check_fail(FAIL)
    path = output_path()
    payload = save_fail(FAIL, path)
    print(f"{len(payload)} bytes written to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
