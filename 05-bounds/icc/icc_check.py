"""Rational certification of the auxiliary-input test. Only the standard library is used."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache

def log_unit(x):
    """Enclose ln x on [1,2] with 55 terms of 2 atanh((x-1)/(x+1))."""
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    w, a = z, F(0)
    for i in range(55):
        a += 2*w/(2*i+1)
        w *= z*z
    return a, a+2*w/(111*(1-z*z))

L2, H2 = log_unit(F(2))

@lru_cache(None)
def nlog(x):
    assert 0 < x <= 1
    j = 0
    while x < 1:
        x *= 2
        j += 1
    l, h = log_unit(x)
    return j-h/L2, j-l/H2

def entropy(prob):
    lo, hi = F(0), F(0)
    for a,b in prob:
        assert 0 < a <= b <= 1
        lo += a*nlog(b)[0]
        hi += b*nlog(a)[1]
    return lo, hi

def H4(x):
    return entropy([(1-x,1-x)]+[(x/3,x/3)]*3)

def decimal_string(v,digits=21,up=False):
    t=10**digits
    n=-((-v*t)//1) if up else (v*t)//1
    return f'{n//t}.{n%t:0{digits}d}'

def print_bounds(label,bounds):
    print(label, '[',decimal_string(bounds[0]),',',decimal_string(bounds[1],up=True),']')

def calculate():
    p=F(1,10)
    q=F(1,10000)
    v=4*p/3
    eta=1-v
    tau=1-2*v*q/3
    det=q*(1-q)*(eta+v/3-eta*eta)
    x=tau*tau-4*det
    scale=1<<100
    n=isqrt((scale*scale*x.numerator)//x.denominator)
    l,h=F(n,scale),F(n+1,scale)
    assert l*l<=x<h*h
    eig=[((tau+l)/2,(tau+h)/2), ((tau-h)/2,(tau-l)/2)]+[(v*q/3,v*q/3)]*2
    assert sum(a for a,b in eig)<=1<=sum(b for a,b in eig)
    sa=entropy(eig)
    sp=H4(p+eta*q)
    u=(1+sa[0]-sp[1],1+sa[1]-sp[0])
    z=H4(q)
    hp=H4(p)
    rh=(1-hp[1],1-hp[0])
    g=(u[0]-rh[1],u[1]-rh[0])
    theta=(rh[0]/(rh[0]+z[1]),rh[1]/(rh[1]+z[0]))
    for name,val in [('hashing',rh),('S(Z)',z),('u (auxiliary trial, not an achievable rate)',u),
                     ('u minus hashing',g),('R_h/(R_h+S(Z))',theta)]:
        print_bounds(name,val)
    assert u[0]>F('0.3725449594361449524')
    assert g[0]>F('0.0000368030975417918')
    assert theta[0]>F('.995')
    print("PASS")

if __name__=='__main__':
    calculate()
