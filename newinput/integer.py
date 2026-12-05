"""Input helpers that require a whole number."""

from ._validation import retry_input


def _to_integer(value: str) -> int:
    return int(value.strip())


def input(prompt: str = "") -> int:
    """Return an integer, repeating the prompt when input is invalid."""
    return retry_input(prompt, _to_integer, "Please enter a whole number.")
