"""
Build zero-backend data bundle (docs/data.json and docs/data.js) for the
standalone GitHub Pages interactive forensic dashboard (docs/index.html).
"""

from __future__ import annotations

import json
from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data" / "processed"
REPORTS_DIR = ROOT_DIR / "reports"
DOCS_DIR = ROOT_DIR / "docs"


def build_web_bundle() -> tuple[Path, Path]:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)

    bundle = {
        "meta": {
            "title": "How the UK Scams & Exploits International Students: Daylight Robbery in Fees & 810% Visa Markups, The £50k Debt Trap, Fake Job Promises, Rigged Monopolies & How a Broke UK Is Collapsing",
            "truth_banner": "WE DON'T HATE THE UK — WE JUST SHOW THE OFFICIAL UK GOVERNMENT DATA.",
            "repo": "how-uk-scams-international-students",
            "author": "Sandeep Rai (@sandeeprai-ai)",
            "updated": "December 2026",
        },
        "universities": pd.read_csv(REPORTS_DIR / "university_death_watch.csv").to_dict(orient="records"),
        "shap_importance": pd.read_csv(REPORTS_DIR / "shap_feature_importance.csv").to_dict(orient="records"),
        "insolvency_metrics": json.loads((REPORTS_DIR / "insolvency_model_metrics.json").read_text()),
        "monte_carlo": json.loads((REPORTS_DIR / "monte_carlo_distributions.json").read_text()),
        "student_archetypes": pd.read_csv(REPORTS_DIR / "student_robbery_archetypes.csv").to_dict(orient="records"),
        "escape_arbitrage": pd.read_csv(REPORTS_DIR / "escape_arbitrage_5yr.csv").to_dict(orient="records"),
        "student_ml_metrics": json.loads((REPORTS_DIR / "student_roi_model_metrics.json").read_text()),
        "visa_markups": pd.read_csv(DATA_DIR / "uk_visa_monopoly_markups.csv").to_dict(orient="records"),
        "monopolies": pd.read_csv(REPORTS_DIR / "monopoly_clusters.csv").to_dict(orient="records"),
        "monopoly_summary": json.loads((REPORTS_DIR / "monopoly_summary.json").read_text()),
        "councils": pd.read_csv(DATA_DIR / "uk_bankrupt_councils.csv").to_dict(orient="records"),
        "cities": pd.read_csv(DATA_DIR / "uk_city_student_squeeze.csv").to_dict(orient="records"),
        "hate_crimes": pd.read_csv(DATA_DIR / "uk_hate_crime_breakdown.csv").to_dict(orient="records"),
        "hidden_horrors": pd.read_csv(DATA_DIR / "uk_hidden_horrors.csv").to_dict(orient="records"),
        "macro_timeseries": pd.read_csv(DATA_DIR / "uk_macro_doom_timeseries.csv").to_dict(orient="records"),
        "forecast_2030": pd.read_csv(REPORTS_DIR / "doom_loop_forecast_2030.csv").to_dict(orient="records"),
        "live_bleed_rates": json.loads((REPORTS_DIR / "live_bleed_rates.json").read_text()),
        "marketing_bs": pd.read_csv(REPORTS_DIR / "marketing_bs_audit.csv").to_dict(orient="records"),
        "marketing_bs_summary": json.loads((REPORTS_DIR / "marketing_bs_summary.json").read_text()),
        # V2 Nuclear Additions
        "country_victims": pd.read_csv(REPORTS_DIR / "country_victim_drain.csv").to_dict(orient="records"),
        "brain_drain_summary": json.loads((REPORTS_DIR / "brain_drain_loss_summary.json").read_text()),
        "sewage_water": pd.read_csv(DATA_DIR / "uk_sewage_and_water_shame.csv").to_dict(orient="records"),
        "hs2_global": pd.read_csv(DATA_DIR / "uk_hs2_global_humiliation.csv").to_dict(orient="records"),
        "poverty_exodus": pd.read_csv(DATA_DIR / "uk_poverty_exodus_highstreet.csv").to_dict(orient="records"),
        "lie_detector": pd.read_csv(DATA_DIR / "uk_agent_lie_detector.csv").to_dict(orient="records"),
        "misery_map": pd.read_csv(DATA_DIR / "uk_misery_map_geo.csv").to_dict(orient="records"),
        "collapse_index": pd.read_csv(REPORTS_DIR / "uk_collapse_composite_index.csv").to_dict(orient="records"),
        "collapse_index_summary": json.loads((REPORTS_DIR / "collapse_index_summary.json").read_text()),
        "official_sources": pd.read_csv(DATA_DIR / "uk_official_sources_catalog.csv").to_dict(orient="records"),
        "raw_provenance": json.loads((ROOT_DIR / "data" / "raw" / "provenance.json").read_text()),
        "justice_courts_prisons": pd.read_csv(DATA_DIR / "uk_justice_courts_prisons.csv").to_dict(orient="records"),
        "tax_energy_sick_ae_raac": pd.read_csv(DATA_DIR / "uk_tax_energy_sick_ae_raac.csv").to_dict(orient="records"),
        "dark_tactics": pd.read_csv(DATA_DIR / "uk_dark_tactics_funnel.csv").to_dict(orient="records"),
    }

    json_path = DOCS_DIR / "data.json"
    js_path = DOCS_DIR / "data.js"
    serialized = json.dumps(bundle, indent=2)
    json_path.write_text(serialized)
    js_path.write_text(f"window.UK_AUTOPSY_DATA = {serialized};\n")
    return json_path, js_path


if __name__ == "__main__":
    j_path, js_path = build_web_bundle()
    print(f"[WEB BUNDLE] Wrote {j_path.name} ({j_path.stat().st_size:,} B) and {js_path.name}")
