#!/usr/bin/env python3
"""Vendor the Kentigern design tokens into the theme.

    python3 scripts/sync_tokens.py ../kentigern           update the vendored files
    python3 scripts/sync_tokens.py ../kentigern --check   exit 1 if they are out of date

The argument is a checkout of https://github.com/transientlunatic/kentigern.  Two
files are written to theme-files/src/scss/kentigern/:

``tokens.css``
    A verbatim copy of ``tokens/dist/tokens.css``: the CSS custom properties.
``_palette.scss``
    The same colours as Sass variables, ``$kn-light-<token>`` and
    ``$kn-dark-<token>``.  Bootstrap needs literal colours at compile time.
"""
import argparse
import re
import sys
from pathlib import Path

DEST = Path(__file__).resolve().parent.parent / "theme-files/src/scss/kentigern"


def palette(css):
    lines = ["// Kentigern: generated from tokens.css by scripts/sync_tokens.py. Do not edit."]
    for theme in ("light", "dark"):
        block = re.search(r'\[data-theme="%s"\] \{(.*?)\n\}' % theme, css, re.S)
        if block is None:
            sys.exit(f"no {theme} theme found in tokens.css")
        for name, value in re.findall(r"--([\w-]+): (#[0-9a-fA-F]+);", block.group(1)):
            lines.append(f"$kn-{theme}-{name}: {value};")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("kentigern", type=Path, help="path to a kentigern checkout")
    parser.add_argument("--check", action="store_true", help="only report stale files")
    args = parser.parse_args()

    css = (args.kentigern / "tokens/dist/tokens.css").read_text()
    stale = False
    for name, text in {"tokens.css": css, "_palette.scss": palette(css)}.items():
        path = DEST / name
        if args.check:
            if not path.exists() or path.read_text() != text:
                print("stale:", path)
                stale = True
        else:
            path.write_text(text)
            print("wrote", path)
    sys.exit(stale)


if __name__ == "__main__":
    main()
