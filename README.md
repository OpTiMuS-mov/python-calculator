# Advanced Python Calculator

A feature-rich terminal calculator with scientific functions, expression parsing, history tracking, and memory support.

## Features

- **Expression Input** — type math naturally, e.g. `2 + 3 * sin(pi/4)`
- **Scientific Functions** — trigonometry, logarithms, roots, factorial, permutations, combinations
- **History Tracking** — saves last 100 calculations to `~/.calc_history.json`
- **Memory Operations** — `MR`, `M+`, `M-`, `MC`
- **Math Constants** — `pi`, `e`, `tau`
- **Degree / Radian Mode** — toggle with the `mode` command
- **Colorful Terminal UI** — ANSI-based colored output

## Requirements

- Python 3.6+
- No external dependencies (uses only the standard library)

## Usage

```bash
python calculator.py
```

### Basic Operations

```
calc > 2 + 3
= 5

calc > 10 ** 3
= 1000

calc > 17 % 5
= 2
```

### Scientific Functions

```
calc > sqrt(144)
= 12

calc > sin(30)
= 0.5

calc > log(1000)
= 3

calc > factorial(10)
= 3628800

calc > comb(10, 3)
= 120
```

### Commands

| Command | Description |
|---------|-------------|
| `hist` / `history` | Show calculation history |
| `clear hist` | Clear history |
| `mode` | Toggle DEG / RAD mode |
| `MR` | Recall memory |
| `M+` | Add value to memory |
| `M-` | Subtract value from memory |
| `MC` | Clear memory |
| `help` | Show full help |
| `quit` / `exit` | Exit calculator |

### Constants

```
calc > 2 * pi
= 6.283185307179586

calc > e ** 2
= 7.38905609893065
```

## Supported Functions

| Function | Description |
|----------|-------------|
| `sin(x)` `cos(x)` `tan(x)` | Trigonometry |
| `asin(x)` `acos(x)` `atan(x)` | Inverse trig |
| `ln(x)` | Natural logarithm |
| `log(x)` | Base-10 logarithm |
| `log2(x)` | Base-2 logarithm |
| `sqrt(x)` | Square root |
| `cbrt(x)` | Cube root |
| `factorial(x)` / `fact(x)` | Factorial |
| `perm(n, r)` | Permutation (nPr) |
| `comb(n, r)` | Combination (nCr) |
| `floor(x)` `ceil(x)` | Rounding |
| `abs(x)` | Absolute value |
| `pow(a, b)` | Power |
| `mod(a, b)` | Modulus |
| `min(...)` `max(...)` | Min / Max |

## License

MIT
