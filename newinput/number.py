"""Input helpers that require a finite number."""

import math

from ._validation import retry_input


def _to_number(value: str) -> float:
    number = float(value.strip())
    if not math.isfinite(number):
        raise ValueError
    return number


def input(prompt: str = "", *, error_message: str = "Please enter a valid number.") -> float:
    """Return a finite number, repeating the prompt when input is invalid."""
    return retry_input(prompt, _to_number, error_message)
