"""
tests/test_operations.py
Parameterized unit tests for arithmetic operations.
All four operations are tested across multiple scenarios including edge cases.
"""

import pytest
from calculator.operations import add, subtract, multiply, divide


# ── add ──────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("a, b, expected", [
    (1, 2, 3),
    (-1, -1, -2),
    (0, 0, 0),
    (1.5, 2.5, 4.0),
    (-5, 5, 0),
    (1_000_000, 1_000_000, 2_000_000),
])
def test_add(a, b, expected):
    assert add(a, b) == expected


# ── subtract ─────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("a, b, expected", [
    (5, 3, 2),
    (0, 0, 0),
    (-3, -3, 0),
    (1.5, 0.5, 1.0),
    (10, 20, -10),
])
def test_subtract(a, b, expected):
    assert subtract(a, b) == expected


# ── multiply ──────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("a, b, expected", [
    (3, 4, 12),
    (0, 999, 0),
    (-2, 5, -10),
    (-3, -3, 9),
    (1.5, 2, 3.0),
    (1, 1, 1),
])
def test_multiply(a, b, expected):
    assert multiply(a, b) == expected


# ── divide ────────────────────────────────────────────────────────────────────

@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5.0),
    (7, 2, 3.5),
    (-9, 3, -3.0),
    (0, 5, 0.0),
    (1, 3, pytest.approx(0.3333, rel=1e-3)),
])
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Division by zero"):
        divide(10, 0)


def test_divide_by_zero_float():
    with pytest.raises(ValueError, match="Division by zero"):
        divide(3.14, 0.0)
