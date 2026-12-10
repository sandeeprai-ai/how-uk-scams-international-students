"""
Model 8: Developing-Nation Student Cash Drain & UK Millionaire/Doctor Brain-Drain Engine.

Quantifies:
  1. Multi-year £ Billions drained by Britain from 7 top source nations
     (India, China, Nigeria, Pakistan, Bangladesh, Ghana, Nepal) + FX crash pain.
  2. UK wealth & lifetime fiscal tax loss from 16,500 fleeing millionaires
     (Henley & Partners), departing NHS junior doctors, and emigrating STEM grads.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
COUNTRIES_PATH = ROOT_DIR / "data" / "processed" / "uk_country_victims.csv"
SEWAGE_PATH = ROOT_DIR / "data" / "processed" / "uk_sewage_and_water_shame.csv"
HS2_PATH = ROOT_DIR / "data" / "processed" / "uk_hs2_global_humiliation.csv"
REPORTS_DIR = ROOT_DIR / "reports"


def run_brain_drain_and_victim_model() -> dict:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    cdf = pd.read_csv(COUNTRIES_PATH)
    sewage = pd.read_csv(SEWAGE_PATH)
    hs2 = pd.read_csv(HS2_PATH)

    # 5-year cumulative capital drained from each country into UK fees/visas/rent
    cdf["cum_5yr_gbp_bn_drained"] = (cdf["annual_gbp_m_drained"] * 5.0 / 1000.0).round(2)
    # Effective FX-adjusted real loan pain multiplier in home currency
    cdf["effective_home_loan_pain_pct"] = (
        cdf["typical_loan_apr_pct"] + cdf["fx_5yr_crash_pct"] / 5.0
    ).round(1)
    cdf["total_3yr_loss_home_currency"] = (
        np.abs(cdf["median_3yr_loss_gbp"]) * cdf["fx_per_gbp"]
    ).round(0)
    cdf = cdf.sort_values("cum_5yr_gbp_bn_drained", ascending=False).reset_index(drop=True)
    cdf.to_csv(REPORTS_DIR / "country_victim_drain.csv", index=False)

    # UK Brain-Drain & Wealth Exodus Fiscal Destruction Model
    # 16,500 HNWIs leaving x conservative £4.2M avg portable wealth = £69.3B wealth walking out
    # + £140k/yr lost income/CGT/VAT tax over 10 yrs = £23.1B fiscal bleed
    millionaires_leaving = 16_500
    private_wealth_exodus_gbp_bn = round(millionaires_leaving * 4.2 / 1_000.0, 1)
    millionaire_10yr_tax_lost_gbp_bn = round(millionaires_leaving * 0.14 * 10 / 1_000.0, 1)

    # NHS junior/resident doctors emigrating (~4,000/yr x £250k UK medical training sunk cost)
    doctors_leaving_annual = 4_000
    nhs_doctor_training_sunk_loss_gbp_bn_5yr = round(doctors_leaving_annual * 5 * 250_000 / 1e9, 2)

    hs2_uk_cpm = float(hs2.loc[hs2["country"] == "United Kingdom", "cost_per_mile_gbp_m"].iloc[0])
    hs2_china_cpm = float(hs2.loc[hs2["country"] == "China", "cost_per_mile_gbp_m"].iloc[0])
    hs2_spain_cpm = float(hs2.loc[hs2["country"] == "Spain", "cost_per_mile_gbp_m"].iloc[0])

    summary = {
        "top_7_nations_annual_gbp_bn_drained": round(float(cdf["annual_gbp_m_drained"].sum() / 1000.0), 2),
        "top_7_nations_5yr_gbp_bn_drained": round(float(cdf["cum_5yr_gbp_bn_drained"].sum()), 2),
        "india_5yr_gbp_bn_drained": float(cdf.loc[cdf["country"] == "India", "cum_5yr_gbp_bn_drained"].iloc[0]),
        "nigeria_5yr_gbp_bn_drained": float(cdf.loc[cdf["country"] == "Nigeria", "cum_5yr_gbp_bn_drained"].iloc[0]),
        "millionaires_fleeing_uk_proj": millionaires_leaving,
        "private_wealth_exodus_gbp_bn": private_wealth_exodus_gbp_bn,
        "millionaire_10yr_uk_tax_lost_gbp_bn": millionaire_10yr_tax_lost_gbp_bn,
        "nhs_doctor_training_sunk_loss_5yr_gbp_bn": nhs_doctor_training_sunk_loss_gbp_bn_5yr,
        "total_water_net_debt_gbp_bn": round(float(sewage["net_debt_gbp_bn"].sum()), 2),
        "total_annual_raw_sewage_spills": int(sewage["annual_sewage_spills"].sum()),
        "total_annual_sewage_spill_hours_m": round(float(sewage["spill_hours_k"].sum() / 1000.0), 2),
        "hs2_cost_multiple_vs_china": round(hs2_uk_cpm / hs2_china_cpm, 1),
        "hs2_cost_multiple_vs_spain": round(hs2_uk_cpm / hs2_spain_cpm, 1),
    }
    (REPORTS_DIR / "brain_drain_loss_summary.json").write_text(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    res = run_brain_drain_and_victim_model()
    print("[MODEL 8: VICTIM DRAIN, SEWAGE, HS2 & EXODUS ENGINE]", json.dumps(res, indent=2))
