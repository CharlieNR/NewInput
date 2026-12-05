"""Input helpers that convert responses to title case."""

import builtins


def input(prompt: str = "") -> str:
    """Convert the response to title case."""
    return builtins.input(prompt).title()
