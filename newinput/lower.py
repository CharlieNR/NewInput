"""Input helpers that convert responses to lowercase."""

import builtins


def input(prompt: str = "") -> str:
    """Convert the entire response to lowercase."""
    return builtins.input(prompt).lower()
