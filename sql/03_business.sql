USE bank_fraud_20261228;

-- 01. How many reported cases and how much money by type and FY?
SELECT report_fy, fraud_type, SUM(cases) AS reported_cases, SUM(involved_cr) AS amount_cr
FROM stg_india_types GROUP BY report_fy, fraud_type
ORDER BY report_fy DESC, amount_cr DESC;

-- 02. What was the average amount per case in each RBI report year?
SELECT y.report_fy, f.cases, f.involved_cr,
 ROUND(100*f.involved_cr/NULLIF(f.cases,0),2) AS lakh_per_case
FROM fact_india f JOIN dim_fy y USING(fy_id) JOIN dim_member m USING(member_id)
WHERE m.series='rbi_totals' ORDER BY y.fy_id;

-- 03. What proportion was recovered by type and year?
SELECT report_fy,member_name,recovered_cr,involved_cr,
 ROUND(100*recovered_cr/NULLIF(involved_cr,0),2) AS recovery_pct
FROM v_india WHERE series='india_types'
ORDER BY report_fy DESC,involved_cr DESC;

-- 04. Which states and UTs rank highest by amount involved?
WITH ranked AS (
 SELECT report_fy,member_name,involved_cr,recovered_cr,
 ROUND(100*recovered_cr/NULLIF(involved_cr,0),2) AS recovery_pct,
 DENSE_RANK() OVER(PARTITION BY report_fy ORDER BY involved_cr DESC) AS state_rank
 FROM v_india WHERE series='india_states' AND involved_cr IS NOT NULL
)
SELECT * FROM ranked WHERE state_rank<=5 ORDER BY report_fy DESC,state_rank,member_name;

-- 05. How much involved amount remains after reported recoveries?
-- This running balance is a proxy only. Realized loss is unavailable.
WITH annual AS (
 SELECT report_fy,SUM(involved_cr)-SUM(recovered_cr) AS balance_cr
 FROM v_india WHERE series='india_types' GROUP BY report_fy
)
SELECT report_fy,balance_cr,
 SUM(balance_cr) OVER(ORDER BY report_fy ROWS UNBOUNDED PRECEDING) AS cumulative_balance_cr
FROM annual ORDER BY report_fy;

-- 06. How did RBI case volume and amount change together?
WITH prior_year AS (
 SELECT report_fy,cases,involved_cr,LAG(cases) OVER(ORDER BY report_fy) AS prev_cases,
 LAG(involved_cr) OVER(ORDER BY report_fy) AS prev_cr
 FROM v_india WHERE series='rbi_totals'
)
SELECT report_fy,cases,involved_cr,
 ROUND(100*(CAST(cases AS SIGNED)-CAST(prev_cases AS SIGNED))/NULLIF(prev_cases,0),2) AS case_change_pct,
 ROUND(100*(involved_cr-prev_cr)/NULLIF(prev_cr,0),2) AS amount_change_pct
FROM prior_year ORDER BY report_fy;

-- 07. Which digital payment channels account for the most reported cases in FY 2025-26?
SELECT member_name,cases,involved_cr,
 ROUND(100*cases/NULLIF(SUM(cases) OVER(),0),2) AS case_share_pct
FROM v_india WHERE series='india_payments' AND report_fy='2025-26'
ORDER BY cases DESC;

-- 08. How far apart are the two Q2460 breakdowns?
WITH a AS (
 SELECT report_fy,series,SUM(cases) AS n,SUM(involved_cr) AS amt,SUM(recovered_cr) AS rec
 FROM v_india WHERE series IN ('india_types','india_states') GROUP BY report_fy,series
)
SELECT t.report_fy,t.n-s.n AS case_gap,t.amt-s.amt AS amount_gap_cr,t.rec-s.rec AS recovery_gap_cr
FROM a t JOIN a s USING(report_fy) WHERE t.series='india_types' AND s.series='india_states'
ORDER BY t.report_fy;

-- 09. What share of RBI amounts was reported under Advances?
SELECT report_fy,SUM(CASE WHEN member_name='Advances' THEN involved_cr ELSE 0 END) AS advances_cr,
 SUM(involved_cr) AS total_cr,
 ROUND(100*SUM(CASE WHEN member_name='Advances' THEN involved_cr ELSE 0 END)
 /NULLIF(SUM(involved_cr),0),2) AS advances_pct
FROM v_india WHERE series='rbi_operation' GROUP BY report_fy ORDER BY report_fy;

-- Europe only. Use the first 24 elapsed hours for development. Reserve day two.
-- 10. Which elapsed hours have the highest observed fraud rate?
SELECT elapsed_hour,COUNT(*) AS transactions,SUM(is_fraud) AS frauds,
 ROUND(100*AVG(is_fraud),4) AS fraud_pct
FROM v_card WHERE elapsed_day=1 GROUP BY elapsed_hour ORDER BY fraud_pct DESC,elapsed_hour;

-- 11. How does the fraud rate vary by amount in original units?
WITH bands AS (
 SELECT CASE WHEN amount<1 THEN 'A below 1' WHEN amount<10 THEN 'B 1 to <10'
 WHEN amount<100 THEN 'C 10 to <100' WHEN amount<500 THEN 'D 100 to <500'
 ELSE 'E 500+' END AS amount_band,is_fraud
 FROM v_card WHERE elapsed_day=1
)
SELECT amount_band,COUNT(*) AS transactions,SUM(is_fraud) AS frauds,
 ROUND(100*AVG(is_fraud),4) AS fraud_pct FROM bands GROUP BY amount_band ORDER BY amount_band;

-- 12. What workload and fraud coverage do five candidate filters produce?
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
