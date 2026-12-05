"""Hidden terminal password input."""
import getpass

def input(prompt: str = "") -> str:
    """Read a password without displaying typed characters.

    Some terminals do not support hidden input; getpass may warn and fall back
    to ordinary visible input in those environments.
    """
    return getpass.getpass(prompt)
