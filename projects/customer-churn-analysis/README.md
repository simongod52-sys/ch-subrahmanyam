# Customer Churn Analysis

**Portfolio role:** Junior Data Analyst / Business Analyst  
**Stack:** Python, Pandas, Matplotlib

## What it does
- Validates customer records and normalizes common Yes/No churn values.
- Calculates overall churn rate.
- Compares churn by contract type and customer-tenure group.
- Exports CSV summaries, a chart, and a text summary.

## Run on Windows (PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analyze.py
```

Use your own CSV:
```powershell
python analyze.py .\customers.csv --output .\outputs
``

Required CSV columns: `customer_id, tenure_months, contract_type, monthly_charges, churn`. Churn values may be Yes/No, Y/N, 1/0, or true/false.

## Output
The `outputs/` directory contains `churn_by_contract.csv`, `churn_by_tenure.csv`, `churn_by_contract.png`, and `summary.txt`.

## Data note
The default dataset is synthetic and only demonstrates the analysis workflow. It is not evidence about a real business. For a stronger portfolio, use a properly licensed public dataset and cite its source.
