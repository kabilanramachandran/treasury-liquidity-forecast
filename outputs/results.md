# Results — Treasury Liquidity Forecast (12 Months)

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Periods modelled:** 12
- **Total inflows (AED):** 21026050.78
- **Total outflows (AED):** 21708801.94
- **Net cash flow (AED):** -682751.16
- **Opening balance (AED):** 1800000
- **Closing balance (AED):** 1117248.84
- **Lowest closing balance (AED):** 46485.66
- **Period of lowest balance:** 2026-08
- **Periods with negative net flow:** 6
- **Average period net flow (AED):** -56895.93

## Interpretation

- Liquidity trough: AED 46,486 in 2026-08 — the period to protect with collections or payment timing.
- Sensitivity: a 10% inflow shortfall in every period would reduce the closing balance by AED 2,102,605 before any management action.
- Method: direct-method cash flow (receipts less payments), cumulative closing balance from the stated opening balance.

Full detail: `outputs/summary.csv`.
