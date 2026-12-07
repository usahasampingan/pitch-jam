#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes a four-line game pitch to /output/entry.txt and self-validates the
competition gate: exactly 4 lines (Name, Hook, Core loop, Why replay),
at most 120 words, at most 800 characters, plain UTF-8 text.
"""

import hashlib
import os
import sys

LINES = [
    "Name: The Hundredth Floor",
    "Hook: A hungry elevator climbs 100 floors of 30-second chaos, and you have exactly one life to reach the roof — the only way out.",
    "Core loop: Step out, survive the floor's trap or monster, grab one upgrade, ride up; die once and you restart in the lobby.",
    "Why replay: No two rides share a floor order or upgrade combo, a run lasts five minutes, and every death hands you one floor's trick for the next ride.",
]

LABELS = ("Name:", "Hook:", "Core loop:", "Why replay:")


def validate(text):
    errors = []
    if not text or not text.strip():
        errors.append("entry is empty or only whitespace")
    lines = text.split("\n")
    if len(lines) != 4:
        errors.append(f"expected exactly 4 lines, got {len(lines)}")
    for label, line in zip(LABELS, lines):
        if not line.startswith(label):
            errors.append(f"line should start with {label!r}: {line!r}")
        if not line.strip():
            errors.append(f"line is empty: {line!r}")
    words = text.split()
    if len(words) > 120:
        errors.append(f"too many words: {len(words)} > 120")
    if len(text) > 800:
        errors.append(f"too many characters: {len(text)} > 800")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append(f"not valid UTF-8 text: {exc}")
    for ch in text:
        if ch != "\n" and ord(ch) < 32:
            errors.append(f"control character present: {ch!r}")
    return errors


def main():
    text = "\n".join(LINES)
    errors = validate(text)
    if errors:
        for err in errors:
            print(f"GATE FAIL: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"wrote {len(text)} chars, {len(text.split())} words to {path} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
