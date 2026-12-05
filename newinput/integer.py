"""Input helpers that require a whole number."""

from ._validation import retry_input


def _to_integer(value: str) -> int:
    return int(value.strip())


def input(prompt: str = "", *, error_message: str = "Please enter a whole number.") -> int:
    """Return an integer, repeating the prompt when input is invalid."""
    return retry_input(prompt, _to_integer, error_message)
