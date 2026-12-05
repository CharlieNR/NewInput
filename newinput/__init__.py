"""NewInput: predictable wrappers around Python's input()."""

from .cap import input as cap
from .email import input as email
from .integer import input as integer
from .lower import input as lower
from .number import input as number
from .title import input as title
from .upper import input as upper
from .yesno import input as yesno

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

__version__ = "2026.1.2.0"


def input(prompt: str = "") -> str:
    """Read input without changing its contents.

    Args:
        prompt: Optional text displayed before waiting for input.

    Returns:
        The exact text entered by the user.
    """
    import builtins

    return builtins.input(prompt)
