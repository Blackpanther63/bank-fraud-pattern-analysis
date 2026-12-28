# Bank fraud | Power BI Desktop

Open [Fraud.pbip](../powerbi/Fraud.pbip) in Power BI Desktop with both sibling folders. Select **Home → Refresh**. The default empty `ProjectRoot` loads embedded aggregate CSVs. No service publication or user assignments were made.

## Walkthrough

1. **India** compares RBI reporting years. With All selected, annual cards and the type breakdown use the latest visible year. Select one FY to change it. RBI reports 10,114 cases and ₹48,021 crore for FY 2025–26. Average size rose from ₹138.28 to ₹474.80 lakh. Review the large cases reported afresh before drawing conclusions about incident frequency.
2. Right-click a year in the RBI table → **Drill through** → State and Recovery View. The field passed is Fiscal[FY]. To compare other years, clear the FY drill-through filter using the eraser in Visualizations. Hover over bars to see supporting measures.
3. **State and Recovery** uses Q2460 Annex 2. The FY 2025–26 total is ₹36.84 crore below the type total. Retain the separate denominators. The rank includes UTs. The benchmark selection in [Phase 6](phase6/README.md) excludes UTs and uses the highest recovery rate among the five largest states by amount involved.
4. Choose **25** or 50 in Gap closed. The estimate equals the chosen fraction times the positive difference between involved amount at the peer rate calculated at refresh and actual recovery. FY 2025–26 only. Other years return blank. The 50% default gives ₹1,707.23 crore before costs. Do not sum individual state scenarios to estimate the national result.
5. Modeling → View as → Maharashtra → OK. **The role test** shows ₹24,164.49 crore involved and ₹793.67 crore recovered. Stop viewing restores all states. This example role filters the States table alone. RBI and type figures remain national.
6. **Europe, September 2013** uses the later 140,021 transactions. R1–R5 are original rules. R4 and R5 cannot fire beyond the original six hours. S4 and S5 repeat the window and are exploratory. S5 has the highest precision and S4 the highest recall. No rule demonstrates deployment readiness. Daily alerts normalize the observed interval, while workload is the actual number flagged. The text below the visuals summarizes the full test.

## Model and checks

- Home → Transform data → select **RBI**, **Types**, **States** and **Rules**. Check text labels, whole-number counts and fixed-decimal Indian amounts. Missing numeric fields in two Lakshadweep records remain null. Close & Apply.
- **Model view** shows three single-direction relationships from Fiscal to RBI, Types and States. The scenario parameter and European rules are disconnected. There are no exact observation dates. Annual comparisons use the previous fiscal start year. Elapsed seconds cannot identify calendar dates.
- [Saved M and DAX](../powerbi/Fraud.SemanticModel/model.bim) contains all 28 measures and the role. [Build script](../powerbi/build.py) creates a fresh project with `python powerbi/build.py NewReview`. Open the new project, refresh and save.
- The hidden PeerBenchmark table stores only the national benchmark rate. It stays independent of the Maharashtra role. The scenario uses the visible exposure and recovery with that national rate.
- For local CSVs run `python powerbi/build.py LocalReview --local` after rebuilding. Update the ProjectRoot parameter if you move that copy.

## Refresh the audit

1. Refresh the model and exit View as. In DAX Query View run [export.dax](../powerbi/export.dax).
2. Copy the result with column headers into a UTF-8 text file at `powerbi/exports/latest.tsv`. Use tab separators, decimal points, no digit grouping and one data row. Percentages are already scaled.
3. Run `python docs/phase9/check.py --export powerbi/exports/latest.tsv`. Add `--full` to recompute rule metrics from clean transactions. The audit prints the query timestamp and file hash, then checks the FY, peer rate and eleven metrics. The default TSV records the displayed query result from Desktop at two-decimal precision. A new export is required after model changes.

| Default view | SQL and observed cards |
|---|---|
| RBI | 10,114 cases · ₹48,021 crore · ₹474.80 lakh per case · −57.36% cases YoY |
| State and UT | ₹47,873.21 crore involved · ₹2,905.90 crore recovered · 6.07% · ₹1,707.23 crore estimated |
| Later Europe sample | 211 frauds · 1.92% highest precision · 32.70% highest recall |

See the [source log](SOURCE_LOG.md) and [cleaning log](CLEANING_LOG.md) for definitions and reporting caveats.
