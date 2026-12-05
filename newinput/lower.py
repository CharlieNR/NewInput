"""Input helpers that convert responses to lowercase."""

from builtins import input as _builtin_input


def input(prompt: str = "") -> str:
    """Read input and convert the entire response to lowercase."""
    return _builtin_input(prompt).lower()
