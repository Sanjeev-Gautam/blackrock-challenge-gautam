from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class Expense(BaseModel):
    date: datetime
    amount: float


class Transaction(BaseModel):
    date: datetime
    amount: float
    ceiling: float
    remanent: float


class InvalidTransaction(Transaction):
    message: str


class QPeriod(BaseModel):
    fixed: float
    start: datetime
    end: datetime


class PPeriod(BaseModel):
    extra: float
    start: datetime
    end: datetime


class KPeriod(BaseModel):
    start: datetime
    end: datetime


class ReturnRequest(BaseModel):
    age: int
    wage: float
    inflation: float
    q: List[QPeriod]
    p: List[PPeriod]
    k: List[KPeriod]
    transactions: List[Expense]