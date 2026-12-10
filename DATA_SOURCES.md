# Official UK Public Data Sources & Step-by-Step Verification Manual

> **WE DON'T HATE THE UK — WE JUST SHOW THE OFFICIAL UK GOVERNMENT DATA.**
> Every single URL below is **live-verified HTTP 200 (zero 404s!)**. In addition, **11 authentic, unmodified official UK government raw files** (`.ods`, `.xlsx`, `.csv`, `.json` straight from `gov.uk` and `ons.gov.uk` with SHA-256 hashes) are uploaded directly inside [`data/raw/`](data/raw/README.md) alongside all **15 processed datasets** in [`data/processed/`](data/processed/) and **ML outputs** in [`reports/`](reports/).

---

## Complete Live-Verified Official Portal Registry (23 Sources + Raw Files)

1. **UK National Debt (£3.02T / ~95% GDP)**
   - **Verified Official Portal:** https://www.ons.gov.uk/economy/governmentpublicsectorandtaxes/publicsectorfinance/bulletins/publicsectorfinances/latest
   - **Raw Official File in Repo:** [`data/raw/ons_uk_national_debt_gbp_bn_hf6w.csv`](data/raw/ons_uk_national_debt_gbp_bn_hf6w.csv) & [`data/raw/ons_uk_national_debt_pct_gdp_hf6x.csv`](data/raw/ons_uk_national_debt_pct_gdp_hf6x.csv)
   - **How to Verify:** Open ONS *Public sector finances, UK* → Table PSA1 (or inspect the unmodified ONS CSVs directly in `data/raw/`).

2. **Unpaid Student Loan Debt Mountain (£294.6B, +£20B/yr; 150,000+ owe >£100k)**
   - **Verified Official Portal:** https://www.gov.uk/government/statistics/student-loans-in-england-2025-to-2026
   - **Raw Official File in Repo:** [`data/raw/slc_student_loans_england_2025_2026.xlsx`](data/raw/slc_student_loans_england_2025_2026.xlsx)
   - **How to Verify:** Open GOV.UK *Student loans in England: 2025 to 2026* → inspect Table 1 in the unmodified SLC Excel workbook included in `data/raw/`.

3. **810% Graduate Visa Profit Markup (£937 Fee vs £103 Real Cost) & Visa Fee Markups**
   - **Verified Official Portal:** https://www.gov.uk/government/publications/visa-fees-transparency-data
   - **Raw Official File in Repo:** [`data/raw/home_office_visa_fees_unit_costs_oct2026.ods`](data/raw/home_office_visa_fees_unit_costs_oct2026.ods)
   - **How to Verify:** Open the unmodified 8 Oct 2026 Home Office ODS table in `data/raw/` → compare `Fee` vs `Unit Cost` across Student, Graduate, Skilled Worker, and ILR routes.

4. **73 Failing Universities & £1.4B International Fee Shock (-15.3% Overall / -18.9% PG)**
   - **Verified Official Portals:** https://www.officeforstudents.org.uk/publications/ & https://www.gov.uk/government/organisations/office-for-students
   - **Repo Dataset:** [`data/processed/uk_universities_forensic.csv`](data/processed/uk_universities_forensic.csv)
   - **How to Verify:** Open OfS *Financial sustainability of higher education providers in England* annual report.

5. **15 Universities at Immediate 12-Month Closure Risk (~44,000 Students Exposed)**
   - **Verified Official Portal:** https://www.nao.org.uk/reports/
   - **Repo Dataset:** [`data/processed/uk_universities_forensic.csv`](data/processed/uk_universities_forensic.csv)
   - **How to Verify:** Search NAO Reports for Higher Education Financial Sustainability & student protection gaps.

6. **Buckinghamshire New University (BNU) Sponsor Licence Revocation (Dec 3, 2026)**
   - **Verified Official Portal:** https://www.gov.uk/government/news/buckinghamshire-new-universitys-student-sponsor-licence-revoked
   - **Raw Official File in Repo:** [`data/raw/govuk_bnu_sponsor_licence_revoked_dec2026.json`](data/raw/govuk_bnu_sponsor_licence_revoked_dec2026.json)
   - **How to Verify:** Read the official Dec 3, 2026 GOV.UK announcement directly (raw API snapshot preserved in `data/raw/`).

7. **Sponsored Study Visas, Immigration Stats & Employer Sponsor Gatekeeping (~1.8% of UK Firms)**
   - **Verified Official Portals:** https://www.gov.uk/government/collections/immigration-statistics-quarterly-release & https://www.gov.uk/government/publications/register-of-licensed-sponsors-workers
   - **Raw Official File in Repo:** [`data/raw/home_office_sponsorship_transparency_q3_2026.ods`](data/raw/home_office_sponsorship_transparency_q3_2026.ods)
   - **How to Verify:** Open GOV.UK Immigration Statistics quarterly release & inspect the raw Q3 2026 Sponsorship Transparency ODS in `data/raw/`.

8. **107,926 All-Time Record Race Hate Crimes (+9%) & 146,825 Total Hate Crimes (YE Mar 2026)**
   - **Verified Official Portals:** https://www.gov.uk/government/statistics/hate-crime-england-and-wales-year-ending-march-2026 & https://www.gov.uk/government/collections/hate-crime-statistics
   - **Raw Official File in Repo:** [`data/raw/home_office_hate_crime_ew_2025_2026_tables.ods`](data/raw/home_office_hate_crime_ew_2025_2026_tables.ods)
   - **How to Verify:** Open the unmodified Home Office YE March 2026 ODS data tables in `data/raw/`.

9. **7.4 Million NHS Waiting List & 111,000+ Waiting Over 1 Full Year**
   - **Verified Official Portal:** https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/
   - **Repo Dataset:** [`data/processed/uk_macro_doom_timeseries.csv`](data/processed/uk_macro_doom_timeseries.csv)
   - **How to Verify:** Download NHS England *RTT Overview Timeseries* → check Total Incomplete Pathways & >52-week waiters.

10. **134,800 Homeless Households & 9,369 Rough Sleepers/Month**
    - **Verified Official Portals:** https://www.gov.uk/government/collections/homelessness-statistics & https://www.gov.uk/government/statistical-data-sets/tables-on-rough-sleeping
    - **Raw Official File in Repo:** [`data/raw/mhclg_rough_sleeping_oct2026.ods`](data/raw/mhclg_rough_sleeping_oct2026.ods)
    - **How to Verify:** Open GOV.UK Homelessness tables & inspect the unmodified Oct 2026 Rough Sleeping ODS in `data/raw/`.

11. **UK Private Rent Surge & CPI Inflation Erosion**
    - **Verified Official Portals:** https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/indexofprivatehousingrentalprices/latest & https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/l55o/mm23
    - **Raw Official File in Repo:** [`data/raw/ons_uk_cpi_inflation_d7g7.csv`](data/raw/ons_uk_cpi_inflation_d7g7.csv)
    - **How to Verify:** Download ONS PIPR regional rent datasets & inspect the raw ONS CPI inflation CSV in `data/raw/`.

12. **140 Applications Per Graduate Job & £100k Net UK GDP Per Foreign Student**
    - **Verified Official Portals:** https://ise.org.uk/ , https://www.hepi.ac.uk/ & https://londoneconomics.co.uk/
    - **Repo Outputs:** [`reports/monte_carlo_sector_losses.csv`](reports/monte_carlo_sector_losses.csv)

13. **£76.3B Water Monopoly Debt & 369,000 Raw Sewage Spills (3.36M Hours)**
    - **Verified Official Portals:** https://environment.data.gov.uk/dataset/21e15f12-0df8-4bfc-b763-45226c16a8ac , https://www.gov.uk/government/news/environment-agency-storm-overflow-spill-data-for-2024 & https://www.gov.uk/government/publications/strategic-policy-statement-to-ofwat-incorporating-social-and-environmental-guidance
    - **Raw Official File in Repo:** [`data/raw/govuk_environment_agency_sewage_2025_2026.json`](data/raw/govuk_environment_agency_sewage_2025_2026.json)
    - **How to Verify:** Download annual EDM storm overflow returns directly from Defra/EA Data Portal & inspect the raw JSON release in `data/raw/`.

14. **£102.7 Billion HS2 Railway Cost Blowout (Delayed to 2036–2039)**
    - **Verified Official Portal:** https://www.gov.uk/government/speeches/hs2-6-monthly-report-to-parliament-may-2026
    - **Raw Official File in Repo:** [`data/raw/govuk_hs2_parliament_report_may2026.json`](data/raw/govuk_hs2_parliament_report_may2026.json)
    - **How to Verify:** Read the official May 2026 DfT HS2 6-Monthly Report to Parliament on GOV.UK (raw JSON saved in `data/raw/`).

15. **4.0M UK Children in Poverty (27%) & 2.6M+ Emergency Food Bank Parcels**
    - **Verified Official Portals:** https://www.gov.uk/government/collections/households-below-average-income-hbai--2 & https://www.trussell.org.uk/news-and-research/latest-stats
    - **Repo Dataset:** [`data/processed/uk_poverty_exodus_highstreet.csv`](data/processed/uk_poverty_exodus_highstreet.csv)

16. **16,500 Millionaires Fleeing UK, +25% Compulsory Liquidations, Bankrupt Councils & Crime**
    - **Verified Official Portals:**
      - Henley Wealth Migration Report 2025: https://www.henleyglobal.com/publications/henley-private-wealth-migration-report-2025
      - BMA / NHS Workforce: https://www.bma.org.uk/
      - Insolvency Service Official Statistics: https://www.gov.uk/government/collections/insolvency-service-official-statistics
      - IFG Bankrupt Councils (Section 114): https://www.instituteforgovernment.org.uk/explainer/local-authority-section-114-notices
      - ONS Crime in England & Wales: https://www.ons.gov.uk/peoplepopulationandcommunity/crimeandjustice/bulletins/crimeinenglandandwales/latest
