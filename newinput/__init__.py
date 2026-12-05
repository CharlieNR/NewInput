"""NewInput: predictable wrappers around Python's input()."""

from . import cap, email, integer, lower, number, title, upper, yesno

__all__ = [
    "cap",
    "lower",
    "upper",
    "title",
    "number",
    "integer",
    "email",
    "yesno",
    "input",
]

__version__ = "1.2.0"


def input(prompt: str = "") -> str:
    """Read input without changing its contents.

    Args:
        prompt: Optional text displayed before waiting for input.

    Returns:
        The exact text entered by the user.
    """
    import builtins

    return builtins.input(prompt)
