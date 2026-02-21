import math


def round_to_next_100(x: float):
    ceiling = math.ceil(x / 100) * 100
    return ceiling, ceiling - x


def compound_interest(P, r, years):
    return P * ((1 + r) ** years)


def inflation_adjust(value, inflation, years):
    return value / ((1 + inflation) ** years)


def calculate_tax(income):
    tax = 0
    if income > 1500000:
        tax += (income - 1500000) * 0.30
        income = 1500000
    if income > 1200000:
        tax += (income - 1200000) * 0.20
        income = 1200000
    if income > 1000000:
        tax += (income - 1000000) * 0.15
        income = 1000000
    if income > 700000:
        tax += (income - 700000) * 0.10
    return tax