# Phase 4 | MySQL Workbench results

Personal portfolio project on public data. Local MySQL 8.0.39 database `bank_fraud_20261228`.

## Reproduce the checks

1. Run `python sql/build_load.py` after rebuilding the CSVs. For a fresh instance only, [build_load.py](../sql/build_load.py) converts eight clean CSVs into a local SQL file. It creates a new file exclusively and never overwrites an existing loader. Open the generated 01_load.local.sql once in Workbench with Ctrl+Shift+O and run with Ctrl+Shift+Enter. Confirm **eight staging passes**.
2. On a fresh load run [02_star.sql](../sql/02_star.sql) once. The **join audit** compares every joined record with staging, including missing values. To recheck an existing database run only the final SELECT with the project schema active.
3. Open [03_business.sql](../sql/03_business.sql) and use Ctrl+Shift+Enter. For an individual query, first run the USE statement, then click inside the query and press Ctrl+Enter.

## Model

- India uses dim_fy (11 years) and dim_member (73 series and label combinations) linked to fact_india (291 rows). The composite key preserves one row per year and member. Select exactly one series before summing amounts. Published totals and breakdowns overlap. Q8 compares each side only after aggregation.
- Europe uses dim_hour (48 elapsed hours) linked to fact_card (284,807 records). The source row is the key. Subsequent identical observations are retained. Indexes support filtering by time, amount and hour.
- [Source definitions](SOURCE_LOG.md) and [cleaning decisions](CLEANING_LOG.md) apply throughout. Indian amounts are in INR crore unless specified. European amounts use source units.

## Practice before opening the solution

Using stg_india_types, group cases and involved_cr by report_fy and fraud_type. Check that the result has 30 rows. Compare your query with Q1.

### 01. How many reported cases and how much money by type and FY?

Q2460 Advances led FY 2025–26 with 10,678 reported cases and ₹40,739.74 crore involved. Review large credit cases first. The category gives no borrower-level detail.

Row counts 30 → 30

```sql
SELECT report_fy, fraud_type, SUM(cases) AS reported_cases, SUM(involved_cr) AS amount_cr
FROM stg_india_types GROUP BY report_fy, fraud_type
ORDER BY report_fy DESC, amount_cr DESC;
```

### 02. What was the average amount per case in each RBI report year?

RBI amount per case rose from ₹138.28 lakh to ₹474.80 lakh in FY 2025–26. Compare case size alongside volume. A few large cases can move the mean.

Row counts 3 → 3

```sql
SELECT y.report_fy, f.cases, f.involved_cr,
 ROUND(100*f.involved_cr/NULLIF(f.cases,0),2) AS lakh_per_case
FROM fact_india f JOIN dim_fy y USING(fy_id) JOIN dim_member m USING(member_id)
WHERE m.series='rbi_totals' ORDER BY y.fy_id;
```

### 03. What proportion was recovered by type and year?

Advances recovered ₹2,787.90 crore against ₹40,739.74 crore involved in FY 2025–26, a 6.84% ratio. Check recovery timelines before comparing performance. The reply does not track recovery cohorts.

Row counts 30 → 30

```sql
SELECT report_fy,member_name,recovered_cr,involved_cr,
 ROUND(100*recovered_cr/NULLIF(involved_cr,0),2) AS recovery_pct
FROM v_india WHERE series='india_types'
ORDER BY report_fy DESC,involved_cr DESC;
```

### 04. Which states and UTs rank highest by amount involved?

Maharashtra ranked first in FY 2025–26 at ₹24,164.49 crore involved and ₹793.67 crore recovered (3.28%). West Bengal was second at ₹5,479.89 crore. Review Maharashtra's large cases. Absolute totals do not measure individual risk without exposure data.

Row counts 108 → 15

```sql
WITH ranked AS (
 SELECT report_fy,member_name,involved_cr,recovered_cr,
 ROUND(100*recovered_cr/NULLIF(involved_cr,0),2) AS recovery_pct,
 DENSE_RANK() OVER(PARTITION BY report_fy ORDER BY involved_cr DESC) AS state_rank
 FROM v_india WHERE series='india_states' AND involved_cr IS NOT NULL
)
SELECT * FROM ranked WHERE state_rank<=5 ORDER BY report_fy DESC,state_rank,member_name;
```

### 05. How much involved amount remains after reported recoveries?

The Q2460 balance was ₹45,004.08 crore in FY 2025–26. Across three reporting years the arithmetic sum was ₹86,782.46 crore. Use this as a reconciliation figure only. Actual loss, unique incidents and the current outstanding balance cannot be derived.

Row counts 30 → 3

```sql
-- This running balance is a proxy only. Realized loss is unavailable.
WITH annual AS (
 SELECT report_fy,SUM(involved_cr)-SUM(recovered_cr) AS balance_cr
 FROM v_india WHERE series='india_types' GROUP BY report_fy
)
SELECT report_fy,balance_cr,
 SUM(balance_cr) OVER(ORDER BY report_fy ROWS UNBOUNDED PRECEDING) AS cumulative_balance_cr
FROM annual ORDER BY report_fy;
```

### 06. How did RBI case volume and amount change together?

RBI FY 2025–26 cases fell 57.36% while the amount involved rose 46.39% year over year. Inspect reclassifications. RBI included 314 cases involving ₹30,199 crore reported afresh. Event dates and reporting dates can differ.

Row counts 3 → 3

```sql
WITH prior_year AS (
 SELECT report_fy,cases,involved_cr,LAG(cases) OVER(ORDER BY report_fy) AS prev_cases,
 LAG(involved_cr) OVER(ORDER BY report_fy) AS prev_cr
 FROM v_india WHERE series='rbi_totals'
)
SELECT report_fy,cases,involved_cr,
 ROUND(100*(CAST(cases AS SIGNED)-CAST(prev_cases AS SIGNED))/NULLIF(prev_cases,0),2) AS case_change_pct,
 ROUND(100*(involved_cr-prev_cr)/NULLIF(prev_cr,0),2) AS amount_change_pct
FROM prior_year ORDER BY report_fy;
```

### 07. Which digital payment channels account for the most reported cases in FY 2025-26?

AEPS / other Aadhaar accounted for 3,319 of 5,997 reported cases (55.34%). Credit cards led by amount at ₹20.16 crore in FY 2025–26. Separate queue volume from value. Reporting scope limits comparisons with earlier periods.

Row counts 88 → 8

```sql
SELECT member_name,cases,involved_cr,
 ROUND(100*cases/NULLIF(SUM(cases) OVER(),0),2) AS case_share_pct
FROM v_india WHERE series='india_payments' AND report_fy='2025-26'
ORDER BY cases DESC;
```

### 08. How far apart are the two Q2460 breakdowns?

Type minus state in FY 2025–26 was 18 cases, ₹36.84 crore involved and ₹0.07 crore recovered. Keep the source views separate. The remaining differences are unexplained.

Row counts 138 → 6 → 3

```sql
WITH a AS (
 SELECT report_fy,series,SUM(cases) AS n,SUM(involved_cr) AS amt,SUM(recovered_cr) AS rec
 FROM v_india WHERE series IN ('india_types','india_states') GROUP BY report_fy,series
)
SELECT t.report_fy,t.n-s.n AS case_gap,t.amt-s.amt AS amount_gap_cr,t.rec-s.rec AS recovery_gap_cr
FROM a t JOIN a s USING(report_fy) WHERE t.series='india_types' AND s.series='india_states'
ORDER BY t.report_fy;
```

### 09. What share of RBI amounts was reported under Advances?

Advances represented ₹40,774 crore of ₹48,021 crore in RBI VI.3 for FY 2025–26 (84.91%). Review loan controls. Use the RBI denominator for this ratio. Q2460 uses a different reporting scope.

Row counts 30 → 3

```sql
SELECT report_fy,SUM(CASE WHEN member_name='Advances' THEN involved_cr ELSE 0 END) AS advances_cr,
 SUM(involved_cr) AS total_cr,
 ROUND(100*SUM(CASE WHEN member_name='Advances' THEN involved_cr ELSE 0 END)
 /NULLIF(SUM(involved_cr),0),2) AS advances_pct
FROM v_india WHERE series='rbi_operation' GROUP BY report_fy ORDER BY report_fy;

-- Europe only. Use the first 24 elapsed hours for development. Reserve day two.
```

## Europe | First 24 elapsed hours only

144,786 observations included 281 fraud labels. The later period remains reserved for testing.

### 10. Which elapsed hours have the highest observed fraud rate?

Elapsed hour 2 had 21 flags in 1,576 observations (1.3325%), the highest development rate. Check timing stability later. Hour 2 is two to three hours after the dataset began.

Row counts 144786 → 24

```sql
SELECT elapsed_hour,COUNT(*) AS transactions,SUM(is_fraud) AS frauds,
 ROUND(100*AVG(is_fraud),4) AS fraud_pct
FROM v_card WHERE elapsed_day=1 GROUP BY elapsed_hour ORDER BY fraud_pct DESC,elapsed_hour;
```

### 11. How does the fraud rate vary by amount in original units?

Amounts of 500 or more had 18 flags in 4,982 observations (0.3613%). The 1 to below 10 band contained 113 flags. Compare counts and rates before prioritizing a band. Currency is unspecified.

Row counts 144786 → 5

```sql
WITH bands AS (
 SELECT CASE WHEN amount<1 THEN 'A below 1' WHEN amount<10 THEN 'B 1 to <10'
 WHEN amount<100 THEN 'C 10 to <100' WHEN amount<500 THEN 'D 100 to <500'
 ELSE 'E 500+' END AS amount_band,is_fraud
 FROM v_card WHERE elapsed_day=1
)
SELECT amount_band,COUNT(*) AS transactions,SUM(is_fraud) AS frauds,
 ROUND(100*AVG(is_fraud),4) AS fraud_pct FROM bands GROUP BY amount_band ORDER BY amount_band;
```

### 12. What workload and fraud coverage do five candidate filters produce?

Amount exactly 1 caught the most flags (83). The combined time and amount rule gave the highest precision (2.90%). Keep the five definitions fixed for a later test. Even the most precise rule generated 1,374 false alerts. Capacity is unknown.

Row counts 144786 × 5 → 723930 → 5

```sql
-- Rules can overlap. Count a transaction at most once per rule.
WITH rules AS (
 SELECT 1 AS id,'Amount below 1' AS rule_name UNION ALL
 SELECT 2,'Amount exactly 1' UNION ALL SELECT 3,'Amount 500+' UNION ALL
 SELECT 4,'Hours 0-5' UNION ALL SELECT 5,'Hours 0-5 and amount <=1'
), scored AS (
 SELECT r.id,r.rule_name,c.is_fraud,
 CASE r.id WHEN 1 THEN c.amount<1 WHEN 2 THEN c.amount=1
 WHEN 3 THEN c.amount>=500 WHEN 4 THEN c.elapsed_hour<6
 WHEN 5 THEN (c.elapsed_hour<6 AND c.amount<=1) END AS hit
 FROM v_card c CROSS JOIN rules r WHERE c.elapsed_day=1
), counts AS (
 SELECT id,rule_name,COUNT(*) AS reviewed,SUM(is_fraud) AS frauds,
 SUM(hit) AS alerts,SUM(hit*is_fraud) AS caught
 FROM scored GROUP BY id,rule_name
)
SELECT id,rule_name,alerts,caught,alerts-caught AS false_alerts,
 ROUND(100*caught/NULLIF(alerts,0),2) AS precision_pct,
 ROUND(100*caught/NULLIF(frauds,0),2) AS recall_pct,
 alerts AS alerts_per_day,reviewed,frauds FROM counts ORDER BY id;
```

### First-day workload

| Candidate | Alerts per day | Caught | False alerts | Precision | Recall |
|---|---:|---:|---:|---:|---:|
| Below 1 | 8,241 | 28 | 8,213 | 0.34% | 9.96% |
| Exactly 1 | 7,201 | 83 | 7,118 | 1.15% | 29.54% |
| At least 500 | 4,982 | 18 | 4,964 | 0.36% | 6.41% |
| Hours 0–5 | 12,340 | 55 | 12,285 | 0.45% | 19.57% |
| Hours 0–5 and amount at most 1 | 1,415 | 41 | 1,374 | 2.90% | 14.59% |

Each rule scores the same population. A transaction can trigger several rules. Do not sum alerts across rules. No review capacity or deployment threshold has been assumed.
