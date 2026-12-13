#!/usr/bin/env python3
"""One-site bound, natural logs, total nonidentity Pauli probability p=1/10.
Integer/rational enclosure only. Python >=3.8, no third-party packages.
"""
from fractions import Fraction as Q
from functools import lru_cache

S = 10**36
N = 1024
G = 128*N

def ln_small(a,b):
    # 1 <= a/b <= 2.  z=(a-b)/(a+b) in [0,1/3].
    # Approximate S*z^(2j+1) from below with floor recurrence.
    # Each power costs <9/8 ulp, the final integer division <1 ulp.
    # 44 summands and a tail <= 2 S / (89*3**89*(1-1/9)) <1.
    assert b <= a <= 2*b
    r, d = a-b, a+b
    power, ans = S*r//d, 0
    rr, dd = r*r, d*d
    for j in range(44):
        ans += 2*power//(2*j+1)
        power = power*rr//dd
    return ans, ans+160

ln2lo, ln2hi = ln_small(2,1)
def log_bounds(x):
    a, b = x.numerator, x.denominator
    assert a > 0 and b > 0
    if a < b:
        lo, hi = log_bounds(Q(b,a))
        return -hi, -lo
    k = 0
    while a > 2*b:
        b *= 2
        k += 1
    lo,hi = ln_small(a,b)
    return lo+k*ln2lo, hi+k*ln2hi

class I:
    def __init__(self,lo,hi=None):
        self.lo = Q(lo)
        self.hi = self.lo if hi is None else Q(hi)
        assert self.lo <= self.hi
    def __add__(self,r):
        if isinstance(r,I):
            return I(self.lo+r.lo, self.hi+r.hi)
        return I(self.lo+r, self.hi+r)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,r):
        return self+(-r)
    def __rsub__(self,r):
        return (-self)+r
    def __mul__(self,r):
        assert isinstance(r,(int,Q))
        a,b = self.lo*r, self.hi*r
        return I(min(a,b),max(a,b))
    __rmul__=__mul__
    def __repr__(self):
        return '[%.14g, %.14g]'%(float(self.lo),float(self.hi))

def logI(x):
    lo, hi = log_bounds(x)
    return I(Q(lo,S), Q(hi,S))

@lru_cache(maxsize=None)
def base(j):
    # S * (1-x)*ln(1+26x)/x, x = j/G
    if j == 0:
        return 26*S, 26*S
    a,b=log_bounds(Q(G+26*j,G))
    return a*(G-j)//j, -((-b*(G-j))//j)

def integral(y):
    # J_m = int_0^1 (1-x) ln(1+26x)/(x(1+(y-1)x)^m) dx, m=1,2,3.
    # Simpson on 8 subintervals. Fourth derivative <= 50400 M^4
    # with M times the subinterval width <=1. See the proof.
    assert Q(9,10) <= y <= 128
    z = y-1
    den = z.denominator*G
    ans = [I(0) for _ in range(3)]
    for a,b in ((0,1),(1,2),(2,4),(4,8),(8,16),(16,32),(32,64),(64,128)):
        lo,hi=[0]*3,[0]*3
        for k in range(N+1):
            j = a*N+k*(b-a)
            u,v=base(j)
            weight = 1 if k in (0,N) else (4 if k%2 else 2)
            h = den+z.numerator*j
            p,r=1,1
            for m in range(3):
                p *= den
                r *= h
                lo[m] += weight*(u*p//r)
                hi[m] -= weight*((-v*p)//r)
        for m in range(3):
            ans[m] += I(lo[m],hi[m])*Q(b-a,3*G*S)
    return tuple(w+I(-1,1)*Q(280,N**4) for w in ans)

q = Q(1,30)
b0 = Q(13,15)+Q(2,15)*logI(Q(2,15))
D = b0-4*q
@lru_cache(maxsize=None)
def F(y):
    z=y-1
    j1,j2,j3=integral(y)
    # Avoid interval*interval products through a common-sign enclosure.
    f=y*logI(y)-z
    assert D.lo>0 and (f.lo>=0 or y==1)
    a=I(D.lo*f.lo,D.hi*f.hi) if y!=1 else I(0)
    logy=logI(y)
    prods=[w*t for w in (D.lo,D.hi) for t in (logy.lo,logy.hi)]
    return (q*z*z*j1-a, q*z*(j1+j2)-I(min(prods),max(prods)),
            2*q*j3-D*(1/y))

def certify(A,B,C,centers):
    def residual(y):
        y=Q(y)
        f,g,h=F(y)
        return f-A*(y-1)**2-B*(y-1)-C,g-2*A*(y-1)-B,h-2*A
    # y times the second derivative is concave and negative for large y.
    # Thus two distinct maxima suffice, bracketed here by derivative signs.
    for a,m,b in centers:
        a,m,b=map(Q,(a,m,b))
        f,g,h=residual(m)
        left,right=residual(a)[1],residual(b)[1]
        assert left.lo>0 and right.hi<0
        # Show strict concavity throughout [a,b] by the sign of y*H'' at 25
        # and on the endpoint of [a,b] nearest 25.
        inner=b if b<25 else a
        assert residual(25)[2].lo>0 and residual(inner)[2].hi<0
        u=f.hi+max(abs(g.lo),abs(g.hi))*max(b-m,m-a)
        print('center',str(m),'H, Hprime',f,g,'upper',float(u))
        assert u<0
    if B==C==0:
        assert residual(1)[2].hi<0
    loss=(3*A+C)*Q(S,ln2lo)
    print('upper in bits',float(loss))
    return loss

if __name__=='__main__':
    # H = F - A(y-1)^2 - B(y-1) - C.
    endpoint=certify(Q('0.002269991'),Q('0.00460367'),Q('0.000061562'),
                     [('0.9734','0.97344','0.9735'),
                      ('113.94','113.95','113.96')])
    uniform=certify(Q('0.002311285'),0,0,
                    [('111.064','111.065','111.066')])
    assert endpoint < Q("0.009913529467795") and uniform < Q("0.01000344")
    assert 10*logI(Q(18,5)).hi < 30*D.lo
    rh=1+(Q(9,10)*logI(Q(9,10)).hi+Q(1,10)*logI(Q(1,30)).hi)*Q(S,ln2hi)
    assert rh+endpoint < Q("0.382421685806399")
    assert rh+endpoint-Q("0.372508088486227") < Q("0.009913597320172")
    print('R upper',float(rh+endpoint))
    print('OK')
