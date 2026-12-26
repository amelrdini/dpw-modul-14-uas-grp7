import csv, json
from pathlib import Path
base = 'UAS-DATA-QUALITY/INDIVIDUAL-CHALLENGES/C03-DATA-QUALITY-TRADEOFF'
print('E2 (work_e2/experiment_summary.csv)')
print(f"{'run':<5}{'diamati':<9}{'quar':<6}{'qrate%':<9}{'branch':<9}{'omisi':<7}{'compl':<8}")
for r in csv.DictReader(open(base + '/work_e2/GRP-07/experiment_summary.csv')):
    print(f"{r['run_number']:<5}{r['input_records']:<9}{r['invalid_records']:<6}{float(r['quarantine_rate_percent']):<9.2f}{r['branch_decision']:<9}{r['omission_count']:<7}{r['completeness_rate']:<8}")
print()
print('E4 (experiment_result.json per run)')
for n in range(1, 6):
    d = json.loads(Path(base + f'/work/GRP-07/SCN-E4-TIME/run_0{n}/experiment_result.json').read_text())
    print(f'run_0{n}: quar={d["invalid_records"]} | sla_breach_count={d["timeliness_summary"]["sla_breach_count"]}')
