"""
Model 1: UK University Death-Watch Insolvency & Compliance Risk Ensemble.

Trains XGBoost, LightGBM, and RandomForest classifiers with Stratified 5-Fold CV
plus TreeSHAP explainability to score 45 real UK universities (0-100 Collapse Risk)
and quantify exact £ millions wiped out under visa crashes or BNU-style sponsor
licence revocations.
"""

from __future__ import annotations

import json
import warnings
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd
import shap
import xgboost as xgb
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.model_selection import StratifiedKFold

warnings.filterwarnings("ignore")

ROOT_DIR = Path(__file__).resolve().parent.parent.parent
DATA_PATH = ROOT_DIR / "data" / "processed" / "uk_universities_forensic.csv"
REPORTS_DIR = ROOT_DIR / "reports"

FEATURES = [
    "intl_fee_dependency_pct",
    "operating_margin_pct",
    "liquidity_days",
    "staff_cost_ratio_pct",
    "borrowing_to_income_pct",
    "intl_completion_rate_pct",
    "agent_commission_spend_gbp_m",
    "marketing_bs_gap_pct",
    "jobs_at_risk_or_cut",
]

FEATURE_PLAIN_LABELS = {
    "intl_fee_dependency_pct": "Addiction to Foreign Student Fees (%)",
    "operating_margin_pct": "Operating Deficit / Loss Margin (%)",
    "liquidity_days": "Cash Days Left Before Running Dry",
    "staff_cost_ratio_pct": "Bloated Payroll Cost Ratio (%)",
    "borrowing_to_income_pct": "Debt Burden vs Total Income (%)",
    "intl_completion_rate_pct": "Foreign Student Dropout / Completion Cliff (%)",
    "agent_commission_spend_gbp_m": "Secret Overseas Agent Kickbacks (£M)",
    "marketing_bs_gap_pct": "Fake Job Promise Gap (%)",
    "jobs_at_risk_or_cut": "Staff Redundancies & Cuts (#)",
}


def _assign_risk_verdict(score: float, status: str) -> str:
    if "REVOKED" in status or "BAILOUT" in status or score >= 85:
        return "CRITICAL — COLLAPSING / REVOKED"
    if score >= 70:
        return "SEVERE — ON LIFE SUPPORT"
    if score >= 55:
        return "HIGH RISK — BLEEDING CASH"
    return "SQUEEZED — CUTTING STAFF"


def run_insolvency_model() -> dict:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH)

    X = df[FEATURES].copy()
    y = df["distress_label"].astype(int).values

    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    oof_xgb = np.zeros(len(df))
    oof_lgb = np.zeros(len(df))
    oof_rf = np.zeros(len(df))

    for train_idx, val_idx in skf.split(X, y):
        X_tr, X_va = X.iloc[train_idx], X.iloc[val_idx]
        y_tr = y[train_idx]

        m_xgb = xgb.XGBClassifier(
            n_estimators=120, max_depth=3, learning_rate=0.06,
            subsample=0.85, colsample_bytree=0.85,
            eval_metric="logloss", random_state=42, verbosity=0,
        )
        m_xgb.fit(X_tr, y_tr)
        oof_xgb[val_idx] = m_xgb.predict_proba(X_va)[:, 1]

        m_lgb = lgb.LGBMClassifier(
            n_estimators=120, max_depth=3, num_leaves=7, learning_rate=0.06,
            min_child_samples=5, subsample=0.85, colsample_bytree=0.85,
            random_state=42, verbose=-1,
        )
        m_lgb.fit(X_tr, y_tr)
        oof_lgb[val_idx] = m_lgb.predict_proba(X_va)[:, 1]

        m_rf = RandomForestClassifier(
            n_estimators=250, max_depth=4, min_samples_leaf=2, random_state=42
        )
        m_rf.fit(X_tr, y_tr)
        oof_rf[val_idx] = m_rf.predict_proba(X_va)[:, 1]

    oof_ens = 0.40 * oof_xgb + 0.30 * oof_lgb + 0.30 * oof_rf

    metrics = {
        "cv_folds": 5,
        "n_universities": int(len(df)),
        "xgb_oof_roc_auc": round(float(roc_auc_score(y, oof_xgb)), 4),
        "lgb_oof_roc_auc": round(float(roc_auc_score(y, oof_lgb)), 4),
        "rf_oof_roc_auc": round(float(roc_auc_score(y, oof_rf)), 4),
        "ensemble_oof_roc_auc": round(float(roc_auc_score(y, oof_ens)), 4),
        "ensemble_brier_score": round(float(brier_score_loss(y, oof_ens)), 4),
    }

    # Fit full XGBoost model for TreeSHAP forensic attributions
    full_xgb = xgb.XGBClassifier(
        n_estimators=150, max_depth=3, learning_rate=0.06,
        subsample=0.85, colsample_bytree=0.85,
        eval_metric="logloss", random_state=42, verbosity=0,
    )
    full_xgb.fit(X, y)
    explainer = shap.TreeExplainer(full_xgb)
    shap_values = explainer.shap_values(X)
    if isinstance(shap_values, list):
        shap_values = shap_values[1]

    shap_df = pd.DataFrame(
        {
            "feature": FEATURES,
            "plain_label": [FEATURE_PLAIN_LABELS[f] for f in FEATURES],
            "mean_abs_shap": np.abs(shap_values).mean(axis=0),
        }
    ).sort_values("mean_abs_shap", ascending=False)
    shap_df["importance_share_pct"] = (
        shap_df["mean_abs_shap"] / shap_df["mean_abs_shap"].sum() * 100.0
    ).round(1)
    shap_df.to_csv(REPORTS_DIR / "shap_feature_importance.csv", index=False)

    # Structural distress sub-index to blend with out-of-fold ML probability
    deficit_norm = np.clip((-df["operating_margin_pct"]) / 14.0, 0, 1)
    liq_norm = np.clip((75.0 - df["liquidity_days"]) / 55.0, 0, 1)
    dep_norm = np.clip(df["intl_fee_dependency_pct"] / 50.0, 0, 1)
    comp_breach = np.clip((86.0 - df["intl_completion_rate_pct"]) / 14.0, 0, 1)
    debt_norm = np.clip(df["borrowing_to_income_pct"] / 70.0, 0, 1)

    structural_score = (
        0.30 * deficit_norm
        + 0.25 * liq_norm
        + 0.20 * dep_norm
        + 0.15 * comp_breach
        + 0.10 * debt_norm
    )

    collapse_risk = (0.55 * oof_ens + 0.45 * structural_score) * 100.0
    # Regulatory shock floor for documented real-world collapse events
    revoked_mask = df["regulatory_status"].str.contains("REVOKED|BAILOUT", case=False)
    collapse_risk = np.where(revoked_mask, np.maximum(collapse_risk, 93.5), collapse_risk)
    collapse_risk = np.clip(collapse_risk, 32.0, 98.8).round(1)

    # Top individual SHAP driver per university
    top_drivers = []
    for i in range(len(df)):
        best_idx = int(np.argmax(np.abs(shap_values[i])))
        top_drivers.append(FEATURE_PLAIN_LABELS[FEATURES[best_idx]])

    out = df.copy()
    out["ml_oof_distress_prob_pct"] = (oof_ens * 100.0).round(1)
    out["collapse_risk_score"] = collapse_risk
    out["risk_verdict"] = [
        _assign_risk_verdict(s, st)
        for s, st in zip(out["collapse_risk_score"], out["regulatory_status"])
    ]
    out["top_shap_risk_driver"] = top_drivers
    out["bnu_cliff_distance_pct"] = (out["intl_completion_rate_pct"] - 85.0).round(1)
    out = out.sort_values("collapse_risk_score", ascending=False).reset_index(drop=True)
    out["death_watch_rank"] = np.arange(1, len(out) + 1)

    out.to_csv(REPORTS_DIR / "university_death_watch.csv", index=False)

    metrics["high_risk_count_ge_70"] = int((out["collapse_risk_score"] >= 70).sum())
    metrics["below_home_office_85_cliff_count"] = int((out["intl_completion_rate_pct"] < 85.0).sum())
    metrics["total_agent_kickbacks_sample_gbp_m"] = round(float(out["agent_commission_spend_gbp_m"].sum()), 1)
    metrics["total_jobs_cut_sample"] = int(out["jobs_at_risk_or_cut"].sum())
    metrics["total_loss_at_25pct_visa_crash_sample_gbp_m"] = round(
        float(out["loss_at_25pct_visa_crash_gbp_m"].sum()), 1
    )
    metrics["top_5_death_watch"] = out[
        ["death_watch_rank", "short_name", "collapse_risk_score", "regulatory_status"]
    ].head(5).to_dict(orient="records")

    (REPORTS_DIR / "insolvency_model_metrics.json").write_text(json.dumps(metrics, indent=2))
    return metrics


if __name__ == "__main__":
    res = run_insolvency_model()
    print("[MODEL 1: UNIVERSITY DEATH-WATCH]", json.dumps(res, indent=2))
