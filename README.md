# NewInput

A tiny Python package that makes it easy to normalise text returned by `input()`.

## Install

Install directly from this GitHub repository:

```bash
python -m pip install git+https://github.com/CharlieNR/NewImport.git
```

## Usage

Import the package as `ni`:

```python
import newinput as ni

name = ni.cap.input("Enter your name: ")
code = ni.lower.input("Enter your code: ")
unchanged = ni.input("Enter some text: ")

print(name)
print(code)
print(unchanged)
```

### Input modes

| Function | Behaviour |
| --- | --- |
| `ni.cap.input(prompt)` | Uppercases the first character and preserves the rest |
| `ni.lower.input(prompt)` | Converts the entire response to lowercase |
| `ni.input(prompt)` | Behaves like normal Python `input()` |

Examples:

- `charlie` with `ni.cap.input()` becomes `Charlie`.
- `cHaRlIe` with `ni.cap.input()` becomes `CHaRlIe`.
- `HELLO123` with `ni.lower.input()` becomes `hello123`.

## Important note

These functions transform the returned string after the user presses Enter. They do not change the characters displayed while the user is typing.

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
