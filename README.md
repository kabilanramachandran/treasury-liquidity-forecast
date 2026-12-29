# Treasury Liquidity Forecast (12 Months)

**Monthly liquidity forecast with trough identification and inflow stress test.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: AP/AR, Working Capital & Treasury · Tools: Python, pandas

> Prepared as a board would read it: numbers first, method after.

![Treasury Liquidity Forecast (12 Months) — dashboard summary from sample data](outputs/dashboard.png)
*Board view from synthetic sample data — method proof, not real company results.*

![Treasury Liquidity Forecast (12 Months) — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Key numbers from the sample run

| Metric | Sample value |
|---|---:|
| Periods modelled | 12 |
| Total inflows (AED) | 21,026,051 |
| Total outflows (AED) | 21,708,802 |
| Net cash flow (AED) | -682,751 |
| Opening balance (AED) | 1,800,000 |
| Closing balance (AED) | 1,117,249 |

> **Insight:** Liquidity trough: AED 46,486 in 2026-08 — the period to protect with collections or payment timing.

## The problem it solves
Treasury decisions on facilities and deposits need a rolling twelve-month liquidity view, not a bank balance snapshot.

## Approach
1. Build a direct-method receipts/payments view by period.
2. Cumulate from the opening balance to find the liquidity trough.
3. Stress inflows by -10% to size the buffer needed.

## Skills on show — hire me for
This project demonstrates treasury liquidity forecasts with stress tests — and payment-run controls that stop duplicates before release. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Available for freelance/consulting engagements in this area: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python treasury_liquidity_forecast.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (12 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `treasury_liquidity_forecast.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Working capital, AP/AR management, Treasury, Cash-flow management · Python, pandas

## Limitations
Rules and rates here are documented sample inputs, not your company's policy. Nothing in this repo is tax, audit or investment advice.

---
Related projects: [accounts-payable-ageing-automation](https://github.com/kabilanramachandran/accounts-payable-ageing-automation) · [accounts-receivable-collections-prioritiser](https://github.com/kabilanramachandran/accounts-receivable-collections-prioritiser)
