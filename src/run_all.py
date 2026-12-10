"""
Master One-Command Pipeline Runner — Numbers Don't Lie Edition.

Executes end-to-end:
  1. 18 verified UK collapse, dark-tactics & official-source datasets
  2. All 8 ML, SHAP, PCA/K-Means, IsolationForest, Monte Carlo & 2030 Forecasting models
  3. 20 pitch-black & blood-red forensic PNG charts
  4. Zero-backend web dashboard data bundle (docs/data.json + docs/data.js)
"""

from __future__ import annotations

from src.data_pipeline import run_data_pipeline
from src.models.insolvency_model import run_insolvency_model
from src.models.loss_simulator import run_loss_simulator
from src.models.student_roi_engine import run_student_roi_engine
from src.models.monopoly_analyzer import run_monopoly_analyzer
from src.models.doom_loop_forecaster import run_doom_loop_forecaster
from src.models.bs_gap_auditor import run_bs_gap_auditor
from src.models.collapse_composite_index import run_collapse_composite_index
from src.models.brain_drain_and_victim_model import run_brain_drain_and_victim_model
from src.generate_charts import generate_all_charts
from src.build_web_bundle import build_web_bundle


def run_everything() -> None:
    print("=" * 76)
    print("NUMBERS DON'T LIE — UK INTERNATIONAL STUDENT SCAM & COLLAPSE AI PIPELINE")
    print("=" * 76)

    run_data_pipeline()
    m1 = run_insolvency_model()
    print(f"[1/8] University Death-Watch Ensemble AUC={m1['ensemble_oof_roc_auc']}")

    m2 = run_loss_simulator()
    print(f"[2/8] Monte Carlo 10,000-Run Simulator complete ({len(m2['scenarios'])} crash regimes)")

    m3 = run_student_roi_engine()
    print(f"[3/8] Student Robbery Engine R2={m3['regressor_r2']} | Trap AUC={m3['severe_trap_classifier_roc_auc']}")

    m4 = run_monopoly_analyzer()
    print(f"[4/8] Monopoly Analyzer audited {m4['n_monopolies_audited']} cartels (£{m4['total_monopoly_extraction_and_debt_scale_gbp_bn']}B)")

    m5 = run_doom_loop_forecaster()
    print(f"[5/8] 2030 Doom-Loop Forecaster complete (Student debt bleed +£{m5['student_debt_gbp_per_sec']}/sec)")

    m6 = run_bs_gap_auditor()
    print(f"[6/8] Marketing BS Auditor complete (Avg lie gap={m6['avg_marketing_lie_gap_pct']}pp)")

    m7 = run_collapse_composite_index()
    print(f"[7/8] Master AI UK Collapse Index PCA={m7['pca_pc1_explained_variance_pct']}% | 2026={m7['score_2026']} -> 2030={m7['score_2030_forecast']}")

    m8 = run_brain_drain_and_victim_model()
    print(f"[8/8] Country Victim Drain £{m8['top_7_nations_5yr_gbp_bn_drained']}B | HS2={m8['hs2_cost_multiple_vs_china']}x China | Sewage={m8['total_annual_raw_sewage_spills']:,}")

    charts = generate_all_charts()
    print(f"[CHARTS] Rendered {len(charts)} high-res forensic PNG charts into assets/")

    j_path, js_path = build_web_bundle()
    print(f"[WEB] Exported {j_path.name} + {js_path.name} for docs/index.html")
    print("=" * 76)
    print("PIPELINE COMPLETE — NUMBERS DON'T LIE — ZERO ERRORS.")


if __name__ == "__main__":
    run_everything()
