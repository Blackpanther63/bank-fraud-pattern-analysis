"""Build a local, one-time Workbench loader from the eight Phase 3 exports."""
from pathlib import Path
import csv, re
from decimal import Decimal as D

root = Path(__file__).resolve().parents[1]
out = root / 'sql' / '01_load.local.sql'
sources = ['india_types','india_states','india_payments','india_payment_totals',
           'rbi_bank_group','rbi_operation','rbi_totals','europe_cards']
sizes = [30,108,88,11,21,30,3,284807]
def literal(value):
    if not value:
        return 'NULL'
    if re.fullmatch(r'[0-9]+(?:[.][0-9]+)?',value):
        return value
    assert re.fullmatch(r"[a-zA-Z0-9 ,./_&()'-]+",value), value
    return "'" + value.replace("'","''") + "'"

with out.open('x',encoding='utf8',newline='\n') as f:
    def emit(sql):
        print(sql,file=f)
    emit('CREATE DATABASE bank_fraud_20261228 CHARACTER SET utf8mb4;\nUSE bank_fraud_20261228;')
    checks, views = [], []
    for name, size in zip(sources,sizes):
        with (root/'data'/'clean'/(name+'.csv')).open(encoding='utf8',newline='') as src:
            cols,*rows = csv.reader(src)
        assert len(rows)==size and all(len(row)==len(cols) for row in rows)
        assert all(re.fullmatch('[a-z_0-9]+',c) for c in cols)
        card = name=='europe_cards'
        table = 'stg_'+name
        if card:
            definition = """source_row INT UNSIGNED PRIMARY KEY, elapsed_seconds INT UNSIGNED NOT NULL,
 elapsed_hour SMALLINT UNSIGNED NOT NULL, amount DECIMAL(15,2) NOT NULL,
 is_fraud TINYINT UNSIGNED NOT NULL, repeat_31_fields TINYINT UNSIGNED NOT NULL"""
            metrics = ['is_fraud','amount','repeat_31_fields']
        else:
            key = cols[1]
            extra = 'recovered_cr DECIMAL(15,2),' if 'recovered_cr' in cols else ''
            definition = f"""report_fy CHAR(7), {key} VARCHAR(120), cases INT UNSIGNED,
 involved_cr DECIMAL(15,2), {extra} status VARCHAR(24) NOT NULL, PRIMARY KEY(report_fy,{key})"""
            metrics = ['cases','involved_cr']+(['recovered_cr'] if extra else [])
            views.append(f"SELECT '{name}' AS series, report_fy, {key} AS member_name, cases, involved_cr, " + ('recovered_cr' if extra else 'NULL AS recovered_cr') + f", status FROM {table}")
        emit(f'CREATE TABLE {table} ({definition}) ENGINE=InnoDB;')
        emit('START TRANSACTION;')
        for i in range(0,size,5000):
            vals = ['('+','.join(map(literal,row))+')' for row in rows[i:i+5000]]
            emit(f'INSERT INTO {table} VALUES\n'+',\n'.join(vals)+';')
        emit('COMMIT;')
        tests = [f'COUNT(*)={size}']
        for metric in metrics:
            values = [D(row[cols.index(metric)]) for row in rows if row[cols.index(metric)]]
            tests.extend([f'COUNT({metric})={len(values)}',f'SUM({metric})={sum(values)}'])
        print(name,tests)
        checks.append(f"SELECT '{name}' AS dataset,COUNT(*) AS loaded_rows,IF("+' AND '.join(tests)+f",'PASS','FAIL') AS python_check FROM {table}")
    emit('CREATE VIEW v_stage_check AS\n'+'\nUNION ALL\n'.join(checks)+';')
    emit('CREATE VIEW v_india_stage AS\n'+'\nUNION ALL\n'.join(views)+';')
    emit('SELECT * FROM v_stage_check;')
