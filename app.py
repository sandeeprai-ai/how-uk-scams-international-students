"""
Interactive Dark-Mode Streamlit Forensic Terminal (Numbers Don't Lie Edition).

Run with:
    streamlit run app.py
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src.models.student_roi_engine import simulate_student_journey

ROOT_DIR = Path(__file__).resolve().parent
DATA_DIR = ROOT_DIR / "data" / "processed"
REPORTS_DIR = ROOT_DIR / "reports"

st.set_page_config(
    page_title="How the UK Scams International Students | Numbers Don't Lie Forensic Terminal",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Pitch-Black & Blood-Red Forensic CSS + 1-Second Animated Color-Changing Truth Banner + Live Pulsing Emojis
st.markdown(
    """
    <style>
    @keyframes colorCycleEverySec {
        0%   { color: #FF1E38; border-color: #FF1E38; }
        16%  { color: #FF5722; border-color: #FF5722; }
        33%  { color: #FFB020; border-color: #FFB020; }
        50%  { color: #38BDF8; border-color: #38BDF8; }
        66%  { color: #FF006E; border-color: #FF006E; }
        83%  { color: #F4F6FA; border-color: #F4F6FA; }
        100% { color: #FF1E38; border-color: #FF1E38; }
    }
    @keyframes pulsePop {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.18); opacity: 0.72; }
    }
    .pulse-emoji { display: inline-block; animation: pulsePop 1.2s infinite ease-in-out; }
    .stApp { background-color: #07080B; color: #F4F6FA; }
    section[data-testid="stSidebar"] { background-color: #0B0D13; border-right: 1px solid #2A1219; }
    .truth-banner {
        background: linear-gradient(90deg, #19040A 0%, #0D1117 50%, #19040A 100%);
        border: 2px solid #FF1E38;
        border-radius: 10px;
        padding: 14px 20px;
        text-align: center;
        margin-bottom: 14px;
        animation: colorCycleEverySec 6s infinite;
    }
    .truth-title {
        font-size: 1.32rem;
        font-weight: 900;
        letter-spacing: 0.05em;
        animation: colorCycleEverySec 6s infinite;
        margin: 0 0 4px 0;
    }
    .truth-sub { color: #C5CCD8; font-size: 0.86rem; margin: 0; }
    .hero-banner {
        background: linear-gradient(135deg, #1E050B 0%, #0D0F16 65%, #240710 100%);
        border: 1px solid #FF1E38;
        border-left: 6px solid #FF1E38;
        border-radius: 10px;
        padding: 18px 24px;
        margin-bottom: 16px;
    }
    .hero-title { color: #FF1E38; font-size: 1.55rem; font-weight: 800; line-height: 1.22; margin: 0 0 8px 0; }
    .hero-sub { color: #C5CCD8; font-size: 0.94rem; margin: 0; }
    .verdict-stamp { background: #2A050D; border: 2px solid #FF1E38; color: #FF1E38; font-size: 1.3rem; font-weight: 900; text-align: center; padding: 12px; border-radius: 8px; margin: 10px 0 14px 0; }
    .horror-card { background: #0E1117; border-left: 4px solid #FF1E38; border-radius: 6px; padding: 12px 16px; margin-bottom: 10px; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_all_data() -> dict:
    return {
        "unis": pd.read_csv(REPORTS_DIR / "university_death_watch.csv"),
        "shap": pd.read_csv(REPORTS_DIR / "shap_feature_importance.csv"),
        "ins_metrics": json.loads((REPORTS_DIR / "insolvency_model_metrics.json").read_text()),
        "mc": pd.read_csv(REPORTS_DIR / "monte_carlo_sector_losses.csv"),
        "escape": pd.read_csv(REPORTS_DIR / "escape_arbitrage_5yr.csv"),
        "visa": pd.read_csv(DATA_DIR / "uk_visa_monopoly_markups.csv"),
        "mono": pd.read_csv(REPORTS_DIR / "monopoly_clusters.csv"),
        "councils": pd.read_csv(DATA_DIR / "uk_bankrupt_councils.csv"),
        "cities": pd.read_csv(DATA_DIR / "uk_city_student_squeeze.csv"),
        "hate": pd.read_csv(DATA_DIR / "uk_hate_crime_breakdown.csv"),
        "horrors": pd.read_csv(DATA_DIR / "uk_hidden_horrors.csv"),
        "macro": pd.read_csv(DATA_DIR / "uk_macro_doom_timeseries.csv"),
        "forecast": pd.read_csv(REPORTS_DIR / "doom_loop_forecast_2030.csv"),
        "bleed": json.loads((REPORTS_DIR / "live_bleed_rates.json").read_text()),
        "victims": pd.read_csv(REPORTS_DIR / "country_victim_drain.csv"),
        "sewage": pd.read_csv(DATA_DIR / "uk_sewage_and_water_shame.csv"),
        "hs2": pd.read_csv(DATA_DIR / "uk_hs2_global_humiliation.csv"),
        "poverty": pd.read_csv(DATA_DIR / "uk_poverty_exodus_highstreet.csv"),
        "lies": pd.read_csv(DATA_DIR / "uk_agent_lie_detector.csv"),
        "geo": pd.read_csv(DATA_DIR / "uk_misery_map_geo.csv"),
        "ci": pd.read_csv(REPORTS_DIR / "uk_collapse_composite_index.csv"),
        "sources": pd.read_csv(DATA_DIR / "uk_official_sources_catalog.csv"),
        "justice": pd.read_csv(DATA_DIR / "uk_justice_courts_prisons.csv"),
        "v3_collapse": pd.read_csv(DATA_DIR / "uk_tax_energy_sick_ae_raac.csv"),
        "dark_tactics": pd.read_csv(DATA_DIR / "uk_dark_tactics_funnel.csv"),
    }


def _dark_layout(fig: go.Figure, height: int = 440) -> go.Figure:
    fig.update_layout(
        template="plotly_dark", paper_bgcolor="#0E1117", plot_bgcolor="#0E1117",
        height=height, font=dict(color="#F4F6FA"), margin=dict(l=20, r=20, t=46, b=30),
    )
    return fig


def main() -> None:
    d = load_all_data()

    st.markdown(
        """
        <div class="truth-banner">
            <div class="truth-title"><span class="pulse-emoji">🚨</span> WE DON'T HATE THE UK — WE JUST SHOW THE OFFICIAL UK GOVERNMENT DATA. <span class="pulse-emoji">🚨</span></div>
            <div class="truth-sub"><strong>NUMBERS DON'T LIE</strong> • 17 unmodified raw UK government files in <code>data/raw/</code> • 30 live-verified HTTP-200 official portals (ONS, Home Office, MoJ, OBR, OfS, NAO, NHS, DESNZ, DfE, DWP).</div>
        </div>
        <div class="hero-banner">
            <div class="hero-title">HOW THE UK SCAMS &amp; EXPLOITS INTERNATIONAL STUDENTS (NUMBERS DON'T LIE)</div>
            <div class="hero-sub">Daylight Robbery in Fees &amp; 810% Visa Markups, The £50k Debt Trap, 83,055 Court Backlog, 97.8% Full Prisons, 4x US Electricity, 2.74M Sick, 234+ RAAC Schools, £102.7B HS2, 369k Sewage Spills &amp; Record Racism</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.sidebar:
        st.markdown("### 🚨 LIVE BLEED RATES")
        st.metric("UK National Debt (Oct 2026)", "£3.06 Trillion", f"+£{d['bleed']['national_debt_gbp_per_sec']:,.0f} / sec (95.8% GDP)", delta_color="inverse")
        st.metric("Unpaid Student Debt", "£294.6 Billion", f"+£{d['bleed']['student_debt_gbp_per_sec']:,.0f} / sec", delta_color="inverse")
        st.metric("Crown Court Backlog (Dec 2026)", "83,055 Cases", "+116.5% vs 2019 (MoJ)", delta_color="inverse")
        st.metric("Adult Male Prisons (7 Dec)", "97.8% Full", "Only 1,909 cells left", delta_color="inverse")
        st.metric("Race Hate Crimes", "107,926 / yr", f"1 every {d['bleed']['minutes_between_race_hate_crimes']} mins (+9%)", delta_color="inverse")
        st.divider()
        st.markdown("### 👤 Author")
        st.caption("**Sandeep Rai** (`@sandeeprai-ai`)")

    tabs = st.tabs([
        "💀 Death Watch",
        "💸 Multi-Currency Calc",
        "⚡ Courts, Power & Dark Tactics",
        "🌍 Country Victims",
        "🕸️ Visas & Monopolies",
        "💩 Sewage, HS2 & Poverty",
        "🔥 Racism & Councils",
        "🎭 Lie Detector",
        "🗺️ Misery Map & Index",
        "📉 2030 & 10 Horrors",
        "📂 17 Raw Files & 30 Links",
    ])

    with tabs[0]:
        crash_pct = st.slider("Simulate International Visa Crash / Licence Revocation (%)", 10, 85, 25, 5)
        unis = d["unis"].copy()
        unis["simulated_loss_gbp_m"] = (unis["intl_fee_income_gbp_m"] * crash_pct / 100.0).round(2)
        c1, c2 = st.columns([1.45, 1.0])
        with c1:
            st.plotly_chart(_dark_layout(px.bar(
                unis.head(20).iloc[::-1], x="collapse_risk_score", y="short_name", orientation="h",
                color="collapse_risk_score", color_continuous_scale=["#FFB020", "#FF5722", "#FF1E38"],
                title=f"Top 20 UK Unis Closest to Collapse (Loss = £{unis['simulated_loss_gbp_m'].sum():,.0f}M/yr)",
            ), 540), use_container_width=True)
        with c2:
            st.plotly_chart(_dark_layout(px.bar(
                d["shap"].iloc[::-1], x="importance_share_pct", y="plain_label", orientation="h",
                color_discrete_sequence=["#FF1E38"], title="TreeSHAP: What Actually Kills UK Unis (%)",
            ), 540), use_container_width=True)
        st.dataframe(unis, use_container_width=True, hide_index=True)

    with tabs[1]:
        c_in, c_out = st.columns([1.0, 1.35])
        with c_in:
            curr_map = {"GBP (£)": ("£", 1.0, ""), "INR (₹ Lakhs)": ("₹", 109.0, "Lakhs"), "NGN (₦ Millions)": ("₦", 2050.0, "M"), "PKR (Crore)": ("PKR ", 358.0, "Cr"), "BDT (Lakhs)": ("BDT ", 154.0, "Lakhs"), "CNY (¥)": ("¥", 9.25, "")}
            curr_choice = st.selectbox("Home Currency", list(curr_map.keys()), index=1)
            city_choice = st.selectbox("UK University City", d["cities"]["city"].tolist(), index=0)
            city_row = d["cities"][d["cities"]["city"] == city_choice].iloc[0]
            tuition = st.slider("1-Yr International Tuition (£)", 15000, 38000, 19500, 500)
            loan_apr = st.slider("Home Loan APR (%)", 6.0, 20.0, 12.0, 0.5)
            odds = st.slider("Sponsored Visa Job Odds (%)", 5, 30, 12, 1)
            sim = simulate_student_journey(float(tuition), float(city_row["monthly_student_rent_gbp"]), float(city_row["monthly_living_ex_rent_gbp"]), loan_apr / 100.0, odds / 100.0, 0.10, n_runs=2500)
        with c_out:
            sym, fx, unit = curr_map[curr_choice]
            abs_loss = abs(sim["median_3yr_net_gbp"])
            if unit == "Lakhs":
                loc_str = f"{sym}{abs_loss * fx / 1e5:.1f} Lakhs LOST"
            elif unit == "Cr":
                loc_str = f"{sym}{abs_loss * fx / 1e7:.2f} Crore LOST"
            elif unit == "M":
                loc_str = f"{sym}{abs_loss * fx / 1e6:.1f} Million LOST"
            else:
                loc_str = f"{sym}{abs_loss * fx:,.0f} LOST"
            st.markdown(f'<div class="verdict-stamp">AI VERDICT: {sim["verdict"]} ({loc_str})</div>', unsafe_allow_html=True)
            m1, m2, m3 = st.columns(3)
            m1.metric("Median 3-Yr Net Loss", f"-£{abs_loss:,.0f}", loc_str, delta_color="inverse")
            m2.metric("Upfront Rent Cash Trap", f"£{int(city_row['upfront_cash_rent_trap_gbp']):,}", f"{int(city_row['upfront_months_demanded'])}m cash", delta_color="inverse")
            m3.metric("Forced Exit (No Visa)", f"{sim['prob_forced_exit_no_visa_pct']}%", "140:1 job wall", delta_color="inverse")
        st.plotly_chart(_dark_layout(px.bar(
            d["escape"].sort_values("net_5yr_gain_or_loss_gbp"), x="net_5yr_gain_or_loss_gbp", y="path_name",
            orientation="h", color="category",
            color_discrete_map={"UK Degree Disaster": "#9E0B1C", "UK Degree Trap": "#FF1E38", "Escape Route": "#38BDF8", "Passive Index Benchmark": "#00D4FF"},
            title="5-Year Wealth on £50,000: UK Degree Trap vs. Literally Buying S&P 500",
        ), 410), use_container_width=True)

    with tabs[2]:
        c1, c2 = st.columns(2)
        with c1:
            jc = d["justice"]
            fj = go.Figure()
            fj.add_trace(go.Bar(x=jc["period"], y=jc["crown_court_open_cases"] / 1000.0, name="Open Cases (k)", marker_color="#FF1E38"))
            fj.add_trace(go.Scatter(x=jc["period"], y=jc["crown_court_open_trials"] / 1000.0, name="Open Trials (70,006)", line=dict(color="#F4F6FA", width=3)))
            fj.update_layout(title="Crown Court Backlog Exploded +116.5% (83,055 — 10 Dec 2026 MoJ)")
            st.plotly_chart(_dark_layout(fj, 420), use_container_width=True)
        with c2:
            pwr = pd.DataFrame({
                "Country": ["USA", "China", "Spain", "France", "IEA Median", "Germany", "UNITED KINGDOM"],
                "Price (p/kWh)": [6.5, 7.4, 10.5, 11.2, 12.1, 15.0, 25.8],
            })
            st.plotly_chart(_dark_layout(px.bar(
                pwr, x="Price (p/kWh)", y="Country", orientation="h",
                color="Country", color_discrete_map={"UNITED KINGDOM": "#FF1E38"},
                title="World's Costliest Industrial Electricity (4.0x USA — DESNZ/IEA)",
            ), 420), use_container_width=True)
        st.markdown("### 🕸️ 5-Stage Dark-Tactics Extraction Pipeline Used on Foreign Students")
        for _, t in d["dark_tactics"].iterrows():
            st.markdown(
                f'<div class="horror-card"><b style="color:#FF1E38;">STAGE {int(t["stage"])}: {t["tactic_name"]}</b> '
                f'<span style="color:#FFB020;">[{t["extraction_metric"]}]</span><br>{t["how_the_trap_works"]} '
                f'<br><a href="{t["official_url"]}" target="_blank" style="color:#38BDF8;">Verify Official Source ↗</a></div>',
                unsafe_allow_html=True,
            )
        st.markdown("### 🚨 8 Verified Systemic Collapse Metrics (OBR, MoJ, ONS, DESNZ, NHS A&E, DfE)")
        st.dataframe(
            d["v3_collapse"],
            use_container_width=True,
            hide_index=True,
            column_config={"official_url": st.column_config.LinkColumn("Official Website Link")},
        )

    with tabs[3]:
        st.plotly_chart(_dark_layout(px.bar(
            d["victims"].sort_values("cum_5yr_gbp_bn_drained"), x="cum_5yr_gbp_bn_drained", y="country",
            orientation="h", color="cum_5yr_gbp_bn_drained", color_continuous_scale=["#FFB020", "#FF5722", "#FF1E38"],
            hover_data=["local_loss_label", "fx_5yr_crash_pct", "plain_english_pain"],
            title="5-Year Capital Drained From Top 7 Source Nations (£55.74B Total)",
        ), 420), use_container_width=True)
        st.dataframe(d["victims"], use_container_width=True, hide_index=True)

    with tabs[4]:
        c1, c2 = st.columns(2)
        with c1:
            vdf = d["visa"].sort_values("markup_pct")
            fv = go.Figure()
            fv.add_trace(go.Bar(y=vdf["visa_product"], x=vdf["uk_fee_gbp"], name="UK Fee (£)", orientation="h", marker_color="#FF1E38"))
            fv.add_trace(go.Bar(y=vdf["visa_product"], x=vdf["unit_processing_cost_gbp"], name="Real Cost (£)", orientation="h", marker_color="#8B949E"))
            fv.update_layout(barmode="group", title="Home Office Visa Fee vs Real Processing Cost (Oct 2026 ODS)")
            st.plotly_chart(_dark_layout(fv, 430), use_container_width=True)
        with c2:
            st.plotly_chart(_dark_layout(px.bar(
                d["mono"].sort_values("exploitation_index"), x="exploitation_index", y="monopoly_name",
                orientation="h", color="cartel_cluster", color_discrete_sequence=["#FF1E38", "#FF5722", "#FFB020"],
                title="8 UK Monopolies & Cartels Ranked by AI Exploitation Index",
            ), 430), use_container_width=True)

    with tabs[5]:
        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(_dark_layout(px.bar(
                d["sewage"].sort_values("annual_sewage_spills"), x="annual_sewage_spills", y="company",
                orientation="h", color_discrete_sequence=["#FF1E38"], title="Annual Raw Sewage Spills (Total 369,000)",
            ), 420), use_container_width=True)
        with c2:
            st.plotly_chart(_dark_layout(px.bar(
                d["hs2"].sort_values("cost_per_mile_gbp_m"), x="cost_per_mile_gbp_m", y="project",
                orientation="h", color="country", color_discrete_map={"United Kingdom": "#FF1E38"},
                title="£102.7B HS2 Cost Per Mile (£M) vs. Global Peer Lines",
            ), 420), use_container_width=True)
        st.dataframe(d["poverty"], use_container_width=True, hide_index=True)

    with tabs[6]:
        c1, c2 = st.columns(2)
        with c1:
            fh = go.Figure()
            fh.add_trace(go.Scatter(x=d["macro"]["year"], y=d["macro"]["total_hate_crimes_k"], name="Total Hate (k)", line=dict(color="#FFB020", width=3)))
            fh.add_trace(go.Scatter(x=d["macro"]["year"], y=d["macro"]["race_hate_crimes_k"], name="Race Hate — Record 107.9k", fill="tozeroy", line=dict(color="#FF1E38", width=3.5)))
            fh.update_layout(title="Home Office Police-Recorded Hate Crimes (2016–2026)")
            st.plotly_chart(_dark_layout(fh, 420), use_container_width=True)
        with c2:
            st.plotly_chart(_dark_layout(px.bar(
                d["councils"].sort_values("total_debt_gbp_m"), x="total_debt_gbp_m", y="council",
                orientation="h", color_discrete_sequence=["#FF1E38"], title="Bankrupt UK Councils Debt (£M)",
            ), 420), use_container_width=True)

    with tabs[7]:
        chosen = st.selectbox("Pick a UK Brochure / Agent Lie to Debunk:", d["lies"]["brochure_lie"].tolist())
        row = d["lies"][d["lies"]["brochure_lie"] == chosen].iloc[0]
        st.markdown(f'<div class="verdict-stamp">🚨 DEBUNKED: {row["debunked_stamp"]}</div>', unsafe_allow_html=True)
        st.error(f"**Official Receipt:** {row['official_receipt']}  \n**Source:** {row['source']}")
        st.dataframe(d["lies"], use_container_width=True, hide_index=True)

    with tabs[8]:
        c1, c2 = st.columns(2)
        with c1:
            st.plotly_chart(_dark_layout(px.scatter_geo(
                d["geo"], lat="lat", lon="lon", size="upfront_rent_gbp", color="misery_score",
                hover_name="city", hover_data=["council_crisis", "uni_crisis"],
                color_continuous_scale=["#FFB020", "#FF5722", "#FF1E38"], scope="europe",
                title="Interactive UK Misery Map (16 Cities)",
            ).update_geos(center=dict(lat=54.0, lon=-2.2), projection_scale=6.0, bgcolor="#0E1117", landcolor="#161B26"), 460), use_container_width=True)
        with c2:
            st.plotly_chart(_dark_layout(px.line(
                d["ci"], x="year", y="uk_collapse_score_0_100", markers=True,
                color_discrete_sequence=["#FF1E38"], title="Master AI UK Collapse Index (0-100 | 96.4% PCA Variance)",
            ), 460), use_container_width=True)

    with tabs[9]:
        st.dataframe(d["mc"], use_container_width=True, hide_index=True)
        for _, r in d["horrors"].iterrows():
            st.markdown(f'<div class="horror-card"><b style="color:#FF1E38;">#{int(r["rank"])} {r["trap_name"]}</b> <span style="color:#FFB020;">[{r["shock_metric"]}]</span><br>{r["plain_english_truth"]}</div>', unsafe_allow_html=True)

    with tabs[10]:
        st.subheader("Verify Every Single Claim — 17 Unmodified Raw Official Files + 30 Verified HTTP-200 Links")
        raw_prov = pd.DataFrame(json.loads((ROOT_DIR / "data" / "raw" / "provenance.json").read_text()))
        st.markdown("#### 17 Unmodified Raw Official UK Government Files (`data/raw/`)")
        st.dataframe(
            raw_prov[["filename", "agency", "bytes", "source_page", "what_it_proves"]],
            use_container_width=True,
            hide_index=True,
            column_config={"source_page": st.column_config.LinkColumn("Original GOV.UK / ONS Page")},
        )
        sel_raw = st.selectbox("Download Any Raw Unmodified Government File", raw_prov["filename"].tolist())
        raw_bytes = (ROOT_DIR / "data" / "raw" / sel_raw).read_bytes()
        st.download_button(f"⬇️ Download Raw Official File: {sel_raw}", raw_bytes, file_name=sel_raw)
        st.markdown("#### All 30 Live-Tested Official Portals")
        st.dataframe(
            d["sources"],
            use_container_width=True,
            hide_index=True,
            column_config={"official_url": st.column_config.LinkColumn("Official Website Link")},
        )
        sel_csv = st.selectbox("Inspect & Download Any Processed Dataset Directly", sorted(p.name for p in DATA_DIR.glob("*.csv")))
        raw_df = pd.read_csv(DATA_DIR / sel_csv)
        st.download_button(f"⬇️ Download {sel_csv}", raw_df.to_csv(index=False).encode("utf-8"), file_name=sel_csv, mime="text/csv")
        st.dataframe(raw_df, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()
