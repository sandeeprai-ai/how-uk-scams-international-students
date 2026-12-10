"""
Model 4: UK Monopoly & Cartel Extraction Analyzer (PCA + K-Means + Markup Forensics).

Clusters Britain's 8 major state/private monopolies & cartels squeezing foreign
students and UK residents, and calculates total captive extraction scale.
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
MONOPOLIES_PATH = ROOT_DIR / "data" / "processed" / "uk_monopolies_cartels.csv"
VISA_PATH = ROOT_DIR / "data" / "processed" / "uk_visa_monopoly_markups.csv"
REPORTS_DIR = ROOT_DIR / "reports"


def run_monopoly_analyzer() -> dict:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    mono = pd.read_csv(MONOPOLIES_PATH)
    visa = pd.read_csv(VISA_PATH)

    feats = ["captive_lockin_score", "effective_markup_pct", "scale_gbp_bn", "exploitation_index"]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(mono[feats])

    pca = PCA(n_components=2, random_state=42)
    coords = pca.fit_transform(X_scaled)
    mono["pca_extraction_axis_1"] = coords[:, 0].round(3)
    mono["pca_extraction_axis_2"] = coords[:, 1].round(3)

    kmeans = KMeans(n_clusters=3, n_init=20, random_state=42)
    raw_clusters = kmeans.fit_predict(X_scaled)

    # Label clusters deterministically by severity
    cluster_means = (
        pd.DataFrame({"c": raw_clusters, "m": mono["effective_markup_pct"], "s": mono["scale_gbp_bn"]})
        .groupby("c")
        .mean()
    )
    highest_markup_c = int(cluster_means["m"].idxmax())
    remaining = [c for c in cluster_means.index if c != highest_markup_c]
    highest_scale_c = int(cluster_means.loc[remaining, "s"].idxmax())
    other_c = [c for c in remaining if c != highest_scale_c][0]

    label_map = {
        highest_markup_c: "STATE MONOPOLY EXTORTION (600%-810% MARKUP)",
        highest_scale_c: "CAPTIVE UTILITY & INFRASTRUCTURE CARTEL (£76B+ DEBT)",
        other_c: "HIGHER-ED & HOUSING EXTRACTION FUNNEL",
    }
    mono["cartel_cluster"] = [label_map[int(c)] for c in raw_clusters]
    mono = mono.sort_values("exploitation_index", ascending=False).reset_index(drop=True)
    mono.to_csv(REPORTS_DIR / "monopoly_clusters.csv", index=False)

    summary = {
        "n_monopolies_audited": int(len(mono)),
        "pca_explained_variance_pct": [round(float(v * 100), 1) for v in pca.explained_variance_ratio_],
        "total_monopoly_extraction_and_debt_scale_gbp_bn": round(float(mono["scale_gbp_bn"].sum()), 2),
        "avg_captive_lockin_score": round(float(mono["captive_lockin_score"].mean()), 1),
        "peak_government_visa_markup_pct": round(float(visa.loc[visa["visa_product"].str.contains("Graduate"), "markup_pct"].iloc[0]), 1),
        "peak_outsourced_priority_markup_pct": round(float(visa["markup_pct"].max()), 1),
        "total_visa_profit_across_student_to_ilr_gbp": int(
            visa.loc[
                visa["visa_product"].isin([
                    "Student Visa (1-Yr Master's)",
                    "Graduate Route Visa (2 Years)",
                    "Skilled Worker 5-Yr (In-Country)",
                    "Indefinite Leave to Remain (ILR)",
                ]),
                "profit_per_applicant_gbp",
            ].sum()
        ),
        "total_upfront_cash_student_to_ilr_gbp": int(
            visa.loc[
                visa["visa_product"].isin([
                    "Student Visa (1-Yr Master's)",
                    "Graduate Route Visa (2 Years)",
                    "Skilled Worker 5-Yr (In-Country)",
                    "Indefinite Leave to Remain (ILR)",
                ]),
                "total_upfront_extraction_gbp",
            ].sum()
        ),
    }
    (REPORTS_DIR / "monopoly_summary.json").write_text(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    res = run_monopoly_analyzer()
    print("[MODEL 4: UK MONOPOLY & CARTEL ANALYZER]", json.dumps(res, indent=2))
