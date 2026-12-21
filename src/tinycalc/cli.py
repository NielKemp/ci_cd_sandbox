"""Command-line interface: `tinycalc add 2 3`."""

from __future__ import annotations

import argparse
import sys

from tinycalc import __version__, core

OPS = {
    "add": core.add,
    "sub": core.subtract,
    "mul": core.multiply,
    "div": core.divide,
}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="tinycalc", description="Tiny calculator.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("op", choices=sorted(OPS))
    parser.add_argument("a", type=float)
    parser.add_argument("b", type=float)
    args = parser.parse_args(argv)

    try:
        result = OPS[args.op](args.a, args.b)
    except ZeroDivisionError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(result)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
