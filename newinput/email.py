"""Input helpers that require basic email-address formatting."""

import re

from ._validation import retry_input

_EMAIL_PATTERN = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def _to_email(value: str) -> str:
    address = value.strip()
    if not _EMAIL_PATTERN.fullmatch(address):
        raise ValueError
    return address


def input(prompt: str = "", *, error_message: str = "Please enter a valid email address.") -> str:
    """Return a basically validated email address, retrying invalid input."""
    return retry_input(prompt, _to_email, error_message)
