USE bank_fraud_20261228;
-- India grain is one series member per reporting year. Always filter series.
CREATE TABLE dim_fy (
 fy_id SMALLINT UNSIGNED PRIMARY KEY, report_fy CHAR(7) NOT NULL UNIQUE
);
CREATE TABLE dim_member (
 member_id INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
 series VARCHAR(40) NOT NULL, member_name VARCHAR(120) NOT NULL,
 UNIQUE KEY uq_series_member(series, member_name)
);
CREATE TABLE fact_india (
 fy_id SMALLINT UNSIGNED NOT NULL, member_id INT UNSIGNED NOT NULL,
 cases INT UNSIGNED, involved_cr DECIMAL(15,2), recovered_cr DECIMAL(15,2),
 status VARCHAR(24) NOT NULL, PRIMARY KEY(fy_id,member_id),
 INDEX ix_member_year(member_id,fy_id),
 FOREIGN KEY(fy_id) REFERENCES dim_fy(fy_id),
 FOREIGN KEY(member_id) REFERENCES dim_member(member_id)
);
-- Europe grain is one ARFF observation. No geography or year joins to India.
CREATE TABLE dim_hour (
 elapsed_hour SMALLINT UNSIGNED PRIMARY KEY, elapsed_day TINYINT UNSIGNED NOT NULL
);
CREATE TABLE fact_card (
 source_row INT UNSIGNED PRIMARY KEY, elapsed_seconds INT UNSIGNED NOT NULL,
 elapsed_hour SMALLINT UNSIGNED NOT NULL, amount DECIMAL(15,2) NOT NULL,
 is_fraud TINYINT UNSIGNED NOT NULL CHECK(is_fraud IN (0,1)),
 repeat_31_fields TINYINT UNSIGNED NOT NULL CHECK(repeat_31_fields IN (0,1)),
 INDEX ix_time_amount(elapsed_seconds,amount), INDEX ix_hour_flag(elapsed_hour,is_fraud),
 FOREIGN KEY(elapsed_hour) REFERENCES dim_hour(elapsed_hour)
);
START TRANSACTION;
INSERT INTO dim_fy SELECT DISTINCT LEFT(report_fy,4),report_fy FROM v_india_stage;
INSERT INTO dim_member(series,member_name)
 SELECT DISTINCT series,member_name FROM v_india_stage ORDER BY series,member_name;
INSERT INTO fact_india
 SELECT y.fy_id,m.member_id,s.cases,s.involved_cr,s.recovered_cr,s.status
 FROM v_india_stage s JOIN dim_fy y USING(report_fy)
 JOIN dim_member m USING(series,member_name);
INSERT INTO dim_hour SELECT DISTINCT elapsed_hour,1+FLOOR(elapsed_hour/24) FROM stg_europe_cards;
INSERT INTO fact_card SELECT * FROM stg_europe_cards;
COMMIT;
CREATE VIEW v_india AS
 SELECT y.report_fy,m.series,m.member_name,f.cases,f.involved_cr,f.recovered_cr,f.status
 FROM fact_india f JOIN dim_fy y USING(fy_id) JOIN dim_member m USING(member_id);
CREATE VIEW v_card AS
 SELECT f.*,h.elapsed_day FROM fact_card f JOIN dim_hour h USING(elapsed_hour);
-- Check each joined record, including nulls, against staging.
CREATE VIEW v_join_check AS
 SELECT s.series AS dataset, COUNT(*) AS stage_n, COUNT(v.report_fy) AS joined_n,
 SUM(NOT ((s.cases <=> v.cases) AND (s.involved_cr <=> v.involved_cr)
 AND (s.recovered_cr <=> v.recovered_cr) AND (s.status <=> v.status))) AS errors
 FROM v_india_stage s LEFT JOIN v_india v USING (report_fy,series,member_name)
 GROUP BY s.series
 UNION ALL
 SELECT 'europe_cards',COUNT(*),COUNT(v.source_row),
 SUM(IF(s.elapsed_seconds=v.elapsed_seconds AND s.elapsed_hour=v.elapsed_hour
 AND s.amount=v.amount AND s.is_fraud=v.is_fraud AND s.repeat_31_fields=v.repeat_31_fields
 AND v.elapsed_day=1+FLOOR(s.elapsed_seconds/86400),0,1))
 FROM stg_europe_cards s LEFT JOIN v_card v USING(source_row);
SELECT a.dataset,a.python_check,j.stage_n,j.joined_n,j.errors,
 IF(a.loaded_rows=j.stage_n AND j.stage_n=j.joined_n AND j.errors=0
 AND a.python_check='PASS','PASS','FAIL') AS star_check
 FROM v_stage_check a JOIN v_join_check j USING(dataset);
