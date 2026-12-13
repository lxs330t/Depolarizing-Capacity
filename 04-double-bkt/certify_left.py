"""Exact integer/rational lower bounds for physical quantum capacity gain.
Only the finite scalar inequalities are checked here. Graph limit proof in notes.
Run with Python 3.9+, without -O.
"""
from fractions import Fraction as F
from math import isqrt, factorial, log10, pi, sqrt, acos, log, cos
def root(x,k=45):
    r=10**k
    a=isqrt(x.numerator*r*r//x.denominator)
    return F(a,r),F(a+1,r)
def atan_bounds(x,n=52):
    y=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    return y,y+x**(2*n+1)/(2*n+1)
p1,p2=atan_bounds(F(1,5)); q1,q2=atan_bounds(F(1,239))
piL,piU=16*p1-4*q2,16*p2-4*q1
assert F("3.141592653589793238462643383279502884")<piL<piU<F("3.141592653589793238462643383279502885")
# Upper bound for A_m uses sin((r+1)theta) <= (r+1)theta
# and the two halves of the tilted sum.  r=m-|i|.
def cert(s,m):
    p=F(s); q=p/3;w=1-p;z=(1-4*q)**(-2)
    assert 1<z<3 and m>=1
    theta=piU/(2*m+2)
    lam=2*q+2*root(w*q)[0]*(1-theta*theta/2)
    gap=z*lam-1
    assert gap>0
    # V finite with probability alpha; use only exactly one finite incoming
    # from each of the two independent checks. Equation (41) bounds costs.
    alpha=gap*z/(18*(z-1)*(1+gap))
    assert 0<alpha<1
    z_eff=(3-z)/2+3*(z-1)/2*(1-alpha)**2
    margin=z_eff**2*lam-z
    assert margin>0
    # A_m <= 2 theta (w/q)^(m/2) / (1-sqrt(q/w))^2
    r=root(q/w)[1]
    den=4*theta*theta*(w/q)**m/(1-r)**4
    L=margin*alpha**2*(m+1)/den
    return L
def select(s):
    p=float(s);q=p/3;w=1-p;z=(1-4*q)**(-2)
    critical=pi/(2*acos((1/z-2*q)/(2*sqrt(w*q))))
    best=(-1e10,None)
    for m in range(max(1,int(critical)-1),int(critical)+18):
        theta=pi/(2*m+2)
        lam=2*q+2*sqrt(w*q)*(1-theta**2/2)
        gap=z*lam-1
        if gap<=0: continue
        a=gap*z/(18*(z-1)*(1+gap))
        c=(3-z)/2+3*(z-1)/2*(1-a)**2
        val=log((c*c*lam-z)*a*a*(m+1)/(4*theta**2/(1-sqrt(q/w))**4))-m*log(w/q)
        best=max(best,(val,m))
    return best[1]
def lower_decimal(L):
    k=len(str(L.denominator))-len(str(L.numerator))+5
    v=L*10**k
    j=v.numerator//v.denominator
    assert F(j,10**k)<L
    return f"{j}e-{k}"
samples=['0.183842','0.18385','0.1839','0.184','0.185','0.186','0.187','0.188','0.189','0.1892896249','0.19']
if __name__=="__main__":
    print("p  m  certified lower bound on Q-H, bit/use")
    for p in samples:
        m=select(p); print(p,m,lower_decimal(cert(p,m)))

