"""NewInput: predictable wrappers around Python's input()."""

from .cap import input as cap
from .choice import input as choice
from .custom import input as custom
from .email import input as email
from .integer import input as integer
from .lower import input as lower
from .number import input as number
from .password import input as password
from .password import input as blanks
from .phone import input as phone
from .range import input as range
from ._star import input as star
from .title import input as title
from .upper import input as upper
from .yesno import input as yesno

__all__ = [
    "cap", "lower", "upper", "title", "number", "integer",
    "email", "yesno", "password", "blanks", "star", "choice",
    "range", "phone", "custom", "input",
]

__version__ = "2026.1.4.0"


def input(prompt: str = "") -> str:
    """Read input without changing its contents.

    Args:
        prompt: Optional text displayed before waiting for input.

    Returns:
        The exact text entered by the user.
    """
    import builtins

    return builtins.input(prompt)
