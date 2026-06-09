# Interactive Calculator — IT 340 Module 3

A command-line calculator built with Python, featuring a **REPL interface**, full input validation, error handling, 100% test coverage, and a GitHub Actions CI pipeline.

---

## Project Structure

```
calculator/
├── .github/
│   └── workflows/
│       └── ci.yml          # GitHub Actions — runs tests on every push
├── calculator/             # Application package
│   ├── __init__.py
│   ├── operations.py       # Pure arithmetic functions + operation registry
│   ├── validation.py       # Input validation helpers
│   └── repl.py             # REPL loop (injectable I/O for testability)
├── tests/
│   ├── __init__.py
│   ├── test_operations.py  # Parameterized tests for all four operations
│   ├── test_validation.py  # Tests for parse_number and validate_operation
│   ├── test_repl.py        # Tests for REPL code paths
│   └── test_repl_defaults.py  # Covers default stdin/stdout fallback
├── main.py                 # Entry point
├── requirements.txt
└── setup.cfg               # pytest + coverage config
```

---

## Setup

### Prerequisites
- Python 3.11 or 3.12
- Git

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/calculator.git
cd calculator

# 2. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

---

## Usage

```bash
python main.py
```

You will see a menu and a prompt loop:

```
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
└─────────────────────────────┘

Enter operation (add/subtract/multiply/divide) or 'quit': add
Enter first number: 10
Enter second number: 5
  ✓ Result: 10.0 add 5.0 = 15
```

### Supported operations
| Command    | Symbol | Example         |
|------------|--------|-----------------|
| `add`      | +      | 3 + 4 = 7       |
| `subtract` | −      | 10 − 3 = 7      |
| `multiply` | ×      | 6 × 7 = 42      |
| `divide`   | ÷      | 8 ÷ 2 = 4       |

### Error handling
- **Invalid operation** — displays the list of valid operations and loops back
- **Non-numeric input** — notifies the user and loops back
- **Division by zero** — displays a clear error and loops back
- Type `quit` at any prompt to exit

---

## Running Tests

```bash
# Run all tests with coverage report
pytest --cov=calculator --cov-report=term-missing --cov-fail-under=100
```

Expected output:
```
60 passed in 0.xx s
Total coverage: 100%
```

---

## CI/CD

GitHub Actions runs the full test suite on every push and pull request against all supported Python versions (3.11, 3.12).

The pipeline **fails** if:
- Any test fails
- Coverage drops below 100%

See `.github/workflows/ci.yml` for details.

---

## Design Notes

- **DRY**: The `OPERATIONS` dict in `operations.py` is the single source of truth — the REPL, validation, and tests all reference it rather than hardcoding operation names.
- **Separation of concerns**: arithmetic (`operations.py`), validation (`validation.py`), and I/O (`repl.py`) are kept in separate modules.
- **Testability**: `run()` accepts injectable `input_fn`/`output_fn` so the REPL can be tested without touching real stdin/stdout.
