# Raw Official UK Government Data Files (`data/raw/`)

> **WE DON'T HATE THE UK — WE JUST SHOW THE OFFICIAL UK GOVERNMENT DATA.**
> Every file in this folder was downloaded **unmodified** directly from official `gov.uk` / `ons.gov.uk` servers on **2026-12-10 18:41:36 UTC** with SHA-256 verification.

| Raw Official File (Click to Inspect) | Official UK Agency | Size | Direct Original Portal | What It Proves |
| :--- | :--- | :---: | :--- | :--- |
| [`home_office_visa_fees_unit_costs_oct2026.ods`](home_office_visa_fees_unit_costs_oct2026.ods) | UK Home Office (Visa Fees Transparency Data) | 20.4 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/publications/visa-fees-transparency-data) | Official Home Office Fee vs Unit Processing Cost spreadsheet (8 Oct 2026) proving 210%-810% visa profit markups. |
| [`slc_student_loans_england_2025_2026.xlsx`](slc_student_loans_england_2025_2026.xlsx) | Student Loans Company (GOV.UK) | 337.4 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/statistics/student-loans-in-england-2025-to-2026) | Official England student loan balance Excel workbook (£294.6B total debt mountain & £100k+ borrower bands). |
| [`home_office_hate_crime_ew_2025_2026_tables.ods`](home_office_hate_crime_ew_2025_2026_tables.ods) | UK Home Office (Hate Crime Statistics) | 41.3 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/statistics/hate-crime-england-and-wales-year-ending-march-2026) | Official England & Wales YE March 2026 Hate Crime data tables (146,825 total / 107,926 record race hate crimes). |
| [`home_office_sponsorship_transparency_q3_2026.ods`](home_office_sponsorship_transparency_q3_2026.ods) | UK Home Office (Migration Transparency Data) | 58.3 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/statistical-data-sets/migration-transparency-data) | Official Home Office Sponsorship Transparency tables (July-September 2026) tracking sponsor licensing & compliance. |
| [`mhclg_rough_sleeping_oct2026.ods`](mhclg_rough_sleeping_oct2026.ods) | MHCLG (Homelessness & Rough Sleeping) | 55.2 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/statistical-data-sets/tables-on-rough-sleeping) | Official MHCLG Rough Sleeping management information tables (October 2026). |
| [`ons_uk_national_debt_gbp_bn_hf6w.csv`](ons_uk_national_debt_gbp_bn_hf6w.csv) | Office for National Statistics (ONS) | 15.0 KB | [Official GOV.UK / ONS Page ↗](https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/bulletins/publicsectorfinances/latest) | Official ONS Public Sector Net Debt ex. public sector banks (£ Billions, series HF6W) showing UK crossing £3 Trillion. |
| [`ons_uk_national_debt_pct_gdp_hf6x.csv`](ons_uk_national_debt_pct_gdp_hf6x.csv) | Office for National Statistics (ONS) | 11.2 KB | [Official GOV.UK / ONS Page ↗](https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/bulletins/publicsectorfinances/latest) | Official ONS Public Sector Net Debt (% of GDP, series HF6X) showing ~94%-95% debt-to-GDP ratio. |
| [`ons_uk_cpi_inflation_d7g7.csv`](ons_uk_cpi_inflation_d7g7.csv) | Office for National Statistics (ONS) | 10.6 KB | [Official GOV.UK / ONS Page ↗](https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/l55o/mm23) | Official ONS Consumer Price Inflation annual rate CSV eroding frozen domestic university tuition & real UK wages. |
| [`govuk_bnu_sponsor_licence_revoked_dec2026.json`](govuk_bnu_sponsor_licence_revoked_dec2026.json) | UK Home Office (Official GOV.UK Release) | 15.5 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/news/buckinghamshire-new-universitys-student-sponsor-licence-revoked) | Official GOV.UK announcement confirming BNU's international student sponsor licence revocation on Dec 3, 2026. |
| [`govuk_hs2_parliament_report_may2026.json`](govuk_hs2_parliament_report_may2026.json) | Department for Transport (GOV.UK) | 61.6 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/speeches/hs2-6-monthly-report-to-parliament-may-2026) | Official DfT HS2 6-Monthly Report to Parliament (May 2026) documenting the £87.7B-£102.7B cost blowout & delays. |
| [`govuk_environment_agency_sewage_2025_2026.json`](govuk_environment_agency_sewage_2025_2026.json) | Environment Agency (GOV.UK) | 19.5 KB | [Official GOV.UK / ONS Page ↗](https://www.gov.uk/government/news/fewer-and-shorter-storm-overflow-spills-in-2025-new-monitoring-data-shows) | Official Environment Agency storm overflow monitoring release documenting hundreds of thousands of raw sewage spills. |

## Reproduce These Exact Downloads Yourself
```bash
python -m src.fetch_raw_official_data
```

Full cryptographic checksums & exact download URLs are recorded in [`provenance.json`](provenance.json).
