# NewInput

A lightweight Python package that adds convenient transformations and validation to ordinary terminal input, with type information for editor autocomplete and IntelliSense.

## Install

```bash
python -m pip install git+https://github.com/CharlieNR/NewInput.git
```

## Update

```bash
python -m pip install --upgrade git+https://github.com/CharlieNR/NewInput.git
```

## Check the installed version

```bash
newimport --version
```

Current version: `2026.1.4.0`. You can also check it in Python with `ni.__version__`.

## Usage

Import the package as `ni` and call each helper directly:

```python
import newinput as ni

name = ni.cap("Enter your name: ")
code = ni.lower("Enter your code: ")
shout = ni.upper("Enter a word: ")
title = ni.title("Enter a title: ")

price = ni.number("Enter a price: ")
age = ni.integer("Enter your age: ")
address = ni.email("Enter your email: ")
confirmed = ni.yesno("Continue? ")

secret = ni.blanks("Password: ")
visible_masked_secret = ni.star("Password: ")
colour = ni.choice("Choose a colour: ", ["Red", "Green", "Blue"])
rating = ni.range("Rate from 1 to 5: ", 1, 5)
telephone = ni.phone("Phone number: ")

username = ni.custom(
    "Username: ",
    lambda value: len(value) >= 4 and value.isalnum(),
    error_message="Use at least four letters or numbers.",
)
```

## Input modes

### Text transformations

| Function | Behaviour |
| --- | --- |
| `ni.cap(prompt)` | Uppercases the first character and preserves the rest |
| `ni.lower(prompt)` | Converts the entire response to lowercase |
| `ni.upper(prompt)` | Converts the entire response to uppercase |
| `ni.title(prompt)` | Converts text to title case |
| `ni.input(prompt)` | Ordinary Python input; does not transform the response |

### Validated input

Invalid entries display an error and repeat the same prompt until a valid response is entered.

| Function | Behaviour | Return type |
| --- | --- | --- |
| `ni.number(prompt)` | Accepts finite numbers, including decimals | `float` |
| `ni.integer(prompt)` | Accepts whole numbers | `int` |
| `ni.email(prompt)` | Checks basic email-address formatting | `str` |
| `ni.yesno(prompt)` | Accepts yes/no/y/n, case-insensitively; yes is `True` | `bool` |
| `ni.choice(prompt, options)` | Accepts one exact, case-sensitive option | `str` |
| `ni.range(prompt, minimum, maximum)` | Accepts a finite number within inclusive bounds | `float` |
| `ni.phone(prompt)` | Checks basic phone formatting and a 7–15 digit length | `str` |
| `ni.custom(prompt, validator)` | Accepts input when the supplied function returns `True` | `str` |

### Password input

| Function | Behaviour |
| --- | --- |
| `ni.blanks(prompt)` | Hides all typed characters. Returns the actual text entered |
| `ni.star(prompt)` | Displays one asterisk (`*`) per typed character, but returns the actual text entered |
| `ni.password(prompt)` | Backwards-compatible alias for `ni.blanks(prompt)` |

Both functions return a normal Python string. For example:

```python
password = ni.star("Enter password: ")
# The terminal displays: ********
# The variable contains the actual password text.
```

These functions are intended for interactive terminals. Some IDE output panels do not support character-by-character terminal input; use the VS Code integrated terminal if necessary. The `star` function handles backspace and restores the terminal's normal input mode after completion or interruption.

### Custom error messages

All validated helpers accept an optional keyword-only `error_message` argument. It replaces the default message printed after invalid input:

```python
age = ni.integer(
    "Age: ",
    error_message="Please enter your age as a whole number.",
)

rating = ni.range(
    "Rating: ",
    1,
    10,
    error_message="Enter a value from 1 to 10.",
)
```

### Custom validation

Pass a function that accepts the entered string and returns `True` when it is valid or `False` when it is not. The original string is returned unchanged when accepted. A validator may also raise `ValueError` to reject an entry.

```python
def is_postcode(value: str) -> bool:
    return len(value.strip()) >= 5

postcode = ni.custom(
    "Postcode: ",
    is_postcode,
    error_message="That postcode is too short.",
)
```

## Notes

- `choice` matches options exactly and is case-sensitive. The entered response is stripped of surrounding whitespace before matching.
- `range` accepts decimal values and returns a `float`; the minimum and maximum are inclusive.
- `phone` checks formatting only. It does not establish that a number exists, is active, or belongs to a particular person.
- `email` performs a basic format check, not full email-address verification.
- `blanks` and `star` are intended for interactive terminal input, not graphical application password fields.
- `password` remains available as an alias for `blanks`.

## Requirements

- Python 3.8 or newer
- No third-party runtime dependencies

## Run tests

From the repository root:

```bash
python -m unittest discover -s tests
```

## Licence

See [LICENSE](LICENSE).
