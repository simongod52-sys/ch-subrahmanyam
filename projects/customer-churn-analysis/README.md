# Customer Churn Analysis

**Role focus:** Data Analyst / Business Analyst  
**Stack:** Python, Pandas, Matplotlib

## Business problem
A subscription business wants to understand which customer groups are more likely to leave.

## Analysis questions
- What percentage of customers churned?
- Does churn vary by contract type or tenure?
- Which customer segments need retention attention?
- What actions could improve customer retention?

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python analyze.py
```

The script uses a small illustrative dataset by default. You can provide a CSV containing `customer_id, tenure_months, contract_type, monthly_charges, churn`.

## Important
The included sample is synthetic and only demonstrates the analysis workflow. Do not present its results as findings about a real company. For a stronger portfolio, use a properly licensed public churn dataset and document its source.
