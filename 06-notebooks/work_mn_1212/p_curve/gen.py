from pathlib import Path
import json
data=json.load(open('params.json'))
ns=[38,40,50,58,60,64,68,71,74,77,80,83,86,88,90,93,96,98,100,102,103,105,107,109,110,112,116,120,121,125]
param={}
for n in ns:
    w,ga,t,a,f,b,aa,gain,ub=data[str(n)]
    if n==38:t=.4;a=5e-6;b=.16;ga=1.26;aa=4e-12
    if n<=71:aa*=1.04
    param[n]=[str(x) for x in (w,ga,t,a,b,aa)]
Path('supplement/knots.json').write_text(json.dumps(param,indent=1))
s=Path('../main/filter_bound.py').read_text()
s=s[s.index("from fractions"):s.index("v=Q(2,15)")]
s=s.replace("sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'logdet'))\nfrom bound import","from previous_bound import")
s=s.replace("base=-li(Q(-26))","").replace('1+26s','1+cs').replace('Q(27,26)','((1+c)/c)').replace('Q(27)','(1+c)').replace('Q(26)','c').replace('(27-y)','(1+c-y)').replace('/26','/c').replace('w=Q(47,100)','').replace('j.hi<7','j.hi<40').replace('j.hi/30','j.hi*q')
header='''"""Uniform bound on R(p) for the qubit depolarizing channel.
Python 3.9+ standard library. Run without -O. All proofs use rational comparisons.
The optional worker count in argv[1] only changes runtime.
"""
import json
from multiprocessing import Pool
'''
Path("supplement/verify_curve.py").write_text(header+s)
