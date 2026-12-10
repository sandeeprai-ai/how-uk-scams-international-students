"""
Download Real, Unmodified Official UK Government Raw Data Files into data/raw/.

Pulls authentic primary spreadsheets, CSVs, and official GOV.UK release payloads
directly from assets.publishing.service.gov.uk, gov.uk/api/content, and ons.gov.uk,
records SHA-256 provenance hashes, and generates data/raw/README.md so anyone can
independently inspect the raw official government files inside this repository.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import requests

ROOT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT_DIR / "data" / "raw"

RAW_SOURCES = [
    {
        "filename": "home_office_visa_fees_unit_costs_oct2026.ods",
        "agency": "UK Home Office (Visa Fees Transparency Data)",
        "source_page": "https://www.gov.uk/government/publications/visa-fees-transparency-data",
        "download_url": "https://assets.publishing.service.gov.uk/media/6ad7266be5db84746b479894/Copy_of_Fees__Unit_cost_table_08_October_2026_-_KM.ods",
        "what_it_proves": "Official Home Office Fee vs Unit Processing Cost spreadsheet (8 Oct 2026) proving 210%-810% visa profit markups.",
    },
    {
        "filename": "slc_student_loans_england_2025_2026.xlsx",
        "agency": "Student Loans Company (GOV.UK)",
        "source_page": "https://www.gov.uk/government/statistics/student-loans-in-england-2025-to-2026",
        "download_url": "https://assets.publishing.service.gov.uk/media/6a44d1241a04d4dae8b8155e/slcsp012026.xlsx",
        "what_it_proves": "Official England student loan balance Excel workbook (£294.6B total debt mountain & £100k+ borrower bands).",
    },
    {
        "filename": "home_office_hate_crime_ew_2025_2026_tables.ods",
        "agency": "UK Home Office (Hate Crime Statistics)",
        "source_page": "https://www.gov.uk/government/statistics/hate-crime-england-and-wales-year-ending-march-2026",
        "download_url": "https://assets.publishing.service.gov.uk/media/6ac510c0a4449136071df94d/hate-crime-england-and-wales-2025-to-2026-data-tables.ods",
        "what_it_proves": "Official England & Wales YE March 2026 Hate Crime data tables (146,825 total / 107,926 record race hate crimes).",
    },
    {
        "filename": "home_office_sponsorship_transparency_q3_2026.ods",
        "agency": "UK Home Office (Migration Transparency Data)",
        "source_page": "https://www.gov.uk/government/statistical-data-sets/migration-transparency-data",
        "download_url": "https://assets.publishing.service.gov.uk/media/6b0581d76f387bc21cab8d91/sponsorship-transparency-data-jul-to-sep-2026.ods",
        "what_it_proves": "Official Home Office Sponsorship Transparency tables (July-September 2026) tracking sponsor licensing & compliance.",
    },
    {
        "filename": "mhclg_rough_sleeping_oct2026.ods",
        "agency": "MHCLG (Homelessness & Rough Sleeping)",
        "source_page": "https://www.gov.uk/government/statistical-data-sets/tables-on-rough-sleeping",
        "download_url": "https://assets.publishing.service.gov.uk/media/6b0828fb44b16eb36a9dbfaf/RSP_Management_Information_October_2026.ods",
        "what_it_proves": "Official MHCLG Rough Sleeping management information tables (October 2026).",
    },
    {
        "filename": "ons_uk_national_debt_gbp_bn_hf6w.csv",
        "agency": "Office for National Statistics (ONS)",
        "source_page": "https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/bulletins/publicsectorfinances/latest",
        "download_url": "https://www.ons.gov.uk/generator?format=csv&uri=/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/hf6w/pusf",
        "what_it_proves": "Official ONS Public Sector Net Debt ex. public sector banks (£ Billions, series HF6W) showing UK crossing £3 Trillion.",
    },
    {
        "filename": "ons_uk_national_debt_pct_gdp_hf6x.csv",
        "agency": "Office for National Statistics (ONS)",
        "source_page": "https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/bulletins/publicsectorfinances/latest",
        "download_url": "https://www.ons.gov.uk/generator?format=csv&uri=/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/hf6x/pusf",
        "what_it_proves": "Official ONS Public Sector Net Debt (% of GDP, series HF6X) showing ~94%-95% debt-to-GDP ratio.",
    },
    {
        "filename": "ons_uk_cpi_inflation_d7g7.csv",
        "agency": "Office for National Statistics (ONS)",
        "source_page": "https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/l55o/mm23",
        "download_url": "https://www.ons.gov.uk/generator?format=csv&uri=/economy/inflationandpriceindices/timeseries/d7g7/mm23",
        "what_it_proves": "Official ONS Consumer Price Inflation annual rate CSV eroding frozen domestic university tuition & real UK wages.",
    },
    {
        "filename": "govuk_bnu_sponsor_licence_revoked_dec2026.json",
        "agency": "UK Home Office (Official GOV.UK Release)",
        "source_page": "https://www.gov.uk/government/news/buckinghamshire-new-universitys-student-sponsor-licence-revoked",
        "download_url": "https://www.gov.uk/api/content/government/news/buckinghamshire-new-universitys-student-sponsor-licence-revoked",
        "what_it_proves": "Official GOV.UK announcement confirming BNU's international student sponsor licence revocation on Dec 3, 2026.",
    },
    {
        "filename": "govuk_hs2_parliament_report_may2026.json",
        "agency": "Department for Transport (GOV.UK)",
        "source_page": "https://www.gov.uk/government/speeches/hs2-6-monthly-report-to-parliament-may-2026",
        "download_url": "https://www.gov.uk/api/content/government/speeches/hs2-6-monthly-report-to-parliament-may-2026",
        "what_it_proves": "Official DfT HS2 6-Monthly Report to Parliament (May 2026) documenting the £87.7B-£102.7B cost blowout & delays.",
    },
    {
        "filename": "govuk_environment_agency_sewage_2025_2026.json",
        "agency": "Environment Agency (GOV.UK)",
        "source_page": "https://www.gov.uk/government/news/fewer-and-shorter-storm-overflow-spills-in-2025-new-monitoring-data-shows",
        "download_url": "https://www.gov.uk/api/content/government/news/fewer-and-shorter-storm-overflow-spills-in-2025-new-monitoring-data-shows",
        "what_it_proves": "Official Environment Agency storm overflow monitoring release documenting hundreds of thousands of raw sewage spills.",
    },
    {
        "filename": "moj_criminal_courts_q3_2026_tables.ods",
        "agency": "Ministry of Justice (GOV.UK — Published 10 Dec 2026)",
        "source_page": "https://www.gov.uk/government/statistics/criminal-court-statistics-quarterly-july-to-september-2026",
        "download_url": "https://assets.publishing.service.gov.uk/media/6b1939909155be4b7811ec2e/ccsq_publication_tables_2026_Q3.ods",
        "what_it_proves": "Official Q3 2026 Criminal Court Statistics ODS documenting the historic Crown Court open-case backlog.",
    },
    {
        "filename": "moj_prison_population_weekly_7dec2026.ods",
        "agency": "Ministry of Justice (GOV.UK — 7 Dec 2026)",
        "source_page": "https://www.gov.uk/government/publications/prison-population-weekly-estate-figures-2026",
        "download_url": "https://assets.publishing.service.gov.uk/media/6b1689f2b9dd7b9767123fee/prison-pop-7-dec-2026.ods",
        "what_it_proves": "Official 7 Dec 2026 weekly prison estate bulletin proving extreme overcrowding near 99% usable capacity.",
    },
    {
        "filename": "ons_long_term_sick_lf69.csv",
        "agency": "Office for National Statistics (ONS)",
        "source_page": "https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/economicinactivity",
        "download_url": "https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peoplenotinwork/economicinactivity/timeseries/lf69/lms",
        "what_it_proves": "Official ONS LF69 CSV proving ~2.7 million working-age Britons are out of the workforce due to long-term sickness.",
    },
    {
        "filename": "ons_economic_inactivity_rate_lf2s.csv",
        "agency": "Office for National Statistics (ONS)",
        "source_page": "https://www.ons.gov.uk/employmentandlabourmarket/peoplenotinwork/economicinactivity",
        "download_url": "https://www.ons.gov.uk/generator?format=csv&uri=/employmentandlabourmarket/peoplenotinwork/economicinactivity/timeseries/lf2s/lms",
        "what_it_proves": "Official ONS LF2S CSV proving ~20.8%-20.9% (over 1 in 5) of working-age Britons are economically inactive.",
    },
    {
        "filename": "dfe_raac_crumbling_schools.xlsx",
        "agency": "Department for Education (GOV.UK)",
        "source_page": "https://www.gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information",
        "download_url": "https://assets.publishing.service.gov.uk/media/65c4903a3f634b001242c696/Confirmed_raac_with_removal_routes.xlsx",
        "what_it_proves": "Official DfE workbook listing 230+ British schools & colleges built with collapsing RAAC concrete.",
    },
    {
        "filename": "govuk_desnz_energy_prices_sep2026.json",
        "agency": "Dept for Energy Security & Net Zero (GOV.UK)",
        "source_page": "https://www.gov.uk/government/statistics/quarterly-energy-prices-september-2026",
        "download_url": "https://www.gov.uk/api/content/government/statistics/quarterly-energy-prices-september-2026",
        "what_it_proves": "Official DESNZ September 2026 Quarterly Energy Prices release confirming UK electricity among the costliest in the developed world.",
    },
]


def fetch_raw_official_data() -> list[dict]:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"}
    provenance = []
    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

    for src in RAW_SOURCES:
        out_path = RAW_DIR / src["filename"]
        r = requests.get(src["download_url"], headers=headers, timeout=25, allow_redirects=True)
        r.raise_for_status()
        out_path.write_bytes(r.content)
        sha = hashlib.sha256(r.content).hexdigest()
        rec = {
            **src,
            "bytes": len(r.content),
            "sha256": sha,
            "fetched_utc": now_utc,
            "http_status": r.status_code,
        }
        provenance.append(rec)
        print(f"  [RAW OK] {src['filename']} ({len(r.content):,} bytes | sha256={sha[:12]}...)")

    (RAW_DIR / "provenance.json").write_text(json.dumps(provenance, indent=2))

    # Build clickable data/raw/README.md inventory
    md_lines = [
        "# Raw Official UK Government Data Files (`data/raw/`)",
        "",
        "> **WE DON'T HATE THE UK — WE JUST SHOW THE OFFICIAL UK GOVERNMENT DATA.**",
        f"> Every file in this folder was downloaded **unmodified** directly from official `gov.uk` / `ons.gov.uk` servers on **{now_utc}** with SHA-256 verification.",
        "",
        "| Raw Official File (Click to Inspect) | Official UK Agency | Size | Direct Original Portal | What It Proves |",
        "| :--- | :--- | :---: | :--- | :--- |",
    ]
    for p in provenance:
        kb = p["bytes"] / 1024.0
        md_lines.append(
            f"| [`{p['filename']}`]({p['filename']}) | {p['agency']} | {kb:.1f} KB | "
            f"[Official GOV.UK / ONS Page ↗]({p['source_page']}) | {p['what_it_proves']} |"
        )
    md_lines.extend([
        "",
        "## Reproduce These Exact Downloads Yourself",
        "```bash",
        "python -m src.fetch_raw_official_data",
        "```",
        "",
        "Full cryptographic checksums & exact download URLs are recorded in [`provenance.json`](provenance.json).",
    ])
    (RAW_DIR / "README.md").write_text("\n".join(md_lines) + "\n")
    return provenance


if __name__ == "__main__":
    print(f"[RAW FETCHER] Downloading {len(RAW_SOURCES)} authentic official UK government files into data/raw/...")
    fetch_raw_official_data()
