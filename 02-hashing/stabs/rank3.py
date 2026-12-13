"""Integer certificate, no floating point except optional status lines.
Use Python 3.9+, no packages. Run without -O. Relative entropy in nat.
"""
from collections import Counter
from functools import lru_cache
from math import factorial
from bounds import I,S,ln

def ipow(z,n):
 if n<0:return 1/ipow(z,-n)
 return I(1) if n==0 else z*ipow(z,n-1)
def cross(p):
 q=p/3
 return 2*S((1-p)*q)+2*q-ipow(1-4*q,2)
p=I('.183841750314','.183841750315')
assert cross(I(p.x))<0 and cross(I(p.y))>0
q=p/3; eta=1-4*q
u=S(q/(1-p)); sigma=1/(1+u); ell=ln((1-p)/q)
assert sigma<'.8' and sigma>'.78'
def kernel_average(n,method):
 # S_n is sum of n ternary steps
 z=I(0)
 for j in range(n+1):
  prob=I(0)
  for t in range((n-j)//2+1):
   mult=factorial(n)//(factorial(t+j)*factorial(t)*factorial(n-j-2*t))
   prob+=mult*ipow(sigma/2,2*t+j)*ipow(1-sigma,n-j-2*t)
  a=ipow(u,j)
  if method=='K':ker=(1/a+a)/2*ln(1+a*a)+j*ell/2*a
  if method=='BKM':ker=I(1) if not j else j*ell*a/(1-a*a)
  z+=(2 if j else 1)*prob*ker
 return z
assert kernel_average(6,'K')<'.357'
y=7*ipow(eta,6)
assert ((1+y)*ln(1+y)-y)/(y*y)>'.364'
assert kernel_average(16,'BKM')<'.385'
assert 2*ln(2)-1>'.386'
print('kernel bounds ok')
# All subsequent finite-dimensional checks at the larger rational p.
D=3*10**12; Q=183841750315; A=D-3*Q; U=D-4*Q
MUL=10**24
def core(a,b):
 # lower bound for MUL*log(a/b) with 1<=a/b<=2
 assert b<=a<=2*b
 t=(a-b)*MUL//(a+b);v=t;w=t
 for j in range(3,61,2):
  v=v*t*t//(MUL*MUL); w+=v//j
 return 2*w
LOGTWO=core(2,1)
def loglo(a,b):
 # floor errors for atanh series incl geometric tail < 2200 units.
 # error after argument reduction, if |e|<=256, < 10^6 units.
 if a<b:return -loglo(b,a)-10**6
 e=0
 while a>2*b:b*=2;e+=1
 assert e<=256 and b>0
 return core(a,b)+e*LOGTWO
def parity(k):return bin(k).count('1')%2
@lru_cache(None)
def DBlo(W):
 t=max(W);fac=D**t;n=len(W)
 coeff=[U**w*D**(t-w) for w in W]
 y=[sum((-1)**parity(x&i)*v for i,v in enumerate(coeff)) for x in range(n)]
 assert min(y)>0 and sum(y)==n*fac
 return sum(k*loglo(k,fac) for k in y)//(n*fac)
@lru_cache(None)
def logsumhi(shifts):
 # ln(1+sum (Q/A)**j) over nontrivial shifts j
 aa=max(0,max(shifts));bb=max(0,-min(shifts))
 denom=A**aa*Q**bb
 numerator=denom+sum(A**(aa-j)*Q**(bb+j) for j in shifts)
 return loglo(numerator,denom)+10**6
def DEhi(cols,r):
 dist={(0,)*((1<<r)-1):1}
 for a,b in cols:
  nxt={}
  col=[parity(y&a)+2*parity(y&b) for y in range(1,1<<r)]
  for i,u in enumerate((A,Q,Q,Q)):
   dif=tuple(int(i==0)-int(i==j) for j in col)
   for t,w0 in dist.items():
    t2=tuple(x+y for x,y in zip(t,dif));nxt[t2]=nxt.get(t2,0)+u*w0
  dist=nxt
 scale=D**len(cols)
 assert sum(dist.values())==scale
 return sum(w0*logsumhi(tuple(sorted(k))) for k,w0 in dist.items())//scale+1
E=[0]+[DEhi([(1,0)]*j,1) for j in range(1,24)]
assert E[10]*100000<108*MUL
assert min(DBlo((0,a))-E[a] for a in range(1,6))*10000>76*MUL
@lru_cache(None)
def E2(a,b,c):
 assert a<=b<=c<=a+b and (a+b+c)%2==0
 if c>6:return E[a]+E[b]+E[c]
 def classes(d):
  return [(1,2)]*d+[(1,0)]*((a+c-b-d)//2)+[(2,0)]*((b+c-a-d)//2)+[(3,0)]*((a+b-c-d)//2)
 return max(DEhi(classes(d),2) for d in range(0,a+b-c+1,2))
gap2=min(DBlo((0,a,b,c))-E2(a,b,c) for a in range(2,6) for b in range(a,10) for c in range(b+a%2,a+b+1,2))
assert gap2*1000>8*MUL
print('rank2 finite minimum lower bound',gap2/MUL)
trips=[(i,j,i^j) for i in range(1,8) for j in range(i+1,8) if i^j>j]
perms=[(0,i,j,i^j,k,i^k,j^k,i^j^k) for i in range(1,8) for j in range(1,8) if j!=i for k in range(1,8) if k!=i and k!=j and k!=i^j]
def grid3():
 seen=set()
 for a in range(2,6):
  for b in range(a,10):
   for c in range(b+a%2,a+b+1,2):
    for d in range(b,10):
     for e in range(d+a%2,a+d+1,2):
      for f in range(d+b%2,b+d+1,2):
       if abs(e-f)>c:continue
       for g in range(d+c%2,min(d+c,e+b,f+a)+1,2):
        if abs(g-e)>b or abs(g-f)>a:continue
        W=(0,a,b,c,d,e,f,g)
        if W in seen:continue
        M=tuple(-sum((-1)**bin(x&i).count('1')*W[i] for i in range(8))//2 for x in range(1,8))
        if min(M)<0:continue
        for pi in perms:seen.add(tuple(W[i] for i in pi))
        yield W,M
def cl3(m,k=0):
 if k==7:
  if all(x%2==0 for x in m):yield [(i+1,0) for i,t in enumerate(m) for _ in range(t//2)]
  return
 t=trips[k]
 for j in range(1+min(m[h-1] for h in t)):
  m2=tuple(x-j*(i+1 in t) for i,x in enumerate(m))
  for cls in cl3(m2,k+1):yield [t[:2]]*j+cls
def upper3(W):
 singles=[E[x] for x in W]
 return sum(singles)-max(sum(singles[j] for j in t)-E2(*sorted(W[j] for j in t)) for t in trips)
def verify():
 count=0;bad=0;hist=Counter();gap=MUL;gap_exact=MUL
 for W,M in grid3():
  count+=1
  val=DBlo(W)-upper3(W)
  if val>0:
   gap=min(gap,val)
   continue
  bad+=1
  for cols in cl3(M):
   hist[len(cols)]+=1
   assert tuple(sum(bool(parity(y&a) or parity(y&b)) for a,b in cols) for y in range(8))==W
   val=DBlo(W)-DEhi(cols,3)
   assert val>0
   gap_exact=min(gap_exact,val)
 print('weights',count,'remaining',bad,'classes',sum(hist.values()),hist)
 print('rank3 lower bounds',gap/MUL,gap_exact/MUL)
 assert count==2250 and bad==46 and sum(hist.values())==150
 assert gap*10000>2*MUL and gap_exact*1000>33*MUL
verify()
