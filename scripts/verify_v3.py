import json
from pathlib import Path
import csv
d=json.loads(Path('evidence/v3/chunk-route-graph.json').read_text())['graph']
assert len(d)==40 and len({(r['kind'],r['sha256']) for r in d})==40
assert sum(len(r['routes']) for r in d)==218
assert all(r['moduleIds']=='HOLD_NO_SOURCE_BODY' for r in d)
with open('evidence/v3/component-register.csv') as f:rows=list(csv.DictReader(f))
assert len(rows)==23 and sum(r['route']=='/' for r in rows)==9
assert all(r['status']=='INFERRED' for r in rows)
print('PASS V3 chunk graph and reconstruction provenance')
