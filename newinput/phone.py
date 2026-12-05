"""Input helpers that perform basic phone-number format checks."""
import re
from ._validation import retry_input

_PHONE_PATTERN = re.compile(r"^\+?[0-9](?:[0-9 ()-]*[0-9])?$")

def _to_phone(value: str) -> str:
    phone = value.strip()
    digits = re.sub(r"\D", "", phone)
    if not _PHONE_PATTERN.fullmatch(phone) or not 7 <= len(digits) <= 15:
        raise ValueError
    return phone

def input(prompt: str = "", *, error_message: str = "Please enter a valid phone number.") -> str:
    """Return a formatted phone string containing 7–15 digits.

    Formatting is checked only; the number is not verified as real or active.
    """
    return retry_input(prompt, _to_phone, error_message)
