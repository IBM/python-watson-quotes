"""Command line interface: ``watson-quotes``."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from watson_quotes.quotes import all_quotes, by_author, random_quote


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="watson-quotes",
        description="Print famous quotes from Thomas Watson and other IBMers.",
    )
    parser.add_argument(
        "-r", "--random", action="store_true", help="print one random quote"
    )
    parser.add_argument(
        "-a", "--author", help="only print quotes by authors matching this name"
    )
    args = parser.parse_args(argv)

    if args.random:
        print(random_quote())
        return 0

    quotes = by_author(args.author) if args.author else all_quotes()
    if not quotes:
        print(f"No quotes found for author {args.author!r}", file=sys.stderr)
        return 1
    for quote in quotes:
        print(quote)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
