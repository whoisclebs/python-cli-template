"""The command line of my-project."""

import argparse
from collections.abc import Sequence
from importlib.metadata import version


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command and return the exit status."""
    parser = argparse.ArgumentParser(prog="my-project", description="Greets people.")
    parser.add_argument("name", help="who to greet")
    parser.add_argument("--loud", action="store_true", help="greet in capital letters")
    parser.add_argument("--version", action="version", version=f"%(prog)s {version('my-project')}")
    args = parser.parse_args(argv)

    greeting = f"Hello, {args.name}!"
    print(greeting.upper() if args.loud else greeting)
    return 0
