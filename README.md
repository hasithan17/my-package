# my-package

Generate Fibonacci sequences from the terminal or Python.

## Quick start

From the project directory, run the following with uv and Python 3.15 or later.

```sh
uv run my-package 10
```

```text
0 1 1 2 3 5 8 13 21 34
```

The argument is the number of terms to print. The sequence starts at `0`.

## Use from Python

```python
from my_package import fibonacci

print(fibonacci(5))  # [0, 1, 1, 2, 3]
```
