# Retail Sales Analysis

**Role focus:** Junior Data Analyst  
**Stack:** Python, Pandas, Matplotlib, Jupyter Notebook

## Business problem
A retailer wants to understand revenue trends, best-selling products, and regional performance.

## Analysis questions
- What is total revenue and how does it change over time?
- Which products and categories generate the most revenue?
- Which regions perform best?
- Are there seasonal sales patterns?

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python analyze.py
```

The script creates a small example dataset when no CSV is supplied. To analyze your own data, pass a CSV with `date, product, category, region, quantity, unit_price` columns:

```bash
python analyze.py path/to/sales.csv
``

## Portfolio deliverables to add
Include a cleaned dataset, charts, a short findings report, and recommendations supported by the data.
