"""Certified propagation of project bounds. Python 3.9+, no external packages.
All operations outside log are rational. Decimal.ln is correctly rounded.
Input: decimal or fraction. Output: rigorous outer bounds conditional on the cited lemmas.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import lru_cache
import sys
from math import isqrt

@lru_cache(None)
def ln_int(n):
    if n == 1:
        return F(0), F(0)
    with localcontext() as ctx:
        ctx.prec = 80
        y = Decimal(n).ln()
        return F(y.next_minus()), F(y.next_plus())

def log2(x):
    a,b = ln_int(x.numerator)
    c,d = ln_int(x.denominator)
    e,f = ln_int(2)
    vals = [(a-d)/e,(a-d)/f,(b-c)/e,(b-c)/f]
    return min(vals),max(vals)

@lru_cache(None)
def hashing(p):
    lo = hi = F(1)
    for t,m in [(1-p,1),(p/3,3)]:
        if t:
            a,b = log2(t)
            lo += m*t*a
            hi += m*t*b
    return lo,hi

LEFT = F('0.0315832758935583')
PILOT = F('0.10')
BONUS = [('0.183842','7.7071e-899'),('0.18385','1.01420e-168'),
         ('0.1839','6.2286e-71'),('0.184','5.49622e-47'),
         ('0.185','1.7622e-22'),('0.186','2.9117e-18'),
         ('0.187','4.7086e-16'),('0.188','1.01542e-14'),
         ('0.189','8.1084e-14'),('0.1892896249','1.24925e-13')]

def bounds(p):
    p = F(p)
    if not 0 <= p <= F(1,4):
        raise ValueError("Require 0 <= p <= 1/4")
    h,g = hashing(p)
    if p <= LEFT:
        return h,g
    lower,upper = max(F(0),h), min(F(1),hashing(LEFT)[1])
    for x,y in BONUS:
        # R(p) >= H(max(p,x)) + delta(x)
        lower = max(lower, hashing(max(p,F(x)))[0]+F(y))
    upper = min(upper,F('0.372718934084078')+(g-hashing(PILOT)[0] if p < PILOT else 0))
    upper = min(upper,g-hashing(F(1,4))[0])
    if p <= F(1,8):
        upper = min(upper,g+(10*p)**11/480)
    if p <= PILOT:
        upper = min(upper,g+F(1461,10**7)/ln_int(2)[0])
    if p >= F(1,8):
        upper = min(upper,F(14,25)*(1-4*p))
    eps = F(1,4)-p
    if 0 < eps <= F(1,512**2):
        # exp(-x) <= 1/sum_{j=0}^256 floor(10^12*x)^j / (10^(12*j)*j!)
        inv = 1/(1024**2*eps)
        t = F(isqrt((10**24*inv)//1),10**12)
        term = total = F(1)
        for j in range(1,257):
            term *= t/j
            total += term
        upper = min(upper,48000*eps/total)
    if p == F(1,4):
        return F(0),F(0)
    if lower > upper:
        raise ArithmeticError('inconsistent certificates')
    return lower,upper

def format_bound(x,up):
    scale = 10**18
    a = -((-x*scale)//1) if up else (x*scale)//1
    return f"{a//scale}.{a%scale:018d}"

if __name__ == "__main__":
    assert bounds(0)==(1,1) and bounds("1/4")==(0,0)
    assert bounds("0.2499999999")[1] < F("2e-48")
    assert bounds(PILOT)[1]<=F("0.372718934084078")
    assert bounds("0.18928962491524")[0] > 0
    for s in sys.argv[1:] or ['0','0.03','0.1','0.184','0.18928962491524','0.24','0.25']:
        a,b = bounds(s)
        print(s,format_bound(a,False),format_bound(b,True))

