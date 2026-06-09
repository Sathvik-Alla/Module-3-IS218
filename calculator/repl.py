"""
REPL (Read-Eval-Print Loop) for the interactive calculator.

The `run` function is the single entry-point so it can be unit-tested
by injecting custom input/output streams.
"""

import sys
from typing import TextIO

from calculator.operations import MENU, OPERATIONS
from calculator.validation import parse_number, validate_operation


def _prompt(message: str, input_fn, output_fn) -> str:
    """Write *message* then read and return a line of input."""
    output_fn(message)
    return input_fn()


def calculate(operation: str, a: float, b: float) -> float:
    """Dispatch *operation* to the matching arithmetic function."""
    return OPERATIONS[operation](a, b)


def run(input_fn=None, output_fn=None) -> None:
    """Start the calculator REPL.

    Args:
        input_fn:  Callable that returns a line of text (default: input()).
        output_fn: Callable that accepts a string to display (default: print).

    Injecting these makes the REPL fully testable without touching stdin/stdout.
    """
    if input_fn is None:
        input_fn = input
    if output_fn is None:
        output_fn = print

    output_fn(MENU)

    while True:
        output_fn("")  # blank line for readability

        # ── step 1: choose operation ────────────────────────────────────────
        raw_op = _prompt("Enter operation (add/subtract/multiply/divide) or 'quit': ",
                         input_fn, output_fn)

        if raw_op.strip().lower() == "quit":
            output_fn("Goodbye!")
            break

        try:
            operation = validate_operation(raw_op)
        except ValueError as exc:
            output_fn(f"  ✗ {exc}")
            continue

        # ── step 2: first number ────────────────────────────────────────────
        raw_a = _prompt("Enter first number: ", input_fn, output_fn)
        try:
            a = parse_number(raw_a)
        except ValueError as exc:
            output_fn(f"  ✗ {exc}")
            continue

        # ── step 3: second number ───────────────────────────────────────────
        raw_b = _prompt("Enter second number: ", input_fn, output_fn)
        try:
            b = parse_number(raw_b)
        except ValueError as exc:
            output_fn(f"  ✗ {exc}")
            continue

        # ── step 4: compute & display ───────────────────────────────────────
        try:
            result = calculate(operation, a, b)
        except ValueError as exc:          # e.g. division by zero
            output_fn(f"  ✗ {exc}")
            continue

        # Format: drop the .0 for whole numbers to keep output clean.
        formatted = int(result) if result == int(result) else result
        output_fn(f"  ✓ Result: {a} {raw_op.strip()} {b} = {formatted}")
