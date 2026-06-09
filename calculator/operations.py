"""
Arithmetic operations for the calculator.

Each function takes two floats and returns a float (or raises on error).
Keeping operations separate from the REPL keeps the code DRY and testable.
"""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return a minus b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return a divided by b.

    Raises:
        ValueError: If b is zero.
    """
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b


# Maps user-facing operation names to callables — single source of truth (DRY).
OPERATIONS: dict[str, callable] = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}

MENU = """
┌─────────────────────────────┐
│     Interactive Calculator  │
├─────────────────────────────┤
│  Operations:                │
│    add       (+)            │
│    subtract  (-)            │
│    multiply  (*)            │
│    divide    (/)            │
│                             │
│  Type 'quit' to exit        │
└─────────────────────────────┘"""
