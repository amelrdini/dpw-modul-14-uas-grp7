import json
from collections import Counter
from pathlib import Path
b = Path('UAS-DATA-QUALITY/INDIVIDUAL-CHALLENGES/C01-FAULT-DIAGNOSIS/work/GRP-07')
for s in ('SCN-E1-ACC', 'SCN-E3-CONS'):
    d = json.loads((b/s/'run_01'/'experiment_result.json').read_text())
    ev = d['ground_truth_comparison']['record_level_evaluation']
    print('=' * 60)
    print(s)
    print('valid =', d['valid_records'], '| quarantined =', d['invalid_records'])
    print('confusion_matrix =', ev['confusion_matrix'])
    print('recall =', ev['metrics']['recall'], '| precision =', ev['metrics']['precision'])
    print('FN per fault_type =', dict(Counter(m['fault_type'] for m in ev['missed_faults'])))
