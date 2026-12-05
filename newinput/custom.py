"""Input helpers using a caller-supplied validation function."""
from typing import Callable
from ._validation import retry_input

def input(prompt: str, validator: Callable[[str], bool], *, error_message: str = "Invalid input. Please try again.") -> str:
    """Return the original response when validator(response) returns True.

    The validator should return True or False. It may raise ValueError to
    reject a response.
    """
    if not callable(validator):
        raise TypeError("validator must be callable")
    def validate(value: str) -> str:
        if validator(value):
            return value
        raise ValueError
    return retry_input(prompt, validate, error_message)
