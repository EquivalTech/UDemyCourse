"""Tests for the calculator module.

Run with: pytest test_calculator.py -v
"""

import pytest
from calculator import add, subtract, multiply, divide, is_even, factorial


# ============================================================
# 1. BASIC TESTS - Simple assertions
# ============================================================

class TestAdd:
    """Tests for the add() function."""

    def test_add_positive_numbers(self):
        assert add(2, 3) == 5

    def test_add_negative_numbers(self):
        assert add(-1, -1) == -2

    def test_add_mixed_numbers(self):
        assert add(-1, 1) == 0

    def test_add_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)


class TestSubtract:
    """Tests for the subtract() function."""

    def test_subtract_positive_numbers(self):
        assert subtract(10, 3) == 7

    def test_subtract_result_negative(self):
        assert subtract(3, 10) == -7


class TestMultiply:
    """Tests for the multiply() function."""

    def test_multiply_positive_numbers(self):
        assert multiply(3, 4) == 12

    def test_multiply_by_zero(self):
        assert multiply(5, 0) == 0

    def test_multiply_negative_numbers(self):
        assert multiply(-3, -4) == 12


# ============================================================
# 2. TESTING EXCEPTIONS - Verify errors are raised correctly
# ============================================================

class TestDivide:
    """Tests for the divide() function."""

    def test_divide_normal(self):
        assert divide(10, 2) == 5.0

    def test_divide_returns_float(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero_raises_error(self):
        """Use pytest.raises to check that an exception is raised."""
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(10, 0)


# ============================================================
# 3. PARAMETRIZED TESTS - Run same test with different inputs
# ============================================================

class TestIsEven:
    """Tests for the is_even() function using parametrize."""

    @pytest.mark.parametrize("number, expected", [
        (0, True),
        (1, False),
        (2, True),
        (3, False),
        (100, True),
        (-4, True),
        (-7, False),
    ])
    def test_is_even(self, number, expected):
        assert is_even(number) == expected


# ============================================================
# 4. FIXTURES - Reusable test setup
# ============================================================

@pytest.fixture
def sample_numbers():
    """A fixture that provides sample test data."""
    return {"small": 5, "medium": 50, "large": 500}


class TestFactorial:
    """Tests for the factorial() function."""

    def test_factorial_zero(self):
        assert factorial(0) == 1

    def test_factorial_one(self):
        assert factorial(1) == 1

    def test_factorial_small_number(self, sample_numbers):
        """This test uses the sample_numbers fixture."""
        result = factorial(sample_numbers["small"])
        assert result == 120  # 5! = 120

    def test_factorial_ten(self):
        assert factorial(10) == 3628800

    def test_factorial_negative_raises_error(self):
        with pytest.raises(ValueError, match="not defined for negative"):
            factorial(-1)
