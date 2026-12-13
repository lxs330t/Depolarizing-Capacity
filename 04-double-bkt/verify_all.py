"""Check every finite test. Does not prove the analytical theorems."""
from pathlib import Path
import subprocess,sys,hashlib,zipfile
path=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Do not disable assertions")
if (path/'SHA256SUMS').exists():
    for line in (path/'SHA256SUMS').read_text().splitlines():
        sha,name=line.split('  ')
        assert hashlib.sha256((path/name).read_bytes()).hexdigest()==sha,(name,sha)
for f in path.glob('*.md'):
    s=f.read_text()
    for a,b in [(r'\(',r'\)'),(r'\[',r'\]'),('{','}')]:
        assert s.count(a)==s.count(b),(f,a)
    assert s.count(r'\begin{')==s.count(r'\end{')
with zipfile.ZipFile(path/'previous.zip') as z:assert z.testzip() is None
print('Checked sources and previous archive.',flush=True)
for f in ['verify_cycle.py','certify_left.py','verify_right.py','verify_filter.py','verify_physical.py']:
    print('======',f,flush=True)
    subprocess.run([sys.executable,'-B',str(path/f)],cwd=path,check=True)
print('All finite checks passed. Analytical results require separate review.')

