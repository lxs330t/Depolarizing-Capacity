"""Pointwise rational certificates for the analytic four-flag weak-noise curve."""
import json
import math
from fractions import Fraction as F

from certify import entropy_dist, entropy_term, outward


A = F(21,17)


def square_root(x, bits=200):
    scale = 2**bits
    i = math.isqrt(scale*scale*x.numerator//x.denominator)
    return F(i,scale), F(i+1,scale)


def parameter(t):
    denom = 1+6*t+3*A*A*t*t
    p_flag = 3*(t+A*A*t*t)/denom
    l, u = square_root(1+3*t)
    lo = 2*A/3+(1-A/3)/u
    hi = 2*A/3+(1-A/3)/l
    return p_flag, (p_flag-3*t*t*hi*hi/denom,p_flag-3*t*t*lo*lo/denom)


def point(p):
    start, stop = F(0), F(1,32)
    assert p < parameter(stop)[1][0]
    for _ in range(145):
        t = (start+stop)/2
        _, (lo,hi) = parameter(t)
        if hi <= p:
            start = t
        elif lo >= p:
            stop = t
        else:
            break
    t = start
    p_flag, err = parameter(t)
    assert err[1] <= p and p-err[0] < F(1, 2**135)
    denom = 1+6*t+3*A*A*t*t
    q = (A*t)**2/denom
    l, u = square_root((1-A*t)**2+12*t)
    zlo = (2*(3-A)*t/(1+A*t+u))**2/denom
    zhi = (2*(3-A)*t/(1+A*t+l))**2/denom
    blo,bhi=1-2*q-zhi,1-2*q-zlo
    assert 0 < zlo <= zhi < F(1,4) and F(1,2) < blo <= bhi < 1
    # x log(1/x) increases for x<1/4 and decreases for x>1/2.
    upper_entropy=sum((entropy_term(blo)[1],entropy_term(zhi)[1],2*entropy_term(q)[1]))
    upper=1+upper_entropy-entropy_dist([1-p_flag]+[p_flag/3]*3)[0]
    hl,hu=entropy_dist([1-p]+[p/3]*3)
    lower=1-hu
    return {'capacity_interval':outward((lower,upper),20),
            'gap_above_hashing_upper':outward((upper-lower,upper-lower),22)[1],
            'upper_error_distance':outward((0,p-err[0]),46)[1]}


if __name__=='__main__':
    points={str(p):point(p) for p in [F(1,100),F(1,1000),F(1,10**4),
                                      F(1,10**5),F(1,10**6),F(1,10**9)]}
    print(json.dumps(points,indent=2))
