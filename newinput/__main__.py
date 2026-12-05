"""Command-line interface for NewInput."""

import argparse

from . import __version__


def main() -> None:
    """Run the NewInput command-line interface."""
    parser = argparse.ArgumentParser(
        prog="newimport",
        description="Command-line tools for the NewInput Python package.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.parse_args()


if __name__ == "__main__":
    main()
