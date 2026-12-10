"""
Automated V2 Verification & Editorial Guardrail Test Suite (15 Tests).

Validates:
  - Data integrity across all 15 forensic CSV datasets (zero NaNs)
  - All 8 ML, SHAP, PCA/K-Means, IsolationForest, Monte Carlo & Forecasting engines
  - All 16 dark-mode PNG charts + animated color-changing truth banner + circular avatars
  - Official source URL catalog (22 verified HTTPS portals + valid repo dataset links)
  - Zero-backend GitHub Pages bundle (docs/data.json + docs/data.js + docs/index.html)
  - Hard editorial rule: ZERO pro-UK PR fluff anywhere
"""

from __future__ import annotations

import json
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "processed"
REPORTS_DIR = ROOT / "reports"
ASSETS_DIR = ROOT / "assets"
DOCS_DIR = ROOT / "docs"


def test_all_fifteen_processed_datasets_exist_and_clean():
    expected = [
        "uk_universities_forensic.csv",
        "uk_macro_doom_timeseries.csv",
        "uk_visa_monopoly_markups.csv",
        "uk_monopolies_cartels.csv",
        "uk_bankrupt_councils.csv",
        "uk_city_student_squeeze.csv",
        "uk_hate_crime_breakdown.csv",
        "uk_hidden_horrors.csv",
        "uk_country_victims.csv",
        "uk_sewage_and_water_shame.csv",
        "uk_hs2_global_humiliation.csv",
        "uk_poverty_exodus_highstreet.csv",
        "uk_agent_lie_detector.csv",
        "uk_misery_map_geo.csv",
        "uk_official_sources_catalog.csv",
    ]
    for fname in expected:
        p = DATA_DIR / fname
        assert p.exists(), f"Missing dataset: {fname}"
        df = pd.read_csv(p)
        assert len(df) >= 6, f"Dataset too small: {fname}"
        assert df.isna().sum().sum() == 0, f"NaN found in {fname}"


def test_university_death_watch_ml_quality():
    metrics = json.loads((REPORTS_DIR / "insolvency_model_metrics.json").read_text())
    assert metrics["ensemble_oof_roc_auc"] >= 0.85
    assert metrics["n_universities"] == 45

    dw = pd.read_csv(REPORTS_DIR / "university_death_watch.csv")
    top3 = set(dw.head(3)["short_name"].tolist())
    assert "BNU" in top3 and "Dundee" in top3
    assert dw["collapse_risk_score"].between(0, 100).all()

    shap_df = pd.read_csv(REPORTS_DIR / "shap_feature_importance.csv")
    assert abs(shap_df["importance_share_pct"].sum() - 100.0) <= 1.0


def test_monte_carlo_monotonic_escalation():
    mc = pd.read_csv(REPORTS_DIR / "monte_carlo_sector_losses.csv")
    assert len(mc) == 4
    uni_losses = mc["cum_4yr_uni_loss_median_gbp_bn"].tolist()
    gdp_losses = mc["cum_4yr_uk_gdp_destroyed_median_gbp_bn"].tolist()
    assert uni_losses == sorted(uni_losses)
    assert gdp_losses == sorted(gdp_losses)
    assert gdp_losses[-1] > 35.0


def test_student_robbery_all_uk_archetypes_bleed_red():
    arch = pd.read_csv(REPORTS_DIR / "student_robbery_archetypes.csv")
    assert (arch["median_3yr_net_gbp"] < -20_000).all()
    assert (arch["prob_losing_money_pct"] >= 85.0).all()

    metrics = json.loads((REPORTS_DIR / "student_roi_model_metrics.json").read_text())
    assert metrics["severe_trap_classifier_roc_auc"] >= 0.85
    assert metrics["sp500_vs_post92_london_5yr_gap_gbp"] >= 70_000


def test_home_office_810pct_visa_markup_and_monopolies():
    visa = pd.read_csv(DATA_DIR / "uk_visa_monopoly_markups.csv")
    grad = visa[visa["visa_product"].str.contains("Graduate")].iloc[0]
    ilr = visa[visa["visa_product"].str.contains("Indefinite")].iloc[0]
    assert grad["markup_pct"] >= 750.0
    assert ilr["markup_pct"] >= 940.0

    mono_sum = json.loads((REPORTS_DIR / "monopoly_summary.json").read_text())
    assert mono_sum["n_monopolies_audited"] == 8
    assert mono_sum["total_monopoly_extraction_and_debt_scale_gbp_bn"] >= 100.0
    assert mono_sum["avg_captive_lockin_score"] >= 85.0


def test_2030_doom_loop_forecaster_directions():
    bleed = json.loads((REPORTS_DIR / "live_bleed_rates.json").read_text())
    s = bleed["summary_2030"]
    assert s["national_debt_gbp_tn"]["forecast_2030"] > s["national_debt_gbp_tn"]["val_2026"]
    assert s["student_loan_debt_gbp_bn"]["forecast_2030"] > 340.0
    assert s["race_hate_crimes_k"]["forecast_2030"] > s["race_hate_crimes_k"]["val_2026"]
    assert s["intl_student_visas_k"]["forecast_2030"] < s["intl_student_visas_k"]["val_2026"]
    assert bleed["student_debt_gbp_per_sec"] > 600.0


def test_marketing_bs_auditor():
    bs = json.loads((REPORTS_DIR / "marketing_bs_summary.json").read_text())
    assert bs["avg_marketing_lie_gap_pct"] >= 70.0
    assert bs["unis_below_85pct_completion_cliff"] >= 35


def test_master_ai_collapse_composite_index():
    ci = json.loads((REPORTS_DIR / "collapse_index_summary.json").read_text())
    assert ci["pca_pc1_explained_variance_pct"] >= 90.0
    assert ci["score_2030_forecast"] > ci["score_2026"] > ci["score_2016"]
    assert ci["score_2030_forecast"] >= 95.0


def test_country_victim_drain_sewage_and_hs2_engine():
    bd = json.loads((REPORTS_DIR / "brain_drain_loss_summary.json").read_text())
    assert bd["top_7_nations_5yr_gbp_bn_drained"] >= 50.0
    assert bd["india_5yr_gbp_bn_drained"] >= 18.0
    assert bd["hs2_cost_multiple_vs_china"] >= 35.0
    assert bd["total_water_net_debt_gbp_bn"] >= 75.0
    assert bd["total_annual_raw_sewage_spills"] >= 300_000


def test_official_sources_catalog_valid_links_and_files():
    src = pd.read_csv(DATA_DIR / "uk_official_sources_catalog.csv")
    assert len(src) >= 20
    assert src["official_url"].str.startswith("https://").all()
    for rel_path in src["repo_dataset_path"]:
        assert (ROOT / rel_path).exists(), f"Broken repo dataset link in sources catalog: {rel_path}"
    raw_prov = json.loads((ROOT / "data" / "raw" / "provenance.json").read_text())
    assert len(raw_prov) >= 10
    for item in raw_prov:
        p = ROOT / "data" / "raw" / item["filename"]
        assert p.exists() and p.stat().st_size == item["bytes"], f"Missing or corrupted raw file: {item['filename']}"


def test_all_sixteen_charts_and_svg_banners_rendered():
    charts = sorted(ASSETS_DIR.glob("[0-9][0-9]_*.png"))
    assert len(charts) == 16, f"Expected 16 forensic PNG charts, got {len(charts)}"
    for c in charts:
        assert c.stat().st_size > 150_000, f"Chart {c.name} looks unexpectedly small"
    assert (ASSETS_DIR / "truth_banner.svg").exists()
    assert "<animate" in (ASSETS_DIR / "truth_banner.svg").read_text()
    assert (ASSETS_DIR / "avatars" / "sandeep.png").exists()
    assert (ASSETS_DIR / "avatars" / "name_sandeep.svg").exists()


def test_web_dashboard_bundle_complete_v2():
    assert (DOCS_DIR / "index.html").exists()
    assert (DOCS_DIR / "data.js").exists()
    bundle = json.loads((DOCS_DIR / "data.json").read_text())
    for key in [
        "universities", "shap_importance", "monte_carlo", "escape_arbitrage",
        "visa_markups", "monopolies", "councils", "cities", "hate_crimes",
        "hidden_horrors", "forecast_2030", "live_bleed_rates",
        "country_victims", "sewage_water", "hs2_global", "poverty_exodus",
        "lie_detector", "misery_map", "collapse_index", "official_sources",
    ]:
        assert key in bundle, f"Missing V2 key in docs/data.json: {key}"


def test_truth_banner_and_color_cycling_present():
    assert "WE DON'T HATE THE UK" in (ROOT / "docs" / "index.html").read_text()
    assert "setInterval(cycleBannerColor, 1000)" in (ROOT / "docs" / "index.html").read_text()
    assert "assets/truth_banner.svg" in (ROOT / "README.md").read_text()
    assert "WE DON'T HATE THE UK" in (ROOT / "app.py").read_text()


def test_hard_editorial_rule_zero_positive_spin():
    """Enforce the user's hard rule: zero positive pro-UK PR phrases anywhere."""
    banned_phrases = [
        "world-class education",
        "silver lining",
        "bright side",
        "best place to study",
        "great value for money",
        "booming uk economy",
    ]
    for path in [ROOT / "README.md", DOCS_DIR / "index.html", ROOT / "app.py"]:
        text = path.read_text().lower()
        for phrase in banned_phrases:
            assert phrase not in text, f"Banned positive PR phrase '{phrase}' found in {path.name}!"
