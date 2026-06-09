"""
tests/test_repl.py
Unit tests for the REPL interface.
Uses injected input/output functions so no real stdin/stdout is touched.
"""

import pytest
from calculator.repl import calculate, run
from calculator.operations import OPERATIONS


# ── calculate dispatcher ──────────────────────────────────────────────────────

@pytest.mark.parametrize("op, a, b, expected", [
    ("add", 2, 3, 5),
    ("subtract", 10, 4, 6),
    ("multiply", 3, 3, 9),
    ("divide", 9, 3, 3),
])
def test_calculate(op, a, b, expected):
    assert calculate(op, a, b) == expected


def test_calculate_divide_by_zero():
    with pytest.raises(ValueError):
        calculate("divide", 5, 0)


# ── REPL helpers ──────────────────────────────────────────────────────────────

def make_repl(inputs):
    """Return (input_fn, output_fn, captured_output_list) for a REPL run."""
    queue = list(inputs)
    output = []

    def input_fn():
        return queue.pop(0)

    def output_fn(msg=""):
        output.append(str(msg))

    return input_fn, output_fn, output


# ── quit immediately ──────────────────────────────────────────────────────────

def test_repl_quit():
    input_fn, output_fn, output = make_repl(["quit"])
    run(input_fn, output_fn)
    assert any("Goodbye" in line for line in output)


# ── successful calculation ────────────────────────────────────────────────────

@pytest.mark.parametrize("op, a, b, result_substr", [
    ("add", "3", "4", "7"),
    ("subtract", "10", "3", "7"),
    ("multiply", "6", "7", "42"),
    ("divide", "8", "2", "4"),
])
def test_repl_success(op, a, b, result_substr):
    input_fn, output_fn, output = make_repl([op, a, b, "quit"])
    run(input_fn, output_fn)
    combined = " ".join(output)
    assert result_substr in combined
    assert "Result" in combined


# ── invalid operation ─────────────────────────────────────────────────────────

def test_repl_invalid_operation():
    input_fn, output_fn, output = make_repl(["modulo", "quit"])
    run(input_fn, output_fn)
    combined = " ".join(output)
    assert "Unknown operation" in combined


# ── invalid first number ──────────────────────────────────────────────────────

def test_repl_invalid_first_number():
    input_fn, output_fn, output = make_repl(["add", "abc", "quit"])
    run(input_fn, output_fn)
    combined = " ".join(output)
    assert "not a valid number" in combined


# ── invalid second number ─────────────────────────────────────────────────────

def test_repl_invalid_second_number():
    input_fn, output_fn, output = make_repl(["add", "5", "xyz", "quit"])
    run(input_fn, output_fn)
    combined = " ".join(output)
    assert "not a valid number" in combined


# ── division by zero ──────────────────────────────────────────────────────────

def test_repl_division_by_zero():
    input_fn, output_fn, output = make_repl(["divide", "9", "0", "quit"])
    run(input_fn, output_fn)
    combined = " ".join(output)
    assert "Division by zero" in combined


# ── floating-point result ─────────────────────────────────────────────────────

def test_repl_float_result():
    input_fn, output_fn, output = make_repl(["divide", "1", "3", "quit"])
    run(input_fn, output_fn)
    combined = " ".join(output)
    assert "0.333" in combined


# ── whole number display (drops .0) ──────────────────────────────────────────

def test_repl_whole_number_display():
    input_fn, output_fn, output = make_repl(["add", "2", "3", "quit"])
    run(input_fn, output_fn)
    combined = " ".join(output)
    # result should be "5", not "5.0"
    assert "= 5" in combined
