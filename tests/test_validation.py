"""
tests/test_validation.py
Unit tests for input validation helpers.
"""

import pytest
from calculator.validation import parse_number, validate_operation


# ── parse_number ──────────────────────────────────────────────────────────────

@pytest.mark.parametrize("text, expected", [
    ("42", 42.0),
    ("  3.14  ", 3.14),
    ("-7", -7.0),
    ("0", 0.0),
    ("1e3", 1000.0),
])
def test_parse_number_valid(text, expected):
    assert parse_number(text) == expected


@pytest.mark.parametrize("text", [
    "abc",
    "",
    "   ",
    "1.2.3",
    "one",
])
def test_parse_number_invalid(text):
    with pytest.raises(ValueError, match="not a valid number"):
        parse_number(text)


# ── validate_operation ────────────────────────────────────────────────────────

@pytest.mark.parametrize("text, expected", [
    ("add", "add"),
    ("ADD", "add"),
    ("  subtract  ", "subtract"),
    ("Multiply", "multiply"),
    ("DIVIDE", "divide"),
])
def test_validate_operation_valid(text, expected):
    assert validate_operation(text) == expected


@pytest.mark.parametrize("text", [
    "modulo",
    "power",
    "",
    "123",
])
def test_validate_operation_invalid(text):
    with pytest.raises(ValueError, match="Unknown operation"):
        validate_operation(text)
