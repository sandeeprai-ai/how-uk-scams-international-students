"""
Model 5: UK Macro & Social Doom-Loop Forecaster (2016-2030).

Applies Holt's Linear Trend Exponential Smoothing (statsmodels) with residual
prediction intervals across 8 interlocking UK collapse metrics, computes the
cross-crisis Pearson correlation matrix, and calculates real-time £-per-second
bleed rates for the Autopsy Terminal tickers.
"""

from __future__ import annotations

import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from statsmodels.tsa.holtwinters import Holt

warnings.filterwarnings("ignore")

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
MACRO_PATH = ROOT_DIR / "data" / "processed" / "uk_macro_doom_timeseries.csv"
REPORTS_DIR = ROOT_DIR / "reports"

FORECAST_COLS = [
    ("national_debt_gbp_tn", "UK National Debt (£ Trillions)"),
    ("student_loan_debt_gbp_bn", "Student Loan Debt Mountain (£ Billions)"),
    ("avg_uk_private_rent_monthly_gbp", "Average UK Monthly Rent (£)"),
    ("apps_per_grad_job", "Applications Per Graduate Job"),
    ("race_hate_crimes_k", "Police-Recorded Race Hate Crimes (Thousands)"),
    ("homeless_households_temp_k", "Homeless Households in Temp Housing (Thousands)"),
    ("water_sector_debt_gbp_bn", "Water Monopoly Debt (£ Billions)"),
    ("ofs_high_risk_universities", "Universities at OfS Failure Risk (#)"),
]

FUTURE_YEARS = [2027, 2028, 2029, 2030]


def run_doom_loop_forecaster() -> dict:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(MACRO_PATH)

    forecast_records = []
    summary_2030 = {}

    for col, label in FORECAST_COLS:
        y = df[col].values.astype(float)
        # Fit Holt damped linear trend (fallback to linear slope if solver struggles)
        try:
            model = Holt(y, damped_trend=True, initialization_method="estimated").fit(
                smoothing_level=0.7, smoothing_trend=0.3, damping_trend=0.94, optimized=False
            )
            preds = model.forecast(len(FUTURE_YEARS))
            resid_std = float(np.std(y - model.fittedvalues))
        except Exception:
            slope, intercept = np.polyfit(np.arange(len(y)), y, 1)
            preds = intercept + slope * np.arange(len(y), len(y) + len(FUTURE_YEARS))
            resid_std = float(np.std(y - (intercept + slope * np.arange(len(y)))))

        # Record historical points
        for yr, val in zip(df["year"], y):
            forecast_records.append(
                {
                    "metric": col,
                    "label": label,
                    "year": int(yr),
                    "value": round(float(val), 2),
                    "lower_90": round(float(val), 2),
                    "upper_90": round(float(val), 2),
                    "is_forecast": False,
                }
            )
        # Record 2027-2030 projections with widening uncertainty cone
        for step, (yr, pred) in enumerate(zip(FUTURE_YEARS, preds), start=1):
            spread = 1.645 * resid_std * np.sqrt(step)
            forecast_records.append(
                {
                    "metric": col,
                    "label": label,
                    "year": int(yr),
                    "value": round(float(pred), 2),
                    "lower_90": round(float(max(pred - spread, 0.0)), 2),
                    "upper_90": round(float(pred + spread), 2),
                    "is_forecast": True,
                }
            )

        val_2016 = float(y[0])
        val_2026 = float(y[-1])
        val_2030 = float(preds[-1])
        summary_2030[col] = {
            "label": label,
            "val_2016": round(val_2016, 2),
            "val_2026": round(val_2026, 2),
            "forecast_2030": round(val_2030, 2),
            "change_2016_to_2030_pct": round((val_2030 - val_2016) / val_2016 * 100.0, 1),
        }

    # International student visas forecast (post-2022 collapse trajectory)
    visa_recent = df[df["year"] >= 2022]["intl_student_visas_k"].values.astype(float)
    # Structural decline trend under tightened UK visa rules
    v_last = float(visa_recent[-1])
    v_preds = [v_last * (0.92 ** k) for k in range(1, len(FUTURE_YEARS) + 1)]
    for yr, val in zip(df["year"], df["intl_student_visas_k"]):
        forecast_records.append(
            {
                "metric": "intl_student_visas_k",
                "label": "International Student Visas (Thousands)",
                "year": int(yr),
                "value": round(float(val), 1),
                "lower_90": round(float(val), 1),
                "upper_90": round(float(val), 1),
                "is_forecast": False,
            }
        )
    for step, (yr, pred) in enumerate(zip(FUTURE_YEARS, v_preds), start=1):
        forecast_records.append(
            {
                "metric": "intl_student_visas_k",
                "label": "International Student Visas (Thousands)",
                "year": int(yr),
                "value": round(float(pred), 1),
                "lower_90": round(float(max(pred - 18 * np.sqrt(step), 120)), 1),
                "upper_90": round(float(pred + 18 * np.sqrt(step)), 1),
                "is_forecast": True,
            }
        )
    summary_2030["intl_student_visas_k"] = {
        "label": "International Student Visas (Thousands)",
        "val_2016": float(df["intl_student_visas_k"].iloc[0]),
        "val_2022_peak": float(df["intl_student_visas_k"].max()),
        "val_2026": round(v_last, 1),
        "forecast_2030": round(float(v_preds[-1]), 1),
        "crash_from_2022_peak_to_2030_pct": round((v_preds[-1] - df["intl_student_visas_k"].max()) / df["intl_student_visas_k"].max() * 100.0, 1),
    }

    pd.DataFrame(forecast_records).to_csv(REPORTS_DIR / "doom_loop_forecast_2030.csv", index=False)

    # Cross-Crisis Correlation Matrix (proving every failure pillar surges in lockstep)
    corr_cols = [
        "national_debt_gbp_tn",
        "student_loan_debt_gbp_bn",
        "avg_uk_private_rent_monthly_gbp",
        "apps_per_grad_job",
        "nhs_waiting_list_millions",
        "race_hate_crimes_k",
        "homeless_households_temp_k",
        "water_sector_debt_gbp_bn",
        "ofs_high_risk_universities",
    ]
    corr_df = df[corr_cols].corr().round(3)
    corr_df.to_csv(REPORTS_DIR / "doom_loop_correlations.csv")

    # Live per-second bleed rates (31,536,000 seconds/year)
    secs_yr = 31_536_000.0
    bleed_rates = {
        "national_debt_base_gbp": 3_058_300_000_000,
        "national_debt_gbp_per_sec": round(115_000_000_000 / secs_yr, 2),       # ~£115B annual debt growth (~£3,647/sec)
        "student_debt_base_gbp": 294_600_000_000,
        "student_debt_gbp_per_sec": round(20_000_000_000 / secs_yr, 2),         # +£20B/yr -> +£634.20/sec!
        "agent_kickbacks_gbp_per_sec": round(520_000_000 / secs_yr, 2),         # £520M/yr -> £16.49/sec!
        "race_hate_crimes_per_day": round(107_926 / 365.0, 1),                  # ~295.7 race hate crimes EVERY DAY!
        "minutes_between_race_hate_crimes": round(525_600 / 107_926, 2),        # 1 every 4.87 minutes!
        "minutes_between_any_hate_crime": round(525_600 / 146_825, 2),          # 1 every 3.58 minutes!
        "shoplifting_offences_per_hour": round(516_000 / 8_760, 1),             # ~58.9/hr recorded!
        "summary_2030": summary_2030,
    }
    (REPORTS_DIR / "live_bleed_rates.json").write_text(json.dumps(bleed_rates, indent=2))
    return bleed_rates


if __name__ == "__main__":
    res = run_doom_loop_forecaster()
    print("[MODEL 5: UK DOOM-LOOP 2030 FORECASTER]")
    print(f"  Student Debt Bleed: +£{res['student_debt_gbp_per_sec']}/sec | Race Hate Crimes: {res['race_hate_crimes_per_day']}/day (1 every {res['minutes_between_race_hate_crimes']} mins)")
    for k, v in res["summary_2030"].items():
        print(f"  - {v['label']}: 2026={v['val_2026']} -> 2030 Forecast={v['forecast_2030']}")
