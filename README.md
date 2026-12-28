# Bank Fraud Pattern Analysis

[![License MIT](https://img.shields.io/badge/License-MIT-217346)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.14-3776AB) ![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1) ![Excel](https://img.shields.io/badge/Excel-Power_Query-217346) ![Power BI](https://img.shields.io/badge/Power_BI-DAX-F2C811) [![Portfolio checks](https://github.com/Blackpanther63/bank-fraud-pattern-analysis/actions/workflows/check.yml/badge.svg)](https://github.com/Blackpanther63/bank-fraud-pattern-analysis/actions/workflows/check.yml)

India’s reported cases fell **57.36%** amid a reporting change, mostly in digital payments. In a separate European card test, the most precise alert rule missed **189 of 211 frauds**.

## Dashboard
**Power BI dashboards and analysis** · [India](#fraud-in-india) · [State recovery](#state-and-recovery-view) · [Alert rules](#alert-rules) · [Excel](#excel) · [Power Query and DAX](#power-query-and-dax) · [SQL](#sql-example) · [Python](#python) · [All 35 previews](docs/GALLERY.md)

[Power BI project](powerbi/Fraud.pbip) · [Dashboard walkthrough](docs/PHASE8_POWERBI.md) · [Excel workbook](excel/Fraud_Management.xlsx) · [Executive summary](docs/phase9/Executive_summary.pdf)

### Fraud in India
[![Power BI Fraud in India page showing 10,114 reports, ₹48,021 crore involved and a three-year RBI trend](images/dashboard-india.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/dashboard-india.png)<br>
*Fraud in India — Reported cases fell 57.36% in FY 2025–26 while the amount involved rose 46.39%.*

### State and Recovery View
[![Power BI state and territory rankings with Maharashtra first by amount involved and a combined recovery rate of 6.07%](images/dashboard-state-recovery.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/dashboard-state-recovery.png)<br>
*State and Recovery View — Closing half the gap to West Bengal’s rate would imply ₹1,707.23 crore in additional gross recovery before costs.*

### Alert Rules
[![Power BI comparison of seven rules on 211 European fraud labels, showing detections, false alerts, misses, precision and recall](images/dashboard-alert-rules.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/dashboard-alert-rules.png)<br>
*Alert Rules — S5 had the highest precision at 1.92%, while S4 had the highest recall at 32.70%.*

## Excel
[![Excel KPI Summary comparing three RBI reporting years and the state recovery scenario at 50% gap closure](images/excel-workbook.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/excel-workbook.png)<br>
*KPI Summary — The mean amount per reported case rose from ₹138.28 lakh to ₹474.80 lakh in FY 2025–26.* [See all 10 sheets and Power Query](docs/GALLERY.md#excel)

[![Excel PivotTable with fraud categories, amounts for three reporting years and a fiscal year slicer](images/gallery/excel-type-pivot.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-type-pivot.png)<br>
*Type Pivot — The year slicer filters reported amounts by fraud category.*

## Problem
India and Europe answer different questions using separate datasets.

**India** — Which categories and states warrant investigation? RBI reports national trends. Lok Sabha Q2460 reports separate category and state aggregates. These cannot rank individual cases or identify the category mix within a state.

**Europe** — How many fraud labels can simple rules catch, and how many alerts would a team have to review? The test uses a later period of European card transactions from September 2013.

## Key findings
### India · FY 2025–26
1. **Reported cases fell from 23,722 to 10,114.** Card/Internet/Digital Payments accounted for 13,039 of the 13,608 decline. Excluding that category, reports fell about 5.5% (10,390 to 9,821). Payment reporting rules changed in July 2024. These figures cannot establish a fall in fraud incidence. [RBI breakdown](docs/phase5/rbi_mix.csv) · [Reporting rules](docs/CLEANING_LOG.md)
2. **The amount involved rose 46.39% to ₹48,021 crore.** The RBI included 314 earlier cases classified afresh worth ₹30,199 crore. Removing them leaves ₹17,822 crore. A like-for-like comparison requires the same adjustment for FY 2024–25. [Annual totals](docs/phase5/rbi_trend.csv) · [RBI note](docs/phase5/README.md)
3. **Others recovered 0.28%** of ₹6,136.98 crore. This warrants investigation. The [category table](docs/phase5/types.csv) gives no reason for the low rate.
4. **Maharashtra accounted for 50.5%** of the [state and union territory total](docs/phase5/states.csv) and recovered 3.28%. Its large share makes it important for the combined rate. Differences in case mix and timing remain unknown.
5. **Advances accounted for 84.33% of the recovery gap**, largely reflecting its 85.03% share of the amount involved. Its 6.84% recovery rate exceeded the weighted category rate of 6.07%. The large gap alone does not indicate underperformance. [Category figures](docs/phase5/types.csv)
6. **Hypothetical additional gross recovery ranged from ₹853.61 to ₹3,414.45 crore before costs.** West Bengal had the highest recovery rate (13.20%) among the five largest states by amount involved. Closing 25% to 100% of the gap between the combined rate and that benchmark gives this range. The 50% case is **₹1,707.23 crore**. Feasibility is unknown. [Peer selection](docs/phase6/peers.csv) · [Scenarios](docs/phase6/scenarios.csv)

### Europe · Later test period
**S5 caught 22 of 211 frauds and missed 189.** It flagged amounts up to 1 in the first six hours of each elapsed 24-hour block. Its 1.92% precision was about 12.7 times the 0.1507% base rate among 140,021 transactions. Recall was 10.43%. S5 raised 1,146 alerts, including 1,124 false alerts, or about **52 alerts per fraud caught**. S5 is exploratory and unsuitable for automation on this evidence. [Rule results](docs/phase5/rules.csv) · [Test design](docs/phase5/README.md)

[![Eleven matching KPI values from Python, SQL, Excel and Power BI](images/gallery/audit.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/audit.png)<br>
**Consistency check** — [11 matching metrics](docs/phase9/comparison.csv) show agreement across Python, SQLite, saved Excel cells and a [Power BI export](powerbi/exports/default.tsv). Agreement cannot establish that the conclusions are correct.

## Recommendations
| Owner | What to check | Evidence |
|---|---|---|
| Reporting team | Reconcile the digital reporting change and identify reclassifications in both RBI years before interpreting trends. | Digital payments explain 13,039 fewer reports. Earlier cases account for ₹30,199 crore. |
| Recovery team | Check the definition and timing of Others. Separately compare Maharashtra with peers on similar recovery periods and portfolios. | Others recovered 0.28% and Maharashtra 3.28%. Advances exceeded the category average. |
| Fraud operations team | Test S5 on fresh local data with a daily review limit before considering automation. | S5 required about 52 alerts per hit and missed 189 frauds. |

## Features
- Compare reported cases, total amount and mean case size across three Indian reporting years.
- Drill through from a reporting year to [state and recovery details](docs/PHASE8_POWERBI.md).
- Inspect why the type and state totals differ by ₹36.84 crore in FY 2025–26.
- Model [additional gross recovery](docs/phase6/README.md) at 25%, 50% or 100% of the gap to a peer rate.
- Compare [five alert rules and two exploratory variants](docs/phase5/README.md) by precision, recall and daily workload.
- Check [how the Maharashtra role filters state data](docs/PHASE8_POWERBI.md) while national figures stay independent.

## Tech stack
| Technology | Purpose |
|---|---|
| Python, pandas, NumPy, Jupyter | Clean the sources, score rules and estimate recovery scenarios |
| pdfplumber, Beautiful Soup | Extract tables from parliamentary PDFs and RBI HTML |
| MySQL 8 | Model two fact tables and answer [12 business questions](sql/03_business.sql) |
| SQLite | Independently recalculate dashboard metrics |
| Excel, Power Query | Check imports, build PivotTables and test recovery assumptions |
| Power BI Desktop, DAX | Build three report pages with 28 measures and test a state role |

### Power Query and DAX
[![Power Query steps for selecting fields and calculating elapsed hours from the card data](images/gallery/power-query.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/power-query.png)<br>
*Power Query converts elapsed seconds to hours for the rule tests.*

[![Power BI recovery rate, scenario and additional recovery measures with the default DAX result](images/gallery/dax.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/dax.png)<br>
*DAX calculates weighted recovery and the hypothetical additional recovery.* [View the data model](docs/GALLERY.md#fiscal-relationships)

## Data flow
```mermaid
flowchart LR
  A[Sources] --> B[Cleaning]
  B --> C[CSVs]
  C --> D[MySQL]
  C --> E[Analysis]
  E --> F[Excel]
  E --> G[Power BI]
  C --> F
  C --> G
  C --> H[KPI check]
  E --> H
  F --> H
  G --> H
```

MySQL is a separate analysis path. Power BI uses embedded summaries by default. The full check uses cleaned transactions.

## SQL example
[Query 3](sql/03_business.sql#L14-L18) calculates the percentage recovered for each fraud type and reporting year.

```sql
SELECT report_fy,member_name,recovered_cr,involved_cr,
 ROUND(100*recovered_cr/NULLIF(involved_cr,0),2) AS recovery_pct
FROM v_india WHERE series='india_types'
ORDER BY report_fy DESC,involved_cr DESC;
```

[![MySQL Workbench showing Query 3, ten FY 2025–26 results and the execution log confirming 30 rows returned](images/mysql-workbench-query-03.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/mysql-workbench-query-03.png)<br>
*MySQL Workbench returned 30 rows. The first 10 show FY 2025–26, including 6.84% recovery for Advances and 0.28% for Others.* [All 12 queries and results](docs/GALLERY.md#sql)

## Python
[![Executed Python notebook showing seven alert rules and the effect of excluding repeat transactions](images/gallery/notebook-05.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/notebook-05.png)<br>
*The later test includes 211 fraud labels. Excluding repeated rows leaves 201.* [All three notebook previews](docs/GALLERY.md#python)

## Setup
The demo was tested on Python 3.13 and 3.14. Clone with Git or extract the ZIP and run the Python commands from the repository root. After download, no network, package installation or Office sign-in is required.

```sh
git clone https://github.com/Blackpanther63/bank-fraud-pattern-analysis.git
cd bank-fraud-pattern-analysis
python docs/phase9/check.py
python -m unittest discover -s tests -v
```

The check reads saved results. Refresh and export again to include desktop changes.

### Explore the dashboards
- **Power BI Desktop** — Open `powerbi/Fraud.pbip` with both sibling folders present. Select **Home → Refresh**. Leave `ProjectRoot` empty for the embedded summaries. Try drilling through a fiscal year and changing the recovery scenario. [Refresh and export guide](docs/PHASE8_POWERBI.md)
- **Excel Desktop** — Open [Fraud_Management.xlsx](excel/Fraud_Management.xlsx). Try the year slicers and change Impact Calculator C9. Restore 50% before saving. [Workbook guide](docs/PHASE7_EXCEL.md)

### Rebuild from source data
Use a separate working copy. This refreshes cleaned CSVs and analysis summaries. The saved Excel and DAX snapshots remain fixed for comparison.

1. Create `data/raw/`. Use the [source log](docs/SOURCE_LOG.md) to obtain `AU2460_EN.pdf`, `AU2432_dgiqQb.pdf`, `RBI-1466.html` and `CreditCardFraudDetection.arff`. Keep original files local.
2. Use a Python 3.14 environment with the pinned [requirements](requirements.txt). Run the commands below with assertions enabled.

```sh
python -m pip install -r requirements.txt
python -X utf8 rebuild.py
```

[rebuild.py](rebuild.py) runs notebooks 03, 05 and 06, recounts the later alerts and runs `python docs/phase9/check.py --full`. This mode recalculates the seven rule results from **284,807** cleaned transactions. The reference data contains 140,021 later transactions and 211 fraud labels.

See [optional tools](docs/REBUILD.md) for local Power BI, MySQL and PDF instructions.

## Folder structure
| Folder | Contents |
|---|---|
| `data/` | Local originals and eight cleaned CSVs, excluded from Git |
| `notebooks/` | Cleaning, trend analysis, alert tests and scenarios |
| `sql/` | Loader generator, schema, business queries and dashboard SQL |
| `excel/` | Management workbook and reusable Power Query scripts |
| `powerbi/` | Editable report, semantic model and KPI audit |
| `docs/` | Source log, results, methodology and executive summary |
| `images/` | Full-size report pages, query results and notebook outputs |

## Challenges
- **Time rules expired.** Two rules covered only the first six elapsed hours, so they could never fire in the later test. The analysis retains their zero counts and evaluates recurring windows separately. [See all results](docs/phase5/README.md).
- **Annual totals disagreed.** The analysis separates type and state figures, records the gaps and preserves missing values. [Cleaning log](docs/CLEANING_LOG.md)
- **Repeated transactions lacked IDs.** The analysis flags 1,081 exact repeats across 31 fields. Excluding repeats reduced later fraud labels from 211 to 201.

## Limitations
- RBI counts reports by fiscal year. Its annual tables cover amounts of ₹1 lakh or more. The reporting year can differ from the incident year.
- Q2460 type totals exceed state totals by ₹36.84 crore in FY 2025–26. Keep their denominators separate. The recovery gap is the amount involved less reported recoveries. It can change over time and is not a realized loss.
- European elapsed seconds do not identify local clock time. Rules overlap, so adding their alert counts would double-count some transactions. This sample cannot establish performance in India.

## Future improvements
- Validate scenarios against actual collection costs and timing.
- Test frozen rules on fresh local data under a daily review limit. The European sample covers September 2013 and cannot establish performance in India.
- Check the FY 2024–25 RBI report for cases classified afresh.
- Compare the rules with a simple logistic regression baseline.
- Add a review cost per alert to the workload analysis.

## Author
**Amar Das**
[LinkedIn](https://www.linkedin.com/in/amar-das-29a81726b/) · [Email](mailto:amardas95081@gmail.com) · [GitHub](https://github.com/Blackpanther63)

[Ask a project question](https://github.com/Blackpanther63/bank-fraud-pattern-analysis/issues)

**Decisions I made**

- I chose bank fraud, the business questions, real public data and the combination of Python, SQL, Excel and Power BI.
- I kept India and Europe separate, kept type and state totals separate and preserved missing values.
- I flagged the 1,081 repeated transactions without deleting them and tested alert rules on a later period.
- I limited the recovery comparison to the five largest states by amount involved.

**AI assistance** — AI helped with code, documentation and checking the calculations.

## License
The original project code and accompanying documentation are available under the [MIT License](LICENSE).

Third-party datasets and source reports remain subject to their own terms. The downloaded OpenML metadata did not establish redistribution rights. See the [source log](docs/SOURCE_LOG.md).
