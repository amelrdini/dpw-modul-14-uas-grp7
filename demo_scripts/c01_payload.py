import json
from pathlib import Path
b = Path('UAS-DATA-QUALITY/INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/work/GRP-07')
q = json.loads((b/'SCN-E1-ACC'/'run_01'/'quarantine_output.json').read_text())
print('### CONTOH DIKARANTINA (E1) - total', len(q), 'record')
print(json.dumps(q[0], indent=2, ensure_ascii=True))
for s in ('SCN-E1-ACC', 'SCN-E3-CONS'):
    d = json.loads((b/s/'run_01'/'experiment_result.json').read_text())
    m = d['ground_truth_comparison']['record_level_evaluation']['missed_faults'][0]
    inj = json.loads((b/s/'run_01'/'injected_dataset.json').read_text())
    rec = next(r for r in inj if r.get('transaction_id') == m['transaction_id'])
    print()
    print('### CONTOH LOLOS / FALSE NEGATIVE', s, '-', m['fault_type'], '-', m['reason'])
    print(json.dumps(rec, indent=2, ensure_ascii=True))
