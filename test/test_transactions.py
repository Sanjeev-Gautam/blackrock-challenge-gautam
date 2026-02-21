"""
Test Type: Unit Test
Validation:
1. Rounding logic
2. Tax calculation
3. Compound interest

Run command:
pytest test/test_transactions.py
"""

from app.utils import round_to_next_100, calculate_tax, compound_interest


def test_rounding():
    ceiling, rem = round_to_next_100(1519)
    assert ceiling == 1600
    assert rem == 81


def test_tax():
    tax = calculate_tax(800000)
    assert tax == 10000


def test_compound():
    result = compound_interest(100, 0.10, 2)
    assert round(result, 2) == 121.0