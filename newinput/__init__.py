"""NewInput: small, predictable wrappers around Python's input()."""

from builtins import input as _builtin_input

from . import cap, lower

__all__ = ["cap", "lower", "input"]
__version__ = "1.0.0"


def input(prompt: str = "") -> str:
    """Read input without changing its capitalisation."""
    return _builtin_input(prompt)
