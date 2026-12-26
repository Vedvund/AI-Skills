#!/usr/bin/env python3
"""Check colour contrast against WCAG 2.2 AA.

Usage: contrast.py KIND:FOREGROUND:BACKGROUND [...]
  KIND: text (needs 4.5), large (needs 3; 24px, or about 18.7px bold), ui (needs 3)
  Colours: solid #rgb or #rrggbb. Blend transparent colours first.
Example: contrast.py text:#1a1a1a:#ffffff ui:#8a8a8a:#ffffff
Exits 1 if any pair fails, 2 on bad input. Standard library only.
"""
import re
import sys

NEED = {"text": 4.5, "large": 3.0, "ui": 3.0}


def luminance(colour):
    h = colour.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
        raise ValueError(f"not a solid hex colour: {colour}")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def main(args):
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if args else 2
    failed = False
    for arg in args:
        try:
            kind, fg, bg = arg.split(":")
            need = NEED[kind]
            value = ratio(fg, bg)
        except (ValueError, KeyError) as e:
            print(f"Bad input {arg!r}: {e}. Expected KIND:#fg:#bg with KIND in {', '.join(NEED)}.")
            return 2
        ok = value >= need
        failed |= not ok
        # Cut, never round up: 4.499 must not print as 4.50.
        print(f"{'PASS' if ok else 'FAIL'}  {int(value * 100) / 100:.2f}:1  needs {need}:1  {kind} {fg} on {bg}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
