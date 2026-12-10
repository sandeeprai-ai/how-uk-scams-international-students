"""
Model 2: 10,000-Run Monte Carlo Sector Loss & UK Macro GDP Self-Sabotage Simulator.

Quantifies cumulative 4-year (2026-2030) financial destruction across UK higher
education and the wider UK economy using HESA £12.4B international fee baseline,
OfS/NAO 73-provider distress pool, and HEPI/London Economics' verified £100,000
net UK economic loss per vanished international student.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
REPORTS_DIR = ROOT_DIR / "reports"

N_SIMULATIONS = 10_000
BASE_INTL_TUITION_GBP_BN = 12.4       # HESA annual non-UK tuition income (£12.4B)
BASE_INTL_COHORT_STUDENTS = 404_500   # HEPI / London Economics cohort baseline
NET_UK_GDP_PER_STUDENT_GBP = 100_000  # £100k net UK economic value per student (£1B per 10k)
HORIZON_YEARS = 4                     # 2026-2030 cumulative collapse window


def run_loss_simulator() -> dict:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(2026)

    scenarios = [
        {
            "scenario_id": "baseline_bleed",
            "scenario_name": "1. Current Bleeding Trajectory (-15% Visas)",
            "visa_drop_mean": 0.16,
            "visa_drop_sd": 0.035,
            "revoked_unis_lam": 2.0,
            "inflation_cost_shock_bn": 0.85,
            "description": "Current post-2024 visa drop continues without recovery; slow university bleed.",
        },
        {
            "scenario_id": "visa_crackdown",
            "scenario_name": "2. Further Visa Crackdown + Fee Levy (-30%)",
            "visa_drop_mean": 0.30,
            "visa_drop_sd": 0.055,
            "revoked_unis_lam": 5.5,
            "inflation_cost_shock_bn": 1.35,
            "description": "Shorter Graduate Route + international student levy + £38.7k job wall kills demand.",
        },
        {
            "scenario_id": "bnu_contagion",
            "scenario_name": "3. BNU Domino Licence Revocations (-38%)",
            "visa_drop_mean": 0.38,
            "visa_drop_sd": 0.065,
            "revoked_unis_lam": 10.5,
            "inflation_cost_shock_bn": 1.75,
            "description": "Home Office strips 8-14 more Post-92 sponsor licences like BNU; panic sweeps overseas markets.",
        },
        {
            "scenario_id": "full_meltdown",
            "scenario_name": "4. Full UK Higher-Ed Meltdown (-48%)",
            "visa_drop_mean": 0.48,
            "visa_drop_sd": 0.075,
            "revoked_unis_lam": 16.0,
            "inflation_cost_shock_bn": 2.25,
            "description": "NAO's 15+ acute-risk universities exit/merge; overseas students abandon UK for Germany/UAE/Australia.",
        },
    ]

    summary_rows = []
    distributions = {}

    for sc in scenarios:
        # Simulate annual visa drop across 4-year horizon with compounding reputational drag
        drop_rates = np.clip(
            rng.normal(sc["visa_drop_mean"], sc["visa_drop_sd"], size=(N_SIMULATIONS, HORIZON_YEARS)),
            0.05,
            0.78,
        )
        # Reputational decay multiplier year-over-year (bad news compounds)
        decay_weights = np.array([0.85, 0.98, 1.08, 1.15])
        effective_drops = np.clip(drop_rates * decay_weights, 0.05, 0.82)

        # Direct annual tuition revenue lost (£B) + operating cost inflation shock
        annual_tuition_loss_bn = BASE_INTL_TUITION_GBP_BN * effective_drops
        revoked_unis = rng.poisson(sc["revoked_unis_lam"], size=N_SIMULATIONS)
        # Each revoked university triggers extra £45M-£85M immediate bailout/teach-out cost
        revocation_shock_bn = revoked_unis * rng.uniform(0.045, 0.085, size=N_SIMULATIONS)

        cum_uni_loss_4yr_bn = (
            annual_tuition_loss_bn.sum(axis=1)
            + HORIZON_YEARS * sc["inflation_cost_shock_bn"] * rng.uniform(0.85, 1.18, size=N_SIMULATIONS)
            + revocation_shock_bn
        )

        # Lost international student cohorts -> UK macro GDP self-sabotage (£100k per student)
        annual_lost_students = BASE_INTL_COHORT_STUDENTS * effective_drops
        cum_lost_students = annual_lost_students.sum(axis=1)
        # Conservative cohort-overlap factor (0.55) so we never double-count multi-year stays
        cum_macro_gdp_destroyed_bn = (
            cum_lost_students * NET_UK_GDP_PER_STUDENT_GBP * 0.55 / 1e9
        )

        # Total combined UK financial destruction (Universities + Wider Economy)
        # Note: university fees are part of GDP, so we report BOTH direct university loss
        # and total wider UK economic destruction cleanly without double-counting.
        annual_uni_shock_yr1_bn = annual_tuition_loss_bn[:, 0] + sc["inflation_cost_shock_bn"]
        stranded_students = revoked_unis * rng.uniform(1200, 3200, size=N_SIMULATIONS)
        staff_jobs_wiped = (
            cum_uni_loss_4yr_bn * rng.uniform(1450, 2150, size=N_SIMULATIONS)
        )

        row = {
            "scenario_id": sc["scenario_id"],
            "scenario_name": sc["scenario_name"],
            "yr1_uni_loss_median_gbp_bn": round(float(np.median(annual_uni_shock_yr1_bn)), 2),
            "cum_4yr_uni_loss_median_gbp_bn": round(float(np.median(cum_uni_loss_4yr_bn)), 2),
            "cum_4yr_uni_loss_p90_gbp_bn": round(float(np.percentile(cum_uni_loss_4yr_bn, 90)), 2),
            "cum_4yr_uk_gdp_destroyed_median_gbp_bn": round(float(np.median(cum_macro_gdp_destroyed_bn)), 2),
            "cum_4yr_uk_gdp_destroyed_p90_gbp_bn": round(float(np.percentile(cum_macro_gdp_destroyed_bn, 90)), 2),
            "median_revoked_or_failed_unis": int(np.median(revoked_unis)),
            "p90_revoked_or_failed_unis": int(np.percentile(revoked_unis, 90)),
            "median_students_stranded": int(np.median(stranded_students)),
            "median_staff_jobs_wiped": int(np.median(staff_jobs_wiped)),
            "description": sc["description"],
        }
        summary_rows.append(row)

        # Store 250-sample percentile histogram for frontend interactive plots
        hist_counts, hist_edges = np.histogram(cum_macro_gdp_destroyed_bn, bins=30)
        distributions[sc["scenario_id"]] = {
            "scenario_name": sc["scenario_name"],
            "gdp_loss_hist_counts": hist_counts.tolist(),
            "gdp_loss_hist_edges": [round(float(x), 2) for x in hist_edges.tolist()],
            "uni_loss_p10": round(float(np.percentile(cum_uni_loss_4yr_bn, 10)), 2),
            "uni_loss_p50": round(float(np.median(cum_uni_loss_4yr_bn)), 2),
            "uni_loss_p90": round(float(np.percentile(cum_uni_loss_4yr_bn, 90)), 2),
        }

    summary_df = pd.DataFrame(summary_rows)
    summary_df.to_csv(REPORTS_DIR / "monte_carlo_sector_losses.csv", index=False)

    payload = {
        "n_simulations_per_scenario": N_SIMULATIONS,
        "horizon": "2026-2030 (4 Years)",
        "scenarios": summary_rows,
        "distributions": distributions,
    }
    (REPORTS_DIR / "monte_carlo_distributions.json").write_text(json.dumps(payload, indent=2))
    return payload


if __name__ == "__main__":
    res = run_loss_simulator()
    print("[MODEL 2: MONTE CARLO £-LOSS SIMULATOR]")
    for s in res["scenarios"]:
        print(
            f"  - {s['scenario_name']}: "
            f"4-Yr Uni Loss £{s['cum_4yr_uni_loss_median_gbp_bn']}B | "
            f"UK GDP Wiped £{s['cum_4yr_uk_gdp_destroyed_median_gbp_bn']}B | "
            f"Jobs Wiped {s['median_staff_jobs_wiped']:,}"
        )
