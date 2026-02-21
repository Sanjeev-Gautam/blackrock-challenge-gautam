from fastapi import FastAPI
from .models import *
from .services import *
from .performance import get_performance

app = FastAPI()


@app.post("/blackrock/challenge/v1/transactions:parse")
def parse(expenses: list[Expense]):
    return build_transactions(expenses)


@app.post("/blackrock/challenge/v1/transactions:validator")
def validate(wage: float, transactions: list[Transaction]):
    return validate_transactions(wage, transactions)


@app.post("/blackrock/challenge/v1/transactions:filter")
def filter_temporal(data: ReturnRequest):
    transactions = build_transactions(data.transactions)
    transactions = apply_temporal_rules(transactions, data.q, data.p)
    return {"valid": transactions, "invalid": []}


@app.post("/blackrock/challenge/v1/returns:nps")
def returns_nps(data: ReturnRequest):
    return calculate_returns(data, instrument="nps")


@app.post("/blackrock/challenge/v1/returns:index")
def returns_index(data: ReturnRequest):
    return calculate_returns(data, instrument="index")


@app.get("/blackrock/challenge/v1/performance")
def performance():
    return get_performance()