-- Portable KPI audit. Run against clean snapshots using powerbi/audit.py.
WITH annual AS (
 SELECT report_fy, cases, involved_cr, LAG(cases) OVER (ORDER BY report_fy) AS prior_cases
 FROM rbi_totals
)
SELECT cases, involved_cr, ROUND(100.0*involved_cr/cases,2),
 ROUND(100.0*(cases-prior_cases)/prior_cases,2) FROM annual WHERE report_fy='2025-26';

WITH current_year AS (
 SELECT * FROM india_states WHERE report_fy='2025-26'
), peers AS (
 SELECT 1.0*recovered_cr/involved_cr AS rate
 FROM current_year
 WHERE involved_cr>0 AND recovered_cr IS NOT NULL AND state_ut NOT IN (
  'Andaman and Nicobar Islands','Chandigarh','Dadra and Nagar Haveli and Daman & Diu',
  'Jammu and Kashmir','Ladakh','Lakshadweep','NCT of Delhi','Puducherry'
 )
 ORDER BY involved_cr DESC,state_ut ASC LIMIT 5
), base AS (
 SELECT SUM(involved_cr) AS a,SUM(recovered_cr) AS r,
 (SELECT CASE WHEN COUNT(*)=5 THEN MAX(rate) END FROM peers) AS benchmark FROM current_year
)
SELECT ROUND(a,2),ROUND(r,2),ROUND(100.0*r/a,2),ROUND(0.5*MAX(0,a*benchmark-r),2),
 ROUND(100.0*benchmark,2) FROM base;

WITH test AS (
 SELECT elapsed_seconds AS sec, amount AS x, is_fraud AS y
 FROM europe_cards WHERE elapsed_seconds>=86400
), hits AS (
 SELECT 1 AS id,y,x<1 AS flag FROM test UNION ALL
 SELECT 2,y,x=1 FROM test UNION ALL
 SELECT 3,y,x>=500 FROM test UNION ALL
 SELECT 4,y,sec<21600 FROM test UNION ALL
 SELECT 5,y,sec<21600 AND x<=1 FROM test UNION ALL
 SELECT 6,y,sec%86400<21600 FROM test UNION ALL
 SELECT 7,y,sec%86400<21600 AND x<=1 FROM test
), score AS (
 SELECT id, SUM(y) AS frauds, SUM(flag) AS alerts, SUM(flag*y) AS caught FROM hits GROUP BY id
)
SELECT MAX(frauds),ROUND(MAX(100.0*caught/NULLIF(alerts,0)),2),ROUND(MAX(100.0*caught/frauds),2) FROM score;
