"""Rigorous interval checks. Python 3.9+ standard library."""
from fractions import Fraction as R
from math import isqrt
class I:
 def __init__(self,x,y=None):self.x,self.y=R(x),R(x if y==None else y)
 def __add__(self,d):
  d=i(d);return I(self.x+d.x,self.y+d.y)
 __radd__=__add__
 def __neg__(self):return I(-self.y,-self.x)
 def __sub__(self,d):return self+(-i(d))
 def __rsub__(self,d):return i(d)+(-self)
 def __mul__(self,d):
  d=i(d);a=[u*v for u in (self.x,self.y) for v in (d.x,d.y)]
  return I(min(a),max(a))
 __rmul__=__mul__
 def __truediv__(self,d):
  d=i(d);assert d.x>0
  return self*I(1/d.y,1/d.x)
 def __rtruediv__(self,d):return i(d)/self
 def __gt__(self,d):return self.x>i(d).y
 def __lt__(self,d):return self.y<i(d).x
 def __repr__(self):return '[%.12g, %.12g]'%(float(self.x),float(self.y))
def i(x):return x if isinstance(x,I) else I(x)
def S(x):
 x=i(x);assert x.x>=0
 k=10**28
 f=lambda z:isqrt(int(z*k*k))
 return I(R(f(x.x),k),R(1+f(x.y),k))
def _ln(x):
 assert x>0
 if x<1:return -_ln(1/x)
 e=0
 while x>2:x/=2;e+=1
 k=10**36
 y=(x-1)/(x+1)
 a=b=int(y*k);u=a
 for j in range(3,83,2):
  a=a*b*b//(k*k);u+=a//j
 # floor loss < 2000 units, power tail < 1 unit
 return I(R(2*u,k),R(2*u+2001,k))+(e*_ln(R(2)) if e else 0)
def ln(x):
 x=i(x);return I(_ln(x.x).x,_ln(x.y).y)
def L(x):return ln(x)/ln(2)
def h(x):return -x*L(x)-(1-x)*L(1-x)
def run(p):
 q=p/3;eta=1-4*q;v=2*S(q*(1-p))+2*q
 b=L(1+v);a=L(1+3*v)
 beta=a-2*b;alpha=b-beta
 lam=1-h((1-S(eta))/2)
 return 2-h(p)-p*L(3)-a,1-h(2*q)-b,lam*lam*(3-lam)-a,lam*lam-b,alpha,beta
eps=R(1,10**11)
for j,p in enumerate(['.12473663331','.13340096981','.12275087289']):
 assert run(I(p))[j]>0 and run(I(p)+eps)[j]<0
 print('root',j,p,'to +1e-11 certified')
p=I('.12473663331','.12473663332')
q=p/3;eta=1-4*q;a=run(p);alpha,beta=a[-2:]
assert alpha>'.392' and alpha<'.393' and beta>'.158' and beta<'.159'
assert 2*q/eta>'.0997'
x=eta/3+q
assert a[1]>'.036'
assert 3*x*L(4*x)+q*L(4*q)-alpha*L(R(4,3))-beta*3*(1-h(I(1)/3))>'.029'
r=I('.131');r0=I('.0997')
assert alpha*r*(2+r)>4*beta/(3*S(3)*(1+r))
assert alpha*r0*(2+r0)>2*beta/(3*S(3)*(1+r0))
s=r/r0-1
assert alpha*r0*(2+r0)>2*beta*(1/(1+s)-(1+r0)*(1+r0)/((1+s)*(1+s)*(1+s)))
print('pair split ok')
p=I('.12275087289','.12275087290')
a=run(p);assert a[3]>'.008'
print('universal two-level channel ok')
