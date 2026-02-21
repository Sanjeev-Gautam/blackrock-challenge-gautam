from typing import List
from .models import *
from .utils import *
from collections import defaultdict


def build_transactions(expenses: List[Expense]):
    transactions = []
    for e in expenses:
        ceiling, rem = round_to_next_100(e.amount)
        transactions.append(Transaction(
            date=e.date,
            amount=e.amount,
            ceiling=ceiling,
            remanent=rem
        ))
    return transactions


def validate_transactions(wage: float, transactions: List[Transaction]):
    valid = []
    invalid = []
    seen_dates = set()

    for t in transactions:
        if t.amount < 0:
            invalid.append(InvalidTransaction(**t.dict(),
                                              message="Negative amounts not allowed"))
        elif t.date in seen_dates:
            invalid.append(InvalidTransaction(**t.dict(),
                                              message="Duplicate transaction"))
        else:
            seen_dates.add(t.date)
            valid.append(t)

    return {"valid": valid, "invalid": invalid}


def apply_temporal_rules(transactions, q_periods, p_periods):
    for t in transactions:

        # Step 2: q override
        matching_q = [q for q in q_periods if q.start <= t.date <= q.end]
        if matching_q:
            latest = max(matching_q, key=lambda x: x.start)
            t.remanent = latest.fixed

        # Step 3: p additions
        matching_p = [p for p in p_periods if p.start <= t.date <= p.end]
        for p in matching_p:
            t.remanent += p.extra

    return transactions


def group_by_k(transactions, k_periods):
    results = []
    for k in k_periods:
        total = sum(t.remanent for t in transactions
                    if k.start <= t.date <= k.end)
        results.append({
            "start": k.start,
            "end": k.end,
            "amount": total
        })
    return results


def calculate_returns(data: ReturnRequest, instrument="nps"):
    transactions = build_transactions(data.transactions)
    transactions = apply_temporal_rules(transactions, data.q, data.p)

    grouped = group_by_k(transactions, data.k)

    years = max(60 - data.age, 5)

    for g in grouped:
        P = g["amount"]

        if instrument == "nps":
            final = compound_interest(P, 0.0711, years)

            annual_income = data.wage * 12
            deduction = min(P, annual_income * 0.10, 200000)
            tax_benefit = calculate_tax(annual_income) - \
                          calculate_tax(annual_income - deduction)

            real = inflation_adjust(final, data.inflation / 100, years)

            g["profit"] = round(real - P, 2)
            g["taxBenefit"] = round(tax_benefit, 2)

        else:
            final = compound_interest(P, 0.1449, years)
            real = inflation_adjust(final, data.inflation / 100, years)
            g["profit"] = round(real - P, 2)
            g["taxBenefit"] = 0

    return grouped