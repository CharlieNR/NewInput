"""Input helpers that uppercase the first character."""

import builtins


def input(prompt: str = "") -> str:
    """Read input and uppercase its first character.

    All remaining characters are preserved exactly as entered.
    Empty input is returned unchanged.
    """
    value = builtins.input(prompt)
    if not value:
        return value
    return value[0].upper() + value[1:]
