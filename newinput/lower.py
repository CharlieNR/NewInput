"""Input helpers that convert responses to lowercase."""

import builtins


def input(prompt: str = "") -> str:
    """Read input and convert the entire response to lowercase."""
    return builtins.input(prompt).lower()
