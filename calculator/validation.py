"""
Input validation helpers.

Centralising validation here (DRY) means the REPL and tests share one
source of truth for what counts as valid input.
"""

from calculator.operations import OPERATIONS


def parse_number(text: str) -> float:
    """Convert *text* to float.

    Raises:
        ValueError: If text cannot be converted to a number.
    """
    try:
        return float(text.strip())
    except ValueError:
        raise ValueError(f"'{text.strip()}' is not a valid number.")


def validate_operation(text: str) -> str:
    """Return the normalised operation name if recognised.

    Raises:
        ValueError: If the operation is not supported.
    """
    op = text.strip().lower()
    if op not in OPERATIONS:
        valid = ", ".join(OPERATIONS.keys())
        raise ValueError(f"Unknown operation '{op}'. Choose from: {valid}.")
    return op
