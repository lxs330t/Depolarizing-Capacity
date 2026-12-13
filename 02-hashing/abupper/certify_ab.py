"""Outward rational endpoint certificates for AB_CN.md. Python 3.9+, stdlib."""
from fractions import Fraction as F
from math import isqrt
from decimal import Decimal, getcontext
getcontext().prec = 25
D = 10**62

def fmt(x):
    return str(Decimal(x.numerator) / Decimal(x.denominator))

def root3(n):
    a,b = 0,1
    while b**3 <= n:
        b *= 2
    while b-a>1:
        c=(a+b)//2
        if c**3 <=n:
            a=c
        else:
            b=c
    return a

def root(x,k):
    n=x.numerator * D**k // x.denominator
    u = (isqrt if k==2 else root3)(n)
    assert u**k <= n < (u+1)**k
    return F(u,D), F(u+1,D)

def lnsmall(x):
    assert 1 <= x <= 2
    z=(x-1)/(x+1)
    # 80 terms of 2*atanh(z), positive tail strictly below 2*(1/3)^161/(1-1/9)
    lo=hi=0
    t=z; z2=z*z
    for j in range(80):
        term=2*t/(2*j+1)
        v=term.numerator*D // term.denominator
        lo += v; hi += v+1
        t *= z2
    assert 2*F(1,3)**161/(1-F(1,9)) < F(1,D)
    return F(lo,D), F(hi+1,D)

LN2=lnsmall(F(2))
def ln(x):
    assert x>0
    if x < 1:
        l,h=ln(1/x)
        return -h,-l
    k=0
    while x > 2:
        k+=1
        x/=2
    l,h=lnsmall(x)
    return l+k*LN2[0],h+k*LN2[1]

def gaps(p):
    q=p/3
    a,b=1-2*q,2*q
    sq=root((1-p)*q,2)
    nu=[2*s+2*q for s in sq]
    a23,b23=root(a*a,3),root(b*b,3)
    la,lb=ln(2*a),ln(2*b)
    v=[ln(1+2*s/a)[j] for j,s in enumerate(sq)]
    A=[2-(1+3*nu[j])*(a23[j]+b23[j])**3 for j in (1,0)]
    B=[a*(la[j]-v[1-j])+b*(lb[j]-LN2[1-j]) for j in (0,1)]
    return A,B

def main():
    for j,box in enumerate([('0.0315832758935583','0.0315832758935585'),
                            ('0.1351577437378116','0.1351577437378118')]):
        for k,s in enumerate(box):
            a,b=gaps(F(s))[j]
            assert a<=b and (a>0 if k==0 else b<0)
            print('AB'[j],s,fmt(a),fmt(b))
    for s in ['0.025','0.0315','0.10','0.13','0.135']:
        print(s,'lower gaps A, B',*(fmt(g[0]) for g in gaps(F(s))))
    print('AB: OK')
if __name__ == '__main__':
    main()
