"""Run all new endpoint and finite-code checks with CPython 3.9+."""
from pathlib import Path
from hashlib import sha256
import subprocess,sys
base=Path(__file__).resolve().parent
if not __debug__:
    raise SystemExit('Run Python without -O')
if (base/'SHA256SUMS').exists():
    for line in (base/'SHA256SUMS').read_text().splitlines():
        ref,name=line.split('  ',1)
        assert sha256((base/name).read_bytes()).hexdigest()==ref,name
    print('SHA256 OK')
checks=['abupper/certify_ab.py','abupper/certify_four.py','abupper/certify_t.py',
        'global/certify_obstruction.py',
        'random/verify_pair.py','stabs/bounds.py','stabs/arimoto.py','stabs/rank3.py',
        'nonstab/anti_check.py']
for name in checks:
    print('========',name,flush=True)
    f=base/name
    subprocess.run([sys.executable,'-B',f.name],cwd=f.parent,check=True)
print('All listed numerical certificates passed. Analytic arguments require separate review.')

