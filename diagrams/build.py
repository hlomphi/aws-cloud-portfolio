#!/usr/bin/env python3
"""Rebuild the portfolio architecture diagrams (SVG) from their Python specs.

Usage:
    python diagrams/build.py --icons <path-to-extracted-AWS-icon-package>

The AWS Architecture Icons package is not redistributed in this repository.
Download it from https://aws.amazon.com/architecture/icons/ and extract it;
the builder locates each official icon by file name and embeds it in the
generated SVG. Only the Python standard library is required.
"""
import argparse
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "src"))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--icons", required=True, type=Path, help="extracted AWS Architecture Icons package")
    ap.add_argument("--only", type=int, nargs="*", help="project numbers to build (default: all)")
    args = ap.parse_args()
    for n in args.only or range(1, 8):
        mod = importlib.import_module(f"project_{n}")
        svg = mod.build(args.icons).render()
        out = HERE / f"project-{n}-architecture.svg"
        out.write_text(svg, encoding="utf-8", newline="\n")
        print(f"wrote {out.relative_to(HERE.parent)} ({len(svg):,} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
