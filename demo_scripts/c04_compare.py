import json, hashlib
from pathlib import Path
base = Path('UAS-DATA-QUALITY/INDIVIDUAL-CHALLENGES/C04-REPRODUCIBILITY')
official = json.loads(Path('UAS-DATA-QUALITY/01-ENVIRONMENT/generated/GRP-07/GRP-07_dataset_manifest.json').read_text())['canonical_records_sha256']
print('RESMI       ', official)
for d in ('run_seedA_1', 'run_seedA_2', 'run_seedB'):
    h = json.loads((base/d/'GRP-07_dataset_manifest.json').read_text())['canonical_records_sha256']
    print(f'{d:<12}', h, '-> SAMA' if h == official else '-> BEDA')
print('group_config.json sha256:', hashlib.sha256(Path('UAS-DATA-QUALITY/config/group_config.json').read_bytes()).hexdigest())
