"""
Model 7: Master AI UK Collapse Composite Index (0-100) + Isolation Forest Detector.

Combines 9 interlocking UK failure dimensions across 2016-2030 using Principal
Component Analysis (PC1) and an IsolationForest structural-breakdown anomaly
detector to track Britain's systemic collapse trajectory.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
MACRO_PATH = ROOT_DIR / "data" / "processed" / "uk_macro_doom_timeseries.csv"
FORECAST_PATH = ROOT_DIR / "reports" / "doom_loop_forecast_2030.csv"
REPORTS_DIR = ROOT_DIR / "reports"

INDEX_COLS = [
    "national_debt_gbp_tn",
    "student_loan_debt_gbp_bn",
    "avg_uk_private_rent_monthly_gbp",
    "apps_per_grad_job",
    "race_hate_crimes_k",
    "homeless_households_temp_k",
    "water_sector_debt_gbp_bn",
    "ofs_high_risk_universities",
]


def _stage_label(score: float) -> str:
    if score >= 90:
        return "SYSTEMIC COLLAPSE / FAILED ECONOMIC MODEL"
    if score >= 75:
        return "ACUTE STRUCTURAL CRISIS"
    if score >= 55:
        return "SEVERE DETERIORATION"
    return "EARLY STRUCTURAL ROT"


def run_collapse_composite_index() -> dict:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    macro = pd.read_csv(MACRO_PATH)
    fc = pd.read_csv(FORECAST_PATH)

    # Assemble complete 2016-2030 matrix across all 8 forecasted collapse indicators
    piv = fc[fc["metric"].isin(INDEX_COLS)].pivot(index="year", columns="metric", values="value").reset_index()
    piv = piv.sort_values("year").reset_index(drop=True)
    piv["is_forecast"] = piv["year"] > 2026

    # Add NHS waiting list (observed 2016-2026 + flat/elevated 7.4M-7.7M stress through 2030)
    nhs_map = dict(zip(macro["year"], macro["nhs_waiting_list_millions"]))
    nhs_map.update({2027: 7.48, 2028: 7.56, 2029: 7.64, 2030: 7.72})
    piv["nhs_waiting_list_millions"] = piv["year"].map(nhs_map)

    all_feats = INDEX_COLS + ["nhs_waiting_list_millions"]
    X = piv[all_feats].values.astype(float)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    pca = PCA(n_components=1, random_state=42)
    pc1 = pca.fit_transform(X_scaled).ravel()
    # Ensure PC1 increases as collapse worsens (2030 > 2016)
    if pc1[-1] < pc1[0]:
        pc1 = -pc1
        loadings = -pca.components_[0]
    else:
        loadings = pca.components_[0]

    # Map PC1 cleanly onto 22..98 collapse scale (2016 baseline already deteriorating -> 2030 near 98)
    pc1_min, pc1_max = float(pc1.min()), float(pc1.max())
    collapse_score = 22.0 + (pc1 - pc1_min) / (pc1_max - pc1_min) * 76.0
    collapse_score = np.round(collapse_score, 1)

    # IsolationForest fitted on earlier years (2016-2021) to detect structural-breakdown regime shift
    iso = IsolationForest(n_estimators=200, contamination=0.1, random_state=42)
    iso.fit(X_scaled[piv["year"] <= 2021])
    raw_anom = -iso.decision_function(X_scaled)
    anom_norm = np.clip((raw_anom - raw_anom.min()) / (raw_anom.max() - raw_anom.min() + 1e-9) * 100.0, 0, 100)

    out = pd.DataFrame({
        "year": piv["year"].astype(int),
        "is_forecast": piv["is_forecast"],
        "uk_collapse_score_0_100": collapse_score,
        "isolation_forest_anomaly_0_100": np.round(anom_norm, 1),
        "collapse_stage": [_stage_label(s) for s in collapse_score],
    })
    out.to_csv(REPORTS_DIR / "uk_collapse_composite_index.csv", index=False)

    loadings_dict = {
        feat: round(float(val), 4) for feat, val in zip(all_feats, loadings)
    }
    summary = {
        "n_pillars_combined": len(all_feats),
        "pca_pc1_explained_variance_pct": round(float(pca.explained_variance_ratio_[0] * 100.0), 1),
        "score_2016": float(out.loc[out["year"] == 2016, "uk_collapse_score_0_100"].iloc[0]),
        "score_2022": float(out.loc[out["year"] == 2022, "uk_collapse_score_0_100"].iloc[0]),
        "score_2026": float(out.loc[out["year"] == 2026, "uk_collapse_score_0_100"].iloc[0]),
        "score_2030_forecast": float(out.loc[out["year"] == 2030, "uk_collapse_score_0_100"].iloc[0]),
        "stage_2026": str(out.loc[out["year"] == 2026, "collapse_stage"].iloc[0]),
        "stage_2030": str(out.loc[out["year"] == 2030, "collapse_stage"].iloc[0]),
        "pc1_loadings": loadings_dict,
    }
    (REPORTS_DIR / "collapse_index_summary.json").write_text(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    res = run_collapse_composite_index()
    print("[MODEL 7: MASTER AI UK COLLAPSE COMPOSITE INDEX]", json.dumps(res, indent=2))
