# Monday Brand Analysis 01 - M-PESA Revenue Intelligence (FY22-FY25)

## Run on Windows (PowerShell)
```powershell
cd path\to\mpesa
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```
If activation is blocked: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.

## Features
Year and category filters, Reset, 1Y-4Y period selector, dynamic KPIs/titles/insights, Plotly charts, Presentation mode toggle (hides the sidebar for screen recording).

## Data and methodology
- `data/mpesa_revenue.csv` holds the supplied category figures (KSh billions). `reported_total` is filled only where checked against Safaricom: FY25 = 161.12 (Kenya M-PESA, KSh 161,118.6M, +15.2%).
- Category sums are rounded, so FY25 sums to 161.10. FY22-FY24 official totals are **not verified**; the dashboard uses and labels category sums there.
- Growth rates and contributions are calculated in code. The category figures themselves still need checking against the booklet.

