#!/usr/bin/env python3
"""
Advanced Python Calculator
==========================
A feature-rich calculator with scientific functions, expression parsing,
history tracking, and memory support.

Features:
  - Direct expression input (e.g., 2 + 3 * sin(pi/4))
  - Scientific functions (sin, cos, tan, log, sqrt, factorial, etc.)
  - History tracking with save/load
  - Memory operations (M+, M-, MR, MC)
  - Mathematical constants (pi, e)
  - Degree/Radian mode toggle
  - Colorful terminal output

Author: Avinash
License: MIT
"""

import math
import os
import json
import re
import datetime

# ─── ANSI Colors ────────────────────────────────────────────────────────────

class Color:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    RED     = "\033[91m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    BLUE    = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN    = "\033[96m"
    WHITE   = "\033[97m"
    BG_BLUE = "\033[44m"

def colored(text, color):
    return f"{color}{text}{Color.RESET}"

def banner():
    print(colored("=" * 56, Color.CYAN))
    print(colored("   ADVANCED PYTHON CALCULATOR", Color.BOLD + Color.WHITE))
    print(colored("   v2.0  |  Scientific | History | Memory", Color.DIM))
    print(colored("=" * 56, Color.CYAN))


# ─── Calculator Engine ──────────────────────────────────────────────────────

class Calculator:
    def __init__(self):
        self.history = []
        self.memory = 0.0
        self.use_degrees = True
        self.history_file = os.path.join(os.path.expanduser("~"), ".calc_history.json")
        self._load_history()

    # ── Angle Conversion ────────────────────────────────────────────────

    def _to_radians(self, angle):
        return math.radians(angle) if self.use_degrees else angle

    def _from_radians(self, angle):
        return math.degrees(angle) if self.use_degrees else angle

    # ── Scientific Functions ────────────────────────────────────────────

    def sin(self, x):   return math.sin(self._to_radians(x))
    def cos(self, x):   return math.cos(self._to_radians(x))
    def tan(self, x):   return math.tan(self._to_radians(x))
    def asin(self, x):  return self._from_radians(math.asin(x))
    def acos(self, x):  return self._from_radians(math.acos(x))
    def atan(self, x):  return self._from_radians(math.atan(x))

    def log(self, x):   return math.log10(x)
    def ln(self, x):    return math.log(x)
    def log2(self, x):  return math.log2(x)

    def sqrt(self, x):  return math.sqrt(x)
    def cbrt(self, x):  return math.copysign(abs(x) ** (1/3), x)
    def abs(self, x):   return abs(x)
    def factorial(self, x):
        if x < 0 or x != int(x):
            raise ValueError("Factorial requires a non-negative integer")
        return math.factorial(int(x))

    def perm(self, n, r):
        if n < 0 or r < 0 or n != int(n) or r != int(r):
            raise ValueError("Permutation requires non-negative integers")
        return math.perm(int(n), int(r))

    def comb(self, n, r):
        if n < 0 or r < 0 or n != int(n) or r != int(r):
            raise ValueError("Combination requires non-negative integers")
        return math.comb(int(n), int(r))

    def mod(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        return a % b

    def floor(self, x): return math.floor(x)
    def ceil(self, x):  return math.ceil(x)

    def pow(self, a, b): return a ** b

    # ── Memory Operations ──────────────────────────────────────────────

    def mem_add(self, value):   self.memory += value
    def mem_sub(self, value):   self.memory -= value
    def mem_recall(self):       return self.memory
    def mem_clear(self):        self.memory = 0.0

    # ── History ─────────────────────────────────────────────────────────

    def add_to_history(self, expression, result):
        entry = {
            "expression": expression,
            "result": str(result),
            "timestamp": datetime.datetime.now().isoformat()
        }
        self.history.append(entry)
        if len(self.history) > 100:
            self.history = self.history[-100:]
        self._save_history()

    def clear_history(self):
        self.history.clear()
        self._save_history()

    def show_history(self, limit=20):
        if not self.history:
            print(colored("  History is empty.", Color.DIM))
            return
        start = max(0, len(self.history) - limit)
        print(colored(f"  Showing last {min(limit, len(self.history))} entries:", Color.DIM))
        print()
        for i, entry in enumerate(self.history[start:], start=start + 1):
            ts = entry["timestamp"][:19].replace("T", " ")
            expr = entry["expression"]
            res = entry["result"]
            print(f"  {colored(str(i), Color.DIM):>5}  {colored(ts, Color.DIM)}  "
                  f"{colored(expr, Color.YELLOW)} = {colored(res, Color.GREEN)}")

    def _save_history(self):
        try:
            with open(self.history_file, "w") as f:
                json.dump(self.history, f, indent=2)
        except (OSError, IOError):
            pass

    def _load_history(self):
        try:
            if os.path.exists(self.history_file):
                with open(self.history_file, "r") as f:
                    self.history = json.load(f)
        except (OSError, IOError, json.JSONDecodeError):
            self.history = []

    # ── Expression Evaluator ────────────────────────────────────────────

    def evaluate(self, expression):
        expr = expression.strip()
        if not expr:
            raise ValueError("Empty expression")

        # Replace display symbols with Python operators
        expr = expr.replace("×", "*").replace("÷", "/").replace("−", "-")
        expr = expr.replace("^", "**")

        # Build evaluation namespace
        safe_dict = {
            "__builtins__": {},
            "pi": math.pi,
            "e": math.e,
            "tau": math.tau,
            "inf": math.inf,
            "abs": self.abs,
            "sin": self.sin,
            "cos": self.cos,
            "tan": self.tan,
            "asin": self.asin,
            "acos": self.acos,
            "atan": self.atan,
            "log": self.log,
            "ln": self.ln,
            "log2": self.log2,
            "sqrt": self.sqrt,
            "cbrt": self.cbrt,
            "factorial": self.factorial,
            "fact": self.factorial,
            "perm": self.perm,
            "comb": self.comb,
            "floor": self.floor,
            "ceil": self.ceil,
            "pow": self.pow,
            "mod": self.mod,
            "min": min,
            "max": max,
            "sum": sum,
            "round": round,
            "M": self.memory,
        }

        # Handle implicit multiplication: 2pi, 2e, 2tau, 3(4+5)
        # Negative lookbehind ensures we don't break function names like log2(
        expr = re.sub(r'(?<![a-zA-Z])(\d)(\()', r'\1*\2', expr)
        expr = re.sub(r'(\d)(pi|e|tau)\b', r'\1*\2', expr)
        expr = re.sub(r'(\))(\d|[a-zA-Z(])', r'\1*\2', expr)

        result = eval(expr, safe_dict)

        if isinstance(result, float):
            if result == int(result) and abs(result) < 1e15:
                result = int(result)

        return result


# ─── Menu Display ────────────────────────────────────────────────────────────

def print_menu():
    angle_mode = "DEG" if calculator.use_degrees else "RAD"
    print()
    print(colored("  ┌─────────────┬─────────────┬──────────────┐", Color.BLUE))
    print(colored("  │  BASIC      │  SCIENTIFIC │  TRIGONOMETRY│", Color.BLUE))
    print(colored("  ├─────────────┼─────────────┼──────────────┤", Color.BLUE))
    print(colored("  │ +  Add       │ ln  Log(e)  │ sin          │", Color.WHITE))
    print(colored("  │ -  Subtract  │ log Log(10) │ cos          │", Color.WHITE))
    print(colored("  │ *  Multiply  │ log2        │ tan          │", Color.WHITE))
    print(colored("  │ /  Divide    │ sqrt        │ asin         │", Color.WHITE))
    print(colored("  │ ** Power     │ cbrt        │ acos         │", Color.WHITE))
    print(colored("  │ %  Modulus   │ factorial   │ atan         │", Color.WHITE))
    print(colored("  │ // Floor div │ perm/comb   │              │", Color.WHITE))
    print(colored("  ├─────────────┼─────────────┼──────────────┤", Color.BLUE))
    print(colored("  │  MEMORY      │  CONSTANTS   │  MISC       │", Color.BLUE))
    print(colored("  ├─────────────┼─────────────┼──────────────┤", Color.BLUE))
    print(colored(f"  │ MR  Recall   │ pi = 3.14.. │ hist history │", Color.YELLOW))
    print(colored(f"  │ M+ Add       │ e  = 2.71.. │ mode {angle_mode:4s}   │", Color.YELLOW))
    print(colored(f"  │ M- Subtract  │ tau = 6.28..│ clear hist   │", Color.YELLOW))
    print(colored(f"  │ MC  Clear    │             │ quit/exit    │", Color.YELLOW))
    print(colored("  └─────────────┴─────────────┴──────────────┘", Color.BLUE))
    print()
    print(colored("  Type any expression: e.g. 2+3, sqrt(16), sin(45), 3^2", Color.DIM))
    print(colored("  Or type 'help' for full list of commands.", Color.DIM))


def print_help():
    print()
    print(colored("  COMMANDS:", Color.BOLD + Color.CYAN))
    print()
    print(colored("  Basic Operations:", Color.BOLD))
    print("    +, -, *, /, ** (power), % (modulus)")
    print()
    print(colored("  Scientific Functions:", Color.BOLD))
    print("    sin(x), cos(x), tan(x)      - Trigonometry")
    print("    asin(x), acos(x), atan(x)   - Inverse trig")
    print("    ln(x)                        - Natural logarithm")
    print("    log(x)                       - Base-10 logarithm")
    print("    log2(x)                      - Base-2 logarithm")
    print("    sqrt(x)                      - Square root")
    print("    cbrt(x)                      - Cube root")
    print("    factorial(x) or fact(x)      - Factorial")
    print("    perm(n,r)                    - Permutation nPr")
    print("    comb(n,r)                    - Combination nCr")
    print("    floor(x), ceil(x)            - Rounding")
    print("    abs(x)                       - Absolute value")
    print("    pow(a,b), mod(a,b)           - Power & modulo")
    print("    min(a,b,...), max(a,b,...)   - Min / Max")
    print()
    print(colored("  Constants:", Color.BOLD))
    print("    pi, e, tau")
    print()
    print(colored("  Memory:", Color.BOLD))
    print("    MR  - Recall memory          M+ - Add to memory")
    print("    M-  - Subtract from memory   MC - Clear memory")
    print()
    print(colored("  Commands:", Color.BOLD))
    print("    hist / history  - Show calculation history")
    print("    clear hist      - Clear history")
    print("    mode            - Toggle DEG / RAD mode")
    print("    help            - Show this help message")
    print("    quit / exit     - Exit calculator")
    print()
    print(colored("  Examples:", Color.BOLD + Color.GREEN))
    print("    2 + 3 * 4                  -> 14")
    print("    sqrt(144) + 3^2            -> 15")
    print("    sin(30) + cos(60)          -> 1.0")
    print("    factorial(10)              -> 3628800")
    print("    comb(10, 3)                -> 120")
    print("    log(1000) + ln(e^2)        -> 5.0")
    print("    2 * pi                     -> 6.283...")
    print("    (3 + 4) * (2 - 1)          -> 7")


# ─── Command Handler ─────────────────────────────────────────────────────────

def handle_command(cmd):
    cmd_lower = cmd.strip().lower()

    if cmd_lower in ("quit", "exit", "q"):
        print(colored("\n  Goodbye! Thanks for using the calculator.", Color.GREEN))
        return False

    if cmd_lower in ("help", "h", "?"):
        print_help()
        return True

    if cmd_lower in ("hist", "history"):
        calculator.show_history()
        return True

    if cmd_lower in ("clear hist", "clear history", "clrh"):
        calculator.clear_history()
        print(colored("  History cleared.", Color.GREEN))
        return True

    if cmd_lower in ("mode",):
        calculator.use_degrees = not calculator.use_degrees
        mode = "DEGREES" if calculator.use_degrees else "RADIANS"
        print(colored(f"  Angle mode set to: {mode}", Color.CYAN))
        return True

    if cmd_lower == "mr":
        val = calculator.mem_recall()
        print(colored(f"  Memory = {val}", Color.MAGENTA))
        return True

    if cmd_lower == "m+":
        try:
            val = float(input("  Add to memory: "))
            calculator.mem_add(val)
            print(colored(f"  Memory = {calculator.memory}", Color.MAGENTA))
        except ValueError:
            print(colored("  Invalid number.", Color.RED))
        return True

    if cmd_lower == "m-":
        try:
            val = float(input("  Subtract from memory: "))
            calculator.mem_sub(val)
            print(colored(f"  Memory = {calculator.memory}", Color.MAGENTA))
        except ValueError:
            print(colored("  Invalid number.", Color.RED))
        return True

    if cmd_lower == "mc":
        calculator.mem_clear()
        print(colored("  Memory cleared.", Color.MAGENTA))
        return True

    return None


# ─── Main Loop ───────────────────────────────────────────────────────────────

calculator = Calculator()

def main():
    banner()
    print_menu()

    while True:
        try:
            prompt = colored("\n  calc", Color.BOLD + Color.GREEN) + colored(" > ", Color.DIM)
            user_input = input(prompt).strip()

            if not user_input:
                continue

            result = handle_command(user_input)
            if result is False:
                break
            if result is True:
                continue

            # Evaluate expression
            try:
                result = calculator.evaluate(user_input)
                print(colored(f"  = {result}", Color.BOLD + Color.GREEN))
                calculator.add_to_history(user_input, result)
            except ZeroDivisionError:
                print(colored("  Error: Division by zero!", Color.RED))
            except ValueError as e:
                print(colored(f"  Error: {e}", Color.RED))
            except SyntaxError:
                print(colored("  Error: Invalid syntax. Type 'help' for examples.", Color.RED))
            except NameError as e:
                print(colored(f"  Error: Unknown function or variable. {e}", Color.RED))
            except Exception as e:
                print(colored(f"  Error: {e}", Color.RED))

        except (KeyboardInterrupt, EOFError):
            print(colored("\n\n  Goodbye!", Color.GREEN))
            break


if __name__ == "__main__":
    main()
