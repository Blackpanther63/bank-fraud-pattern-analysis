# Bank fraud management review

Personal portfolio project using public data. The [workbook](../excel/Fraud_Management.xlsx) contains a fixed snapshot for FY 2023–24 through FY 2025–26. Pivot refresh uses the embedded data. It does not download new reports.

1. Start with **KPI Summary**. RBI reported cases fell 57.36% year over year while the amount involved rose 46.39%. Average amount per reported case rose from ₹138.28 lakh to ₹474.80 lakh. Reporting dates can differ from incident dates. Review the 314 cases reported afresh before interpreting the trend.
2. Check **Data Quality**. The RBI annual controls pass. Q2460 type totals exceed state totals by 18 cases, ₹36.84 crore involved and ₹0.07 crore recovered in FY 2025–26. Keep both views separate. Six missing measures across two years for Lakshadweep remain blank. The cause of the gaps is unconfirmed.
3. Choose a year in **Main Analysis** C13. This changes only the Q2460 category breakdown. For FY 2025–26, Advances accounts for about 85% of the amount involved. Review large advances by case age and collateral before allocating collection resources.
4. On **Type Pivot** or **State Pivot**, select a **report year**. Click the slicer's clear-filter icon to restore all years. Each slicer controls its own PivotTable.
5. Change **Impact Calculator** C9 from 50% to 25% or 100%. Read C12 and KPI Summary G14. Restore 50%. The calculator always uses FY 2025–26. West Bengal had the highest recovery rate among the five states with the largest amounts involved. The baseline includes reporting union territories.
6. Read the **sensitivity table** across for alternative benchmarks and down for the share of the gap closed. C24 links to C12. Excel Data → What-If Analysis → Data Table uses C24:G27 with row input C10 and column input C9. Column F uses the unrounded peer rate. Each cell is a separate gross estimate before costs. Case mix, timing and feasibility need validation.

Alert Tests covers a separate European dataset. Keep its results separate from the Indian amounts.

## Optional transaction imports

The included workbook is a saved aggregate snapshot. Its original generator used a private toolkit. No generator is required to open the workbook or run the checks.

In a separate workbook create a Text parameter named `ProjectRoot` containing the absolute project folder without a trailing slash. Paste [Cards.pq](../excel/Cards.pq) into a blank Power Query for the original ARFF or [FullCards.pq](../excel/phase2/FullCards.pq) for the rebuilt CSV. Keep transaction workbooks private.
