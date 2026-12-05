"""Input helpers for finite numbers within inclusive bounds."""
import math
from ._validation import retry_input

def input(prompt: str, minimum: float, maximum: float, *, error_message: str = "Please enter a number within the allowed range.") -> float:
    """Return a finite float between minimum and maximum, inclusive."""
    if not math.isfinite(minimum) or not math.isfinite(maximum):
        raise ValueError("range bounds must be finite")
    if minimum > maximum:
        raise ValueError("minimum must not be greater than maximum")
    def convert(value: str) -> float:
        number = float(value.strip())
        if not math.isfinite(number) or not minimum <= number <= maximum:
            raise ValueError
        return number
    return retry_input(prompt, convert, error_message)
