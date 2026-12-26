import json
from pathlib import Path
p = Path('UAS-DATA-QUALITY/INDIVIDUAL-CHALLENGES/C02-PIPELINE-RECOVERY/work/GRP-07/group_execution_summary.json')
s = json.loads(p.read_text())
print('overall_status =', s['overall_status'], '| completed =', s['completed_runs'], '/', s['planned_runs'], '| failed =', s['failed_runs_count'])
for r in s['runs']:
    print(r['scenario_id'], 'run', r['run_number'], '->', r['status'])
print('dataset_immutability_verified =', s['dataset_immutability_verified'])
print('canonical before == after:', s['dataset_canonical_sha256_before'] == s['dataset_canonical_sha256_after'])
