#!/usr/bin/env python3
"""Treasury Liquidity Forecast (12 Months)

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python treasury_liquidity_forecast.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Treasury Liquidity Forecast (12 Months)", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_treasury_liquidity_forecast():
    df = load_data()

    df = df.sort_values("period")
    df["net_cash_flow"] = df["inflows_aed"] - df["outflows_aed"]
    opening = 1800000
    df["closing_balance"] = opening + df["net_cash_flow"].cumsum()
    low = df.loc[df["closing_balance"].idxmin()]
    metrics = {
        "Periods modelled": int(len(df)),
        "Total inflows (AED)": round(float(df["inflows_aed"].sum()), 2),
        "Total outflows (AED)": round(float(df["outflows_aed"].sum()), 2),
        "Net cash flow (AED)": round(float(df["net_cash_flow"].sum()), 2),
        "Opening balance (AED)": opening,
        "Closing balance (AED)": round(float(df["closing_balance"].iloc[-1]), 2),
        "Lowest closing balance (AED)": round(float(low["closing_balance"]), 2),
        "Period of lowest balance": str(low["period"]),
        "Periods with negative net flow": int((df["net_cash_flow"] < 0).sum()),
        "Average period net flow (AED)": round(float(df["net_cash_flow"].mean()), 2),
    }
    summary = df[["period", "inflows_aed", "outflows_aed", "net_cash_flow", "closing_balance"]]
    notes = [
        f"Liquidity trough: AED {low['closing_balance']:,.0f} in {low['period']} — the period to protect with collections or payment timing.",
        "Sensitivity: a 10% inflow shortfall in every period would reduce the closing balance by "
        f"AED {0.10 * df['inflows_aed'].sum():,.0f} before any management action.",
        "Method: direct-method cash flow (receipts less payments), cumulative closing balance from the stated opening balance.",
    ]

    summary = summary.rename(columns={'closing_balance': 'closing_liquidity_aed', 'net_cash_flow': 'net_liquidity_flow_aed'})
    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_treasury_liquidity_forecast()
    write_outputs(_metrics, _summary, _notes)
