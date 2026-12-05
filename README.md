# NewInput

A lightweight Python package that adds convenient transformations and validation to ordinary terminal input, with type information for editor autocomplete and IntelliSense.

## Versioning

NewInput uses **ChronosVer**:

`YEAR.MAJOR.MINOR.BUGFIXES`

The current version, `2026.1.2.0`, means:
- `2026`: release year
- `1`: major version
- `2`: minor version
- `0`: bug-fix releases

## Install

Install directly from this GitHub repository:

```bash
python -m pip install git+https://github.com/CharlieNR/NewInput.git
```

## Update

To install the latest version from the GitHub repository, run this in your terminal:

```bash
python -m pip install --upgrade git+https://github.com/CharlieNR/NewInput.git
```

This updates the package in the Python environment associated with the `python` command.

## Check the installed version

Run this in your terminal:

```bash
newimport --version
```

It prints the installed NewInput version:

```text
newimport 2026.1.2.0
```

You can also check it from Python:

```python
import newinput as ni

print(ni.__version__)
```

## Editor autocomplete

NewInput includes inline Python type annotations, descriptive docstrings and the PEP 561 `py.typed` marker. Editors and language servers that support Python type information (including VS Code with Pylance) can use these to provide:

- Suggestions for public functions after typing `ni.`
- Function signatures and parameter types.
- Return types, such as `float` for `ni.number()` and `bool` for `ni.yesno()`.
- Documentation when hovering over a function.

For VS Code, install the Python extension and use Pylance as the language server. Make sure VS Code is using the same Python environment into which NewInput was installed.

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

print(name, code, shout, title)
print(price, age, address, confirmed)
```

## Input modes

### Text transformations

| Function | Behaviour | Example |
| --- | --- | --- |
| `ni.cap(prompt)` | Uppercases the first character and preserves the rest | `cHaRlIe` → `CHaRlIe` |
| `ni.lower(prompt)` | Converts the entire response to lowercase | `HELLO` → `hello` |
| `ni.upper(prompt)` | Converts the entire response to uppercase | `hello` → `HELLO` |
| `ni.title(prompt)` | Converts text to title case | `john smith` → `John Smith` |

### Validated input

Invalid entries display an error and repeat the same prompt until a valid response is entered.

| Function | Behaviour | Return type |
| --- | --- | --- |
| `ni.number(prompt)` | Accepts finite numbers, including decimals | `float` |
| `ni.integer(prompt)` | Accepts whole numbers | `int` |
| `ni.email(prompt)` | Checks basic email-address formatting | `str` |
| `ni.yesno(prompt)` | Accepts `yes`, `no`, `y` or `n`, case-insensitively | `bool` |

For `yesno`, yes/y returns `True`; no/n returns `False`.

## Normal input

`ni.input(prompt)` behaves like Python's normal `input()` and does not transform the response.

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
