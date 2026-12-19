#!/usr/bin/env python3
"""One-line late-to-work excuse entry, handwritten dec19.

Writes the excuse to entry.txt inside MAKEFUN_OUTPUT_DIR (default
/output). Standard library only, no network access.
"""
import os
import sys

# The whole entry: a single sentence, well under the 160 char gate.
EXCUSE = (
    "I left early, but my bus and I disagreed about which one "
    "of us was supposed to stop at my stop."
)
CHAR_LIMIT = 160  # competition gate for this one-liner


def check(text):
    """Return a problem description, or None when the text is fine."""
    if not text or not text.strip():
        return "excuse is blank"
    if len(text) > CHAR_LIMIT:
        return "excuse is %d chars, limit is %d" % (len(text), CHAR_LIMIT)
    if "\n" in text:
        return "excuse must stay on one line"
    return None


def destination():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def save(text, path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    with open(path, encoding="utf-8") as handle:
        if handle.read() != text + "\n":
            raise IOError("written file does not match the excuse")


def run():
    problem = check(EXCUSE)
    if problem:
        print("gate failed: " + problem, file=sys.stderr)
        return 1
    path = destination()
    try:
        save(EXCUSE, path)
    except OSError as exc:
        print("could not write %s: %s" % (path, exc), file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(EXCUSE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
