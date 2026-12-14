# Retail Sales Analysis

**Portfolio role:** Junior Data Analyst  
**Stack:** Python, Pandas, Matplotlib

## What it does
- Validates and cleans sales CSV data.
- Calculates revenue as quantity multiplied by unit price.
- Summarizes revenue by product, category, region, and month.
- Exports CSV summaries, a chart, and a text summary.

## Run on Windows (PowerShell)
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python analyze.py
```

The default run uses a small illustrative dataset. To analyze your own file:
```powershell
python analyze.py .\sales.csv --output .\outputs
``

Required CSV columns: `date, product, category, region, quantity, unit_price`.

## Output
The `outputs/` directory contains revenue summaries by product, region, category and month, `monthly_revenue.png`, and `summary.txt`.

## Data note
Default data is synthetic and only demonstrates the workflow. Do not describe sample results as actual company performance. Document the source and license of any real dataset you use.
