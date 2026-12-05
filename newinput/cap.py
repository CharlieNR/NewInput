"""Input helpers that uppercase the first character."""

import builtins


def input(prompt: str = "") -> str:
    """Uppercase the first character and preserve the rest."""
    value = builtins.input(prompt)
    if not value:
        return value
    return value[0].upper() + value[1:]
