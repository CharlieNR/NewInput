# NewInput

A lightweight Python package that adds convenient transformations and validation to ordinary terminal input.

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

This updates the installed package in the Python environment associated with the `python` command.

## Check the installed version

After installing NewInput, run:

```bash
newimport --version
```

It prints the installed NewInput version, for example:

```text
newimport 1.1.0
```

## Usage

Import the package as `ni`:

```python
import newinput as ni

name = ni.cap.input("Enter your name: ")
code = ni.lower.input("Enter your code: ")
shout = ni.upper.input("Enter a word: ")
title = ni.title.input("Enter a title: ")

price = ni.number.input("Enter a price: ")
age = ni.integer.input("Enter your age: ")
address = ni.email.input("Enter your email: ")
confirmed = ni.yesno.input("Continue? ")

print(name, code, shout, title)
print(price, age, address, confirmed)
```

## Input modes

### Text transformations

| Function | Behaviour | Example |
| --- | --- | --- |
| `ni.cap.input(prompt)` | Uppercases the first character and preserves the rest | `cHaRlIe` → `CHaRlIe` |
| `ni.lower.input(prompt)` | Converts the entire response to lowercase | `HELLO` → `hello` |
| `ni.upper.input(prompt)` | Converts the entire response to uppercase | `hello` → `HELLO` |
| `ni.title.input(prompt)` | Converts text to title case | `john smith` → `John Smith` |

### Validated input

Invalid entries display an error and repeat the same prompt until a valid response is entered.

| Function | Behaviour | Return type |
| --- | --- | --- |
| `ni.number.input(prompt)` | Accepts finite numbers, including decimals | `float` |
| `ni.integer.input(prompt)` | Accepts whole numbers | `int` |
| `ni.email.input(prompt)` | Checks basic email-address formatting | `str` |
| `ni.yesno.input(prompt)` | Accepts `yes`, `no`, `y` or `n`, case-insensitively | `bool` |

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
