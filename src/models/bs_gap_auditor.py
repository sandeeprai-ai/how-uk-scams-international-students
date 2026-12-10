"""
Model 6: University Marketing Lie vs. Reality ("BS Gap") Auditor.

Exposes the massive gap between shiny UK university marketing claims
("92% in work or further study!") and real Skilled Worker visa sponsorship rates,
secret agent commission spend per international pound, and Home Office 85%
completion-rate compliance failure risk (BNU-style licence revocation danger).
"""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
DEATH_WATCH_PATH = ROOT_DIR / "reports" / "university_death_watch.csv"
REPORTS_DIR = ROOT_DIR / "reports"


def run_bs_gap_auditor() -> dict:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DEATH_WATCH_PATH)

    df["agent_kickback_pct_of_intl_fee"] = (
        df["agent_commission_spend_gbp_m"] / df["intl_fee_income_gbp_m"] * 100.0
    ).round(1)

    # Composite Marketing BS Score (0-100):
    # 50% brochure-vs-sponsored-job gap + 25% secret agent bounty ratio + 25% completion failure penalty
    gap_norm = np.clip((df["marketing_bs_gap_pct"] - 55.0) / 30.0, 0, 1)
    agent_norm = np.clip((df["agent_kickback_pct_of_intl_fee"] - 8.0) / 16.0, 0, 1)
    comp_fail = np.clip((88.0 - df["intl_completion_rate_pct"]) / 15.0, 0, 1)

    df["marketing_bs_index"] = np.clip(
        (0.50 * gap_norm + 0.25 * agent_norm + 0.25 * comp_fail) * 100.0, 28.0, 99.0
    ).round(1)

    df["bnu_revocation_danger_flag"] = np.where(
        df["intl_completion_rate_pct"] <= 73.5,
        "REVOKED (BELOW 85% CLIFF)",
        np.where(
            df["intl_completion_rate_pct"] < 80.0,
            "EXTREME DANGER (<80% COMPLETION)",
            np.where(
                df["intl_completion_rate_pct"] < 85.0,
                "BREACHING 85% HOME OFFICE CLIFF",
                "SQUEEZED / ON WATCH",
            ),
        ),
    )

    audit = df[
        [
            "university", "short_name", "city", "tier",
            "advertised_grad_outcome_pct", "estimated_skilled_visa_rate_pct",
            "marketing_bs_gap_pct", "agent_commission_spend_gbp_m",
            "agent_kickback_pct_of_intl_fee", "intl_completion_rate_pct",
            "bnu_revocation_danger_flag", "marketing_bs_index",
            "collapse_risk_score", "regulatory_status",
        ]
    ].sort_values("marketing_bs_index", ascending=False).reset_index(drop=True)
    audit["bs_rank"] = np.arange(1, len(audit) + 1)

    audit.to_csv(REPORTS_DIR / "marketing_bs_audit.csv", index=False)

    summary = {
        "avg_advertised_outcome_pct": round(float(audit["advertised_grad_outcome_pct"].mean()), 1),
        "avg_real_skilled_visa_rate_pct": round(float(audit["estimated_skilled_visa_rate_pct"].mean()), 1),
        "avg_marketing_lie_gap_pct": round(float(audit["marketing_bs_gap_pct"].mean()), 1),
        "unis_below_85pct_completion_cliff": int((audit["intl_completion_rate_pct"] < 85.0).sum()),
        "unis_extreme_danger_below_80pct": int((audit["intl_completion_rate_pct"] < 80.0).sum()),
        "worst_5_bs_offenders": audit[
            ["bs_rank", "short_name", "marketing_bs_gap_pct", "agent_commission_spend_gbp_m", "marketing_bs_index"]
        ].head(5).to_dict(orient="records"),
    }
    (REPORTS_DIR / "marketing_bs_summary.json").write_text(json.dumps(summary, indent=2))
    return summary


if __name__ == "__main__":
    res = run_bs_gap_auditor()
    print("[MODEL 6: MARKETING BS GAP AUDITOR]", json.dumps(res, indent=2))
