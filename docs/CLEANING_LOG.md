# Cleaning log

Phase 1 review queue. No records changed. [X] means pending verification.

| Issue | Rows affected | Action and reason |
|---|---|---|
| Card and internet decline | [X] | Q2432 annex cites revised directions of 15 July 2024 limiting payment reporting through FMR to fraud against banks. RBI VI.2–3 use INR 1 lakh and above. Verify implementation, earlier thresholds and category mapping separately before comparing. |
| Reporting year | [X] | Keep reporting FY. RBI VI.2 includes 314 cases reported afresh in FY 2025–26 involving INR 30,199 crore. Do not automatically remove these as duplicates. |
| Type versus state totals | [X] | For each FY compute type minus state for cases and INR crore separately. Gap [X]. Check scope and rounding before explaining it. |
| Recovery scope | [X] | Confirm matching populations and dates. Separate bank recovery and victim refunds. State rate and impact stay [X] if unsupported. |
| Hidden variables | [X] | Leave V1–V28 uninterpreted. Time is elapsed seconds, not local clock time. Check Amount and Class before use. |
| Class imbalance | [X] | Verify fraud count and prevalence against OpenML. Compare precision, recall, false alerts and alerts per day. An all-genuine rule misses every fraud. |
| Geography | [X] | Keep Indian aggregates and European transactions separate to avoid invalid comparisons. |

## Phase 2 source review | 2026-12-27

Read-only checks from docs/check_sources.py. No edits, joins or imputations. Excel checks pending.
Q2460 totals below sum reported values only. Gaps are type minus state. All monetary columns are INR crore.

| FY | Type cases / involved / recovered | State cases / involved / recovered | Gap in the same order |
|---|---|---|---|
| 2023–24 | 345778 / 11677.86 / 499.34 | 345771 / 11659.63 / 499.32 | 7 / 18.23 / 0.02 |
| 2024–25 | 178310 / 32043.21 / 1443.35 | 178275 / 31562.57 / 1439.29 | 35 / 480.64 / 4.06 |
| 2025–26 | 23369 / 47910.05 / 2905.97 | 23351 / 47873.21 / 2905.90 | 18 / 36.84 / 0.07 |

- One Lakshadweep row has six blanks across FY 2023–24 and 2025–26. Unknown does not mean zero.
- One West Bengal count on p. 5 prints as 1,2 89. The check reads the digits as 1289. If excluded, the FY 2025–26 case gap is 1307. Neither interpretation closes the gap. Reason for residuals unknown. Keep both totals.
- Q2460 and RBI VI.3 have different scopes. RBI uses a one-lakh floor. Do not apply this floor to Q2460. The Q2432 FY 2025–26 total of 35.86 differs from Q2460 Card / Internet 35.85 by 0.01. Check source rounding and category coverage before attributing a reason.
- 284807 records, 31 fields, zero empty or ? tokens. Class is Boolean in this release, with 492 True and 284315 False. Amount sum 25162590.01. No currency assumption.

### 2026-12-27 | Independent source totals before Excel import
- RBI VI.2 (7 bank groups) and VI.3 (10 operation types) each reconcile to all three published case and amount totals at displayed precision. Percentage lines excluded. Dashes excluded from arithmetic and retained in the original.
- Q2432 p. 3 has 8 categories and 11 fiscal years. All 11 case totals match. In FY 2022–23, 189.45 + 54.28 + 176.40 = 420.13 crore against the printed 420.14 crore. Difference (detail minus total) is −0.01 crore. Rounding is possible but unconfirmed. Preserve both values. The other 10 amounts match.
- Five categories have no displayed figures for the first nine years (90 empty numeric cells). Keep these separate from zero counts. Excel verification remains pending.

## Standalone Excel review | 2026-12-27
No changes to raw files. The States sheet interprets the spaced West Bengal count as 1289. Review shows 6 missing state measures and 90 missing payment measures. Cards includes source positions 25, 50, ... 284800, giving 11392 rows with 24 frauds. Desktop filter matched COUNTIF. Hours groups all rows by floor(Time / 3600). Cards_all.csv preserves the three interpretable fields for all rows. Class is Boolean. No deduplication or missing-value replacement performed.

## Phase 3 | 2026-12-28 | Executed notebook

The following checks supersede earlier pending items. Raw files remain unchanged. The source controls and three yearly gaps above were reproduced. No joins were performed.

| Issue | Rows affected | Action | Reason |
|---|---:|---|---|
| Wide annual tables | 10 types, 36 states/UTs, 8 channels, 7 bank groups and 10 operations | Reshaped to 30, 108, 88, 21 and 30 records. Saved 11 payment and 3 RBI totals separately | Each key has one record per reporting FY. Avoid double counting summaries |
| Missing Q2460 figures | 2 Lakshadweep year rows, 6 cells | Keep null, mark missing | Zero is unverified |
| Spaced West Bengal count | 1 | Read 1,2 89 as 1289 and flag spacing_corrected | Preserve original digits and uncertainty |
| Q2460 type minus state | 3 years | Retain both breakdowns. See gap table above | No source explanation confirmed. Do not allocate residuals |
| Q2432 early categories | 45 year-channel rows, 90 cells | Keep null | Missing figures do not establish zero activity |
| Payment discrepancies | 1 FY 2022-23 detail total and 1 FY 2025-26 cross-source comparison | Retain 420.13 vs 420.14 and 35.86 vs 35.85 crore | Cause unknown |
| RBI dashes | 2 Local Area Banks amounts | Null with nil_or_negligible status | VI.2 does not specify exact values |
| RBI reporting dates | 3 FY totals | Keep 314 cases involving INR 30,199 crore reported afresh in FY 2025-26 | Reporting date can differ from event date. No record-level IDs |
| Card / Internet comparability | 2 consecutive FY rows under comparison | Flag 144,855 to 5,997 as a break in comparability | See reporting note below |
| Aggregate duplicate keys | 0 | Check year and dimension within each file | Avoid duplicate counting across different grains |
| European repeats | 1,081 subsequent exact matches across 31 source fields, including 19 fraud labels | Retain with repeat_31_fields = 1 | No transaction ID. Removing them would reduce fraud labels to 473 |
| European zero amounts | 1,825 | Keep source zeros | Valid numeric values, purpose unknown |
| European missing data | 0 of 284,807 rows | Check all fields and use elapsed seconds, elapsed hour, amount and binary class plus source position and repeat flag | V1–V28 are uninterpreted. Source position is not a bank transaction ID |
| Imbalance | 492 fraud labels in 284,807 rows | Keep prevalence 0.172749%. Evaluate later using precision, recall, false alerts and alerts per day | Predicting all genuine would catch zero frauds |

### Reporting note

Q2432 p. 3 and the [15 July 2024 RBI directions, 6.2–6.3](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12702) distinguish payment disputes from fraud established against banks for FMR. Individual fraud reporting applies irrespective of amount. RBI annual tables VI.2 and VI.3 separately select amounts of INR 1 lakh or more. No new amount cutoff was established as the reason for the drop. The exact timing and contribution of reporting changes to Q2460 are unresolved. Do not infer an underlying fall in fraud or use involved amounts as realized losses.

The two RBI breakdowns match all published controls. FY 2024-25 has 23,722 cases involving INR 32,803 crore. FY 2025-26 has 10,114 involving INR 48,021 crore. Amounts recovered are as published, with no assumption about recovery timing or victim refunds. India and Europe remain in separate files.
