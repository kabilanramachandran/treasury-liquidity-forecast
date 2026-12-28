# Treasury Liquidity Forecast (12 Months)

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** AP/AR, Working Capital & Treasury · **Tools:** Python, pandas

## Problem
Treasury decisions on facilities and deposits need a rolling twelve-month liquidity view, not a bank balance snapshot.

## What this project does
Monthly liquidity forecast with trough identification and inflow stress test.

## Method
1. Build a direct-method receipts/payments view by period.
2. Cumulate from the opening balance to find the liquidity trough.
3. Stress inflows by -10% to size the buffer needed.

## How to run
```bash
pip install -r requirements.txt
python treasury_liquidity_forecast.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (12 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `treasury_liquidity_forecast.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Working capital, AP/AR management, Treasury, Cash-flow management · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Periods modelled: 12
- Total inflows (AED): 21026050.78
- Total outflows (AED): 21708801.94
- Net cash flow (AED): -682751.16
- Opening balance (AED): 1800000
- Closing balance (AED): 1117248.84

Full results: `outputs/results.md`.
