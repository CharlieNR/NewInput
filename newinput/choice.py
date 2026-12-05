"""Input helpers for selecting from a fixed set of options."""
from typing import Sequence
from ._validation import retry_input

def input(prompt: str, options: Sequence[str], *, error_message: str = "Please choose one of the available options.") -> str:
    """Return the matching option; matching is exact and case-sensitive."""
    choices = tuple(options)
    if not choices:
        raise ValueError("options must contain at least one choice")
    if any(not isinstance(option, str) for option in choices):
        raise TypeError("all options must be strings")
    def convert(value: str) -> str:
        answer = value.strip()
        for option in choices:
            if answer == option:
                return option
        raise ValueError
    return retry_input(prompt, convert, error_message)
