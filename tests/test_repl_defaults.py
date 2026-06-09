"""
tests/test_repl_defaults.py
Covers the default input/output fallback branches in run().
"""

from unittest.mock import patch
from calculator.repl import run


def test_run_uses_default_input_output():
    """Verify run() works with real stdin/stdout (mocked for automation)."""
    inputs = iter(["quit"])
    with patch("builtins.input", side_effect=inputs), \
         patch("builtins.print") as mock_print:
        run()  # no custom input_fn / output_fn → exercises lines 36 & 38
    # Goodbye should have been printed
    printed = " ".join(str(c) for call in mock_print.call_args_list
                       for c in call.args)
    assert "Goodbye" in printed
