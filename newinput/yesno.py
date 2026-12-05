"""Input helpers that accept yes/no answers."""

from ._validation import retry_input


def _to_bool(value: str) -> bool:
    answer = value.strip().lower()
    if answer in ("yes", "y"):
        return True
    if answer in ("no", "n"):
        return False
    raise ValueError


def input(prompt: str = "") -> bool:
    """Return True for yes/y or False for no/n; retry other answers."""
    return retry_input(prompt, _to_bool, "Please answer yes or no (y/n).")
