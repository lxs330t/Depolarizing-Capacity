from pathlib import Path
import hashlib,subprocess,re,sys,zipfile
base=Path(__file__).resolve().parent
if not __debug__: raise SystemExit("Please enable assertions")
if (base/"SHA256SUMS").is_file():
    for line in (base/"SHA256SUMS").read_text().splitlines():
        h,name=line.split("  ",1)
        assert hashlib.sha256((base/name).read_bytes()).hexdigest()==h,name
    print("SHA256 manifest OK.",flush=True)
tex=(base/"Endpoint.tex").read_text()
stack=[]
for match in re.finditer(r'\\(begin|end)\{([^{}]+)\}',tex):
    op,key=match.groups()
    if op=='begin':stack.append(key)
    else: assert stack.pop()==key
assert not stack
assert tex.count('{')==tex.count('}') and tex.count('$')%2==0
for ref in re.findall(r'\\eqref\{([^}]+)\}',tex): assert ('\\label{'+ref+'}') in tex
for source in re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',tex):
    for key in source.split(','):assert ('\\bibitem{'+key+'}') in tex
for path in base.glob("*.md"):
    t=path.read_text()
    assert t.count(r'\[')==t.count(r'\]'),path.name
    assert t.count(r'\(')==t.count(r'\)'),path.name
    assert t.count(r'\begin{')==t.count(r'\end{'),path.name
with zipfile.ZipFile(base/"previous.zip") as z:
    assert z.testzip() is None
    assert "00_START_HERE_CN.md" in z.namelist()
print("Source delimiters, references and previous archive OK. No TeX compilation.",flush=True)
for name in ['verify_point.py','verify_window.py','check_matrix.py']:
    print('-----',name,flush=True)
    subprocess.run([sys.executable,'-B',str(base/name)],check=True)
print("All listed tests passed. Analytical arguments require separate verification.")

