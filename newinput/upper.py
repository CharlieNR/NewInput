"""Input helpers that convert responses to uppercase."""

import builtins


def input(prompt: str = "") -> str:
    """Convert the entire response to uppercase."""
    return builtins.input(prompt).upper()
