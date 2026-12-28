# Bank fraud analysis · Visual gallery

[Back to the project](../README.md) · [Power BI](#power-bi) · [Excel](#excel) · [SQL](#sql) · [Python](#python) · [Checks](#checks) · [Brief](#brief)

Select any image to open the full-size original. On a phone, open the original and zoom in to read individual rows.

## Power BI

The first three pages are direct exports from [Power BI Desktop](../powerbi/Fraud.pbip). The model and DAX previews use the [semantic model](../powerbi/Fraud.SemanticModel/model.bim) and [saved DAX results](../powerbi/exports/default.tsv).

### Fraud in India

RBI reports fell 57.36% while the amount involved rose 46.39%. The reporting rules changed during this period.

[![Fraud in India — RBI reports fell 57.36% while the amount involved rose 46.39%. The reporting rules changed during this period.](../images/dashboard-india.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/dashboard-india.png)

### State and Recovery View

Closing half the gap to the peer rate would imply ₹1,707.23 crore before costs. This is a hypothetical estimate.

[![State and Recovery View — Closing half the gap to the peer rate would imply ₹1,707.23 crore before costs. This is a hypothetical estimate.](../images/dashboard-state-recovery.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/dashboard-state-recovery.png)

### Alert Rules

In the later European sample, S5 had the best precision and S4 had the best recall.

[![Alert Rules — In the later European sample, S5 had the best precision and S4 had the best recall.](../images/dashboard-alert-rules.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/dashboard-alert-rules.png)

### Fiscal relationships

Fiscal filters the RBI, Types and States tables. The European rules use a separate population.

[![Fiscal relationships — Fiscal filters the RBI, Types and States tables. The European rules use a separate population.](../images/gallery/model.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/model.png)

### DAX measures

The default estimate uses half the positive gap to the peer rate.

[![DAX measures — The default estimate uses half the positive gap to the peer rate.](../images/gallery/dax.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/dax.png)

## Excel

All ten sheets come from the [management workbook](../excel/Fraud_Management.xlsx), exported through Excel Desktop. Only print settings changed in a temporary copy. The last preview shows the [Power Query script](../excel/phase2/FullCards.pq) and its output schema.

### KPI Summary

The workbook separates RBI reporting trends from the Q2460 state recovery scenario.

[![KPI Summary — The workbook separates RBI reporting trends from the Q2460 state recovery scenario.](../images/excel-workbook.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/excel-workbook.png)

### Main Analysis

Compare three reporting years and inspect the selected year by category.

[![Main Analysis — Compare three reporting years and inspect the selected year by category.](../images/gallery/excel-analysis.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-analysis.png)

### Impact Calculator

The sensitivity table varies the target rate and the share of the gap closed.

[![Impact Calculator — The sensitivity table varies the target rate and the share of the gap closed.](../images/gallery/excel-impact.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-impact.png)

### Data Quality

A ₹36.84 crore difference in FY 2025–26 is preserved across the two Q2460 breakdowns.

[![Data Quality — A ₹36.84 crore difference in FY 2025–26 is preserved across the two Q2460 breakdowns.](../images/gallery/excel-quality.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-quality.png)

### Alert Tests

The original and recurring rules show different workloads on the same later sample.

[![Alert Tests — The original and recurring rules show different workloads on the same later sample.](../images/gallery/excel-alerts.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-alerts.png)

### Type Pivot

Compare amounts involved by fraud category across the three reporting years.

[![Type Pivot — Compare amounts involved by fraud category across the three reporting years.](../images/gallery/excel-type-pivot.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-type-pivot.png)

### State Pivot

Compare reported amounts across states and union territories with the fiscal year slicer.

[![State Pivot — Compare reported amounts across states and union territories with the fiscal year slicer.](../images/gallery/excel-state-pivot.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-state-pivot.png)

### Types

Q2460 Annex 1 lists national categories by fiscal year.

[![Types — Q2460 Annex 1 lists national categories by fiscal year.](../images/gallery/excel-types.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-types.png)

### States

Q2460 Annex 2 lists state and territory figures. Open the full image to inspect all 108 rows.

[![States — Q2460 Annex 2 lists state and territory figures. Open the full image to inspect all 108 rows.](../images/gallery/excel-states.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-states.png)

### RBI

National totals and operational categories come from the RBI annual report.

[![RBI — National totals and operational categories come from the RBI annual report.](../images/gallery/excel-rbi.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/excel-rbi.png)

### Power Query

The import selects elapsed seconds, amount and fraud label, then derives elapsed hours.

[![Power Query — The import selects elapsed seconds, amount and fraud label, then derives elapsed hours.](../images/gallery/power-query.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/power-query.png)

## SQL

### MySQL Workbench

[Query 3](../sql/03_business.sql#L14-L18) returned 30 rows. The editor, result grid and execution log are shown together.

[![MySQL Workbench showing Query 3, ten FY 2025–26 results and the execution log confirming 30 rows returned](../images/mysql-workbench-query-03.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/mysql-workbench-query-03.png)

### SQLite replays

These are formatted query and result previews. The [12 MySQL queries](../sql/03_business.sql) were replayed in SQLite against local cleaned CSVs with equivalent input columns. Queries 6, 7 and 12 use decimal division and query 6 uses an integer cast for SQLite. The original MySQL scripts are unchanged. Longer results show the first ten rows. [MySQL workflow](PHASE4_SQL.md)

### 01 · Reported cases and amount by fraud type

The totals are grouped by reporting year and category.

[![01 · Reported cases and amount by fraud type — The totals are grouped by reporting year and category.](../images/gallery/sql-01.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-01.png)

### 02 · Average amount per case

The mean rose to ₹474.80 lakh per reported case in FY 2025–26.

[![02 · Average amount per case — The mean rose to ₹474.80 lakh per reported case in FY 2025–26.](../images/gallery/sql-02.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-02.png)

### 03 · Recovery by type

Advances recovered 6.84% and Others recovered 0.28% in FY 2025–26.

[![03 · Recovery by type — Advances recovered 6.84% and Others recovered 0.28% in FY 2025–26.](../images/gallery/sql-03.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-03.png)

### 04 · Largest states and territories

The ranking includes union territories, unlike the five-state recovery benchmark.

[![04 · Largest states and territories — The ranking includes union territories, unlike the five-state recovery benchmark.](../images/gallery/sql-04.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-04.png)

### 05 · Unrecovered amounts

The running sum is a proxy. Later recoveries can change the balance.

[![05 · Unrecovered amounts — The running sum is a proxy. Later recoveries can change the balance.](../images/gallery/sql-05.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-05.png)

### 06 · Year-over-year change

The first year has no previous year for comparison.

[![06 · Year-over-year change — The first year has no previous year for comparison.](../images/gallery/sql-06.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-06.png)

### 07 · Digital payment channels

The window sum supplies the denominator for each channel.

[![07 · Digital payment channels — The window sum supplies the denominator for each channel.](../images/gallery/sql-07.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-07.png)

### 08 · Differences between reported totals

Subtracting state totals from type totals preserves the reported gaps.

[![08 · Differences between reported totals — Subtracting state totals from type totals preserves the reported gaps.](../images/gallery/sql-08.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-08.png)

### 09 · Advances share

This share uses RBI operational categories and a different denominator from Q2460.

[![09 · Advances share — This share uses RBI operational categories and a different denominator from Q2460.](../images/gallery/sql-09.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-09.png)

### 10 · Elapsed hours

The European development period uses elapsed hours, not local time.

[![10 · Elapsed hours — The European development period uses elapsed hours, not local time.](../images/gallery/sql-10.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-10.png)

### 11 · Amount bands

Each transaction falls into one of five amount bands.

[![11 · Amount bands — Each transaction falls into one of five amount bands.](../images/gallery/sql-11.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-11.png)

### 12 · Development rules

These rules can overlap. The first 24 hours are separate from the later test.

[![12 · Development rules — These rules can overlap. The first 24 hours are separate from the later test.](../images/gallery/sql-12.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/sql-12.png)

## Python

Each preview pairs a code cell with its saved output from [the executed notebooks](../notebooks).

### 03 · Cleaning

Eight cleaned CSVs were read back and checked against their source data frames.

[![03 · Cleaning — Eight cleaned CSVs were read back and checked against their source data frames.](../images/gallery/notebook-03.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/notebook-03.png)

### 05 · Later rule test

The sensitivity check excludes subsequent repeats while the main analysis retains them.

[![05 · Later rule test — The sensitivity check excludes subsequent repeats while the main analysis retains them.](../images/gallery/notebook-05.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/notebook-05.png)

### 06 · Recovery scenarios

The three alternatives close 25%, 50% and 100% of the peer gap.

[![06 · Recovery scenarios — The three alternatives close 25%, 50% and 100% of the peer gap.](../images/gallery/notebook-06.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/notebook-06.png)

## Checks

The [comparison CSV](phase9/comparison.csv) records agreement across tools. The command output comes from a local test run.

### KPI reconciliation

All eleven metrics matched across Python, SQL, Excel and the Power BI export.

[![KPI reconciliation — All eleven metrics matched across Python, SQL, Excel and the Power BI export.](../images/gallery/audit.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/audit.png)

### Regression tests

The offline demo and three automated tests passed.

[![Regression tests — The offline demo and three automated tests passed.](../images/gallery/tests.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/gallery/tests.png)

## Brief

[Download the one-page PDF](phase9/Executive_summary.pdf) for the management summary.

### Executive summary

The brief separates Indian recovery scenarios from European alert performance.

[![Executive summary — The brief separates Indian recovery scenarios from European alert performance.](../images/09-summary.png)](https://raw.githubusercontent.com/Blackpanther63/bank-fraud-pattern-analysis/main/images/09-summary.png)
