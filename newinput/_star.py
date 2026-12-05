"""Terminal input that echoes asterisks while retaining the original text."""

import os
import sys


def _get_input_reader():
    """Return a character reader and a function that restores terminal state."""
    if os.name == "nt":
        import msvcrt

        def read_character():
            character = msvcrt.getwch()
            # Ignore the second part of Windows extended-key sequences.
            if character in ("\x00", "\xe0"):
                msvcrt.getwch()
                return ""
            return character

        return read_character, lambda: None

    import termios
    import tty

    try:
        file_descriptor = sys.stdin.fileno()
        previous_settings = termios.tcgetattr(file_descriptor)
        tty.setraw(file_descriptor)
    except (AttributeError, OSError, termios.error) as exc:
        raise RuntimeError(
            "ni.star() requires an interactive terminal. Use ni.blanks() "
            "or ni.password() in this console instead."
        ) from exc

    def restore_terminal():
        termios.tcsetattr(file_descriptor, termios.TCSADRAIN, previous_settings)

    return lambda: sys.stdin.read(1), restore_terminal


def input(prompt: str = "") -> str:
    """Read text while displaying asterisks instead of the entered characters.

    The returned string contains the original characters, not asterisks.
    Backspace edits the input. Ctrl+C interrupts input; Ctrl+D ends input
    on terminals that use it as EOF.
    """
    sys.stdout.write(prompt)
    sys.stdout.flush()

    read_character, restore_terminal = _get_input_reader()
    characters = []

    try:
        while True:
            character = read_character()

            if character in ("\r", "\n"):
                sys.stdout.write("\n")
                sys.stdout.flush()
                return "".join(characters)

            if character in ("\x03",):
                raise KeyboardInterrupt

            if character in ("\x04",):
                if not characters:
                    raise EOFError
                sys.stdout.write("\n")
                sys.stdout.flush()
                return "".join(characters)

            if character in ("\b", "\x7f"):
                if characters:
                    characters.pop()
                    sys.stdout.write("\b \b")
                    sys.stdout.flush()
                continue

            if character:
                characters.append(character)
                sys.stdout.write("*")
                sys.stdout.flush()
    finally:
        restore_terminal()
