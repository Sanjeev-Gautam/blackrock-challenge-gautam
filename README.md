# BlackRock Challenge  
**Author:** Sanjeev Gautam  

---

# 1. Project Overview

This project implements a production-grade API system that simulates an automated retirement savings mechanism using expense rounding (micro-investments).

The system:

- Parses expense transactions
- Calculates rounding remanents
- Applies temporal constraints (q, p, k rules)
- Computes investment returns (NPS and Index Fund)
- Calculates tax benefits (NPS only)
- Adjusts returns for inflation
- Provides system performance metrics
- Is fully containerized using Docker

The implementation strictly follows the challenge specification.

---

# 2. Project Structure

```
blackrock-challenge/
│
├── app/
│ ├── main.py # API endpoints
│ ├── models.py # Data models (Pydantic)
│ ├── services.py # Core business logic
│ ├── utils.py # Financial utility functions
│ ├── performance.py # Performance metrics
│ └── init.py
│
├── test/
│ └── test_transactions.py
│
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── pytest.ini
└── README.md

```

---

# 3. Business Logic Processing Flow

Transaction processing follows this exact order:

## Step 1 – Ceiling + Remanent Calculation

Each expense is rounded to the next multiple of 100.

Example:
- Amount: 1519
- Ceiling: 1600
- Remanent: 81

Remanent = Ceiling - Original Amount

---

## Step 2 – q Period Rule (Fixed Override)

If a transaction date falls within a q period:

- The remanent is replaced with the fixed value.
- If multiple q periods match:
  - Use the one with the latest start date.
  - If same start date → use the first one in the list.

---

## Step 3 – p Period Rule (Extra Addition)

If a transaction date falls within p period(s):

- Add all extra amounts.
- p rules are cumulative.
- p applies even if q rule was applied.

---

## Step 4 – k Period Grouping

For each k period:

- Sum remanents independently.
- A transaction may belong to multiple k periods.
- Date ranges are inclusive.

---

## Step 5 – Return Calculation

Two investment instruments are supported:

| Instrument | Annual Rate | Tax Benefit |
|------------|-------------|-------------|
| NPS        | 7.11%       | Yes |
| Index Fund | 14.49%      | No |

Compound Interest Formula:

A = P × (1 + r)^t

Where:
- P = invested amount
- r = annual interest rate
- t = years until retirement

Inflation Adjustment:

Real Value = A / (1 + inflation)^t

---

# 4. NPS Tax Calculation

## Deduction Rules

- Maximum ₹2,00,000
- Maximum 10% of annual income
- Cannot exceed invested amount

Deduction:

NPS_Deduction = min(invested, 10% annual income, 200000)

Tax Benefit:

Tax(income) - Tax(income - deduction)

---

## Simplified Tax Slabs Used

- ₹0 – ₹7,00,000 → 0%
- ₹7,00,001 – ₹10,00,000 → 10%
- ₹10,00,001 – ₹12,00,000 → 15%
- ₹12,00,001 – ₹15,00,000 → 20%
- Above ₹15,00,000 → 30%

---

# 5. API Endpoints

## 1. Parse Transactions

POST  
`/blackrock/challenge/v1/transactions:parse`

Returns transactions enriched with ceiling and remanent.

---

## 2. Transaction Validator

POST  
`/blackrock/challenge/v1/transactions:validator`

Validates:
- Negative amounts
- Duplicate timestamps

---

## 3. Temporal Filter

POST  
`/blackrock/challenge/v1/transactions:filter`

Applies q and p rules.

---

## 4. Returns Calculation

POST  
`/blackrock/challenge/v1/returns:nps`

POST  
`/blackrock/challenge/v1/returns:index`

Returns:
- savingsByDates
- profit
- taxBenefit (NPS only)

---

## 5. Performance Endpoint

GET  
`/blackrock/challenge/v1/performance`

Returns:
- Execution time
- Memory usage (MB)
- Active thread count

---

# 6. Running Locally (Without Docker)

## Install Dependencies
```
pip install -r requirements.txt
```

## Start Server
```
uvicorn app.main:app --host 0.0.0.0 --port 5477
```

Swagger UI:
```
http://localhost:5477/docs or http://127.0.0.1:5477/docs
```

---

# 7. Running With Docker (Challenge Requirement)

## Build Docker Image
```
docker build -t blackrock-challenge-gautam-submission .
```

## Run Docker Container
```
docker run -d -p 5477:5477 blackrock-challenge-gautam-submission
```

Application runs at:
```
http://localhost:5477
```

---

# 9. Docker Configuration

- Base Image: python:3.11-slim (Debian-based Linux)
- Application Port: 5477
- Port Mapping: 5477:5477
- Production Uvicorn server
- No external dependencies required

---

# 10. Running Tests

Unit tests located in:

test/test_transactions.py


Test Coverage:
- Rounding logic
- Tax calculation
- Compound interest

Run tests:

pytest


---

# 11. Performance Considerations

- Linear O(n) transaction processing
- Efficient temporal filtering
- Memory monitoring included
- Stateless architecture
- Container-ready
- Designed for scalability toward large datasets

---

# 12. Assumptions

- Salary is pre-tax
- Age ≥ 60 → minimum investment period assumed 5 years
- Inflation is provided as percentage
- Timestamps are unique
- Simplified tax regime applied as specified

---

# 13. Compliance Checklist

- Public repository
- Default branch: main
- Dockerfile included
- compose.yaml included
- Unit tests included
- Port 5477 exposed
- Linux-based container
- No external services required

---

# 14. Conclusion

This implementation provides a clean, modular, production-ready financial API system that:

- Strictly adheres to business rules
- Supports complex temporal logic
- Performs financial return calculations accurately
- Is fully containerized
- Includes automated testing
- Is evaluator-ready

