# Bank Fraud Pattern Analysis

Helps a small fraud team prioritize recovery reviews in India and assess the workload of card alerts on a separate European dataset.

[![License MIT](https://img.shields.io/badge/License-MIT-217346)](LICENSE) ![Python](https://img.shields.io/badge/Python-3.14-3776AB) ![MySQL](https://img.shields.io/badge/MySQL-8.0-4479A1) ![Excel](https://img.shields.io/badge/Excel-Power_Query-217346) ![Power BI](https://img.shields.io/badge/Power_BI-DAX-F2C811)

[Executive summary](docs/phase9/Executive_summary.pdf) · [Dashboard walkthrough](docs/PHASE8_POWERBI.md) · [11 KPI comparisons](docs/phase9/comparison.csv)

**Try it in one command** — Extract the ZIP, open a terminal in the project folder and run `python docs/phase9/check.py` with Python 3.14. The check uses the standard library and bundled summaries.

[Open the Excel workbook](excel/Fraud_Management.xlsx) · [Explore the Power BI project](powerbi/Fraud.pbip) · [Review the alert results](docs/phase5/rules.csv)

<details>
<summary>Preview the one-page management brief</summary>

![India recovery priorities and European alert results](images/09-summary.png)

</details>

## The problem

A small team has to decide which cases deserve attention and how many alerts it can review.
In FY 2025–26, advances accounted for **84.33% of the gap between amounts involved and recovered** in India's fraud-type table.
In the European test, the highest-precision variant caught **22 frauds but raised 1,124 false alerts**.
The analysis supports reviewing large lending cases first and testing alert capacity before automating decisions.

## What you can do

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

## Data flow

```mermaid
flowchart TD
  A["RBI HTML and Lok Sabha PDFs"] --> C["03_clean.ipynb"]
  B["ULB card transactions from OpenML"] --> C
  C --> I["Seven India CSVs"]
  C --> E["European card CSV"]
  I --> M["MySQL fact_india"]
  E --> N["MySQL fact_card"]
  I --> P["05_analysis.ipynb"]
  E --> P
  I --> S["06_impact.ipynb"]
  I --> X["Excel management workbook"]
  S -->|Peers| X
  P -->|Rule results| X
  P -->|Embedded summaries| D["Power BI report"]
  I -->|Optional local refresh| D
  P -->|Demo| Q["SQLite KPI audit"]
  X -->|Saved cells| V["Four-way comparison"]
  S --> V
  P --> V
  I -->|Full check| Q
  E --> Q
  D -->|DAX result TSV| V
  Q --> V
```

India and Europe are analyzed separately. The reports read file exports directly. MySQL is a separate analysis path.

## Folder structure

| Folder | Contents |
|---|---|
| `data/` | Local originals and eight cleaned CSVs, excluded from Git |
| `notebooks/` | Cleaning, trend analysis, alert tests and scenarios |
| `sql/` | Loader generator, schema, business queries and dashboard SQL |
| `excel/` | Management workbook and reusable Power Query scripts |
| `powerbi/` | Editable report, semantic model and KPI audit |
| `docs/` | Source log, results, methodology and executive summary |
| `images/` | Management brief preview |

## Setup

### Run the demo offline

Download and extract the whole project. Run these commands from the folder containing this README with Python 3.14. No package installation, database server or Office sign-in is needed.

```sh
python docs/phase9/check.py
python -m unittest discover -s tests -v
```

Expect **11 matching metrics** in [comparison.csv](docs/phase9/comparison.csv). Python reads published summaries, SQLite recalculates metrics from aggregate counts, and the check compares both with saved Excel cells and a [Power BI query result](powerbi/exports/default.tsv). It also checks the peer rate against SQL. The offline check cannot see unsaved desktop changes.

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

### Optional tools

- Run `python powerbi/build.py LocalReview --local` after the rebuild to generate a separate Power BI project linked to local files. Use a new name each time. Keep these copies private because they contain the local folder path.
- Run `python sql/build_load.py` after the rebuild for the [MySQL 8 workflow](docs/PHASE4_SQL.md). Load only into a fresh instance.
- To render the existing brief on Windows with Segoe UI, run `python -m pip install -r requirements-reports.txt` and `python docs/phase9/brief.py`. This recreates the published PDF using fixed editorial text.

## Environment variables

No credentials or environment file are required for the Python checks.

| Name | Purpose | Example |
|---|---|---|
| `OPENBLAS_NUM_THREADS` | Set inside the impact notebook to limit memory use | `1` |

## Challenges and solutions

- **Time rules expired.** Two rules covered only the first six elapsed hours, so they could never fire in the later test. I kept their zero counts and evaluated recurring windows separately. [See all results](docs/phase5/README.md).
- **Annual totals disagreed.** I kept type and state figures separate, recorded the gaps and preserved missing values. [Cleaning log](docs/CLEANING_LOG.md)
- **Repeated transactions lacked IDs.** I flagged 1,081 exact repeats across 31 fields. Excluding repeats reduced later fraud labels from 211 to 201.

## Future improvements

- Validate scenarios against actual collection costs and timing.
- Test frozen rules on fresh local data under a daily review limit. The European sample covers September 2013 and cannot establish performance in India.

## Author and contact

Personal portfolio project built with AI assistance. My focus was testing time-based rules on later transactions.

**Data Detective** · [@Blackpanther63 on GitHub](https://github.com/Blackpanther63) · [Ask a project question](https://github.com/Blackpanther63/bank-fraud-pattern-analysis/issues)

## License

The original project code and accompanying documentation are available under the [MIT License](LICENSE).

Third-party datasets and source reports remain subject to their own terms. The downloaded OpenML metadata did not establish redistribution rights. See the [source log](docs/SOURCE_LOG.md).
