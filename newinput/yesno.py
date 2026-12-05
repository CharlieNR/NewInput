"""Input helpers that accept yes/no answers."""

from ._validation import retry_input


def _to_bool(value: str) -> bool:
    answer = value.strip().lower()
    if answer in ("yes", "y"):
        return True
    if answer in ("no", "n"):
        return False
    raise ValueError


def input(prompt: str = "", *, error_message: str = "Please answer yes or no (y/n).") -> bool:
    """Return True for yes/y or False for no/n; retry other answers."""
    return retry_input(prompt, _to_bool, error_message)
