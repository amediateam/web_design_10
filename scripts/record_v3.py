import json
from pathlib import Path
a=json.loads(Path('evidence/v3/acceptance.json').read_text())
assert a['status']=='PASS_LOCAL_V3_ACCEPTANCE'
f=a['final']
p=Path('RECOVERY_V3.md')
p.write_text(p.read_text()+f"\n## Final measured local acceptance\nGitHub Actions {f['run']}, implementation {f['implementation_commit']}: 30 screenshots, 29 functional checks, zero JS page errors, zero external browser requests. 30 PNG hashes and viewport geometry validated; {f['changed_screenshots']} screenshot hashes changed vs baseline. Both full browser reports and before/after measurements retained in evidence/v3/final; acceptance.json records HOLD gates. Automated acceptance is local only; no original pixel parity or original motion claim. No public deployment.\n")
