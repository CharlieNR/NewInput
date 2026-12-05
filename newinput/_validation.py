"""Shared retry helper for validated input modes."""

import builtins
from typing import Callable, TypeVar

T = TypeVar("T")


def retry_input(prompt: str, converter: Callable[[str], T], error_message: str) -> T:
    """Repeat a prompt until converter accepts the response."""
    while True:
        value = builtins.input(prompt)
        try:
            return converter(value)
        except ValueError:
            print(error_message)
