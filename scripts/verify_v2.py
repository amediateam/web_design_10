"""Offline verification of frozen V1/V2 metadata and derived acceptance counts."""
import csv,json
from pathlib import Path
p=Path('evidence/v2')
d=json.loads((p/'audit.json').read_text())
v1=json.loads(Path('evidence/v1/audit.json').read_text())
assert d['stop_reason']=='HTTP 403'
assert d['requests']==58 and d['queued_remaining']==45 and d['valid_maps']==0
assert len(d['edges'])==847 and len(d['inventory'])==188
assert d['counts']=={'robots:200':1,'page:200':10,'js:200':34,'css:200':12,'map:403':1}
old={r['url']:r['sha256'] for r in v1['records'] if r['kind']=='page'}
pages=[r for r in d['records'] if r['kind']=='page']
assert all(old[r['url']]==r['sha256'] for r in pages)
for kind,n,b in [('js',28,2072038),('css',12,141769)]:
    g={r['sha256']:r for r in d['records'] if r['kind']==kind and r['status']==200}
    assert len(g)==n and sum(r['bytes'] for r in g.values())==b
    if kind=='js':assert sum('TURBOPACK' in r['profile']['markers'] for r in g.values())==27
for name,count in [('route-profiles.csv',10),('deduplicated-chunks.csv',40),('media-inventory.csv',188)]:
    with (p/name).open() as f:assert len(list(csv.DictReader(f)))==count
for lock,expected in [('package-lock.json',None),('next-preview/package-lock.json','16.5.1')]:
    j=json.loads(Path(lock).read_text())
    assert j['packages']['node_modules/react']['version']=='19.3.1'
    if expected:assert j['packages']['node_modules/next']['version']==expected
print('PASS frozen evidence, route hashes, JS/CSS deduplication, CSV counts and lock versions')
