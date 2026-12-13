"""Rational enclosures for the no-go thresholds in obstruction_CN.md.
Uses only the Python standard library. Decimal is for display only.
"""
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import isqrt

getcontext().prec = 24
D = 10**50


def decimal(x):
    return str(Decimal(x.numerator) / Decimal(x.denominator))


def iroot(x, k):
    n = x.numerator*D**k // x.denominator
    if k == 2:
        a = isqrt(n)
    else:
        a, b = 0, max(1, D)
        while b**k <= n:
            b *= 2
        while b-a > 1:
            m = (a+b)//2
            if m**k <= n:
                a = m
            else:
                b = m
    assert a**k <= n < (a+1)**k
    return F(a, D), F(a+1, D)


def log_small(x):
    # 2 atanh(z), with 0 <= z <= 1/3. Use downward integer quantization.
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    y, t = z*z, z
    v = 0
    for j in range(61):
        v += (2*t.numerator*D)//(t.denominator*(2*j+1))
        t *= y
    assert 2*F(1, 3)**123/(1-F(1, 9)) < F(1,D)
    return F(v,D), F(v+62,D)


L2 = log_small(F(2))


def log(x):
    x = F(x)
    assert x > 0
    if x < 1:
        a,b = log(1/x)
        return -b,-a
    k = 0
    while x > 2:
        x /= 2
        k += 1
    a,b = log_small(x)
    return a+k*L2[0], b+k*L2[1]


def log2(x):
    a,b = log(x)
    candidates = [t/u for t in (a,b) for u in L2]
    return min(candidates), max(candidates)


def entropy(t):
    a,b = log2(t/3), log2(1-t)
    return tuple(-t*a[i]-(1-t)*b[i] for i in (1,0))


def kl(t,p):
    a,b = log2(t/p), log2((1-t)/(1-p))
    return tuple(t*a[i]+(1-t)*b[i] for i in (0,1))


def gaps(p):
    q = p/3
    nu = [2*q+2*s for s in iroot((1-p)*q,2)]
    a23, b23 = iroot((1-2*q)**2,3), iroot((2*q)**2,3)
    def harmonic(scale):
        return [(1+scale*nu[i])*(a23[i]+b23[i])**3-2 for i in (0,1)]
    A = [log2((1+3*nu[i])/2)[i] for i in (0,1)]
    a0 = [F('0.18928962491523176260'), F('0.18928962491523176261')]
    assert entropy(a0[0])[1] < 1 < entropy(a0[1])[0]
    u,v = log(2*(1-p)),log((1-p)/q)
    ap = [u[i]/v[1-i] for i in (0,1)]
    assert p < ap[0] <= ap[1] < a0[0]
    def condition(alpha,factor):
        return [A[i]-factor*kl(alpha[1-i],p)[1-i] for i in (0,1)]
    hp = entropy(p)
    return {3:harmonic(3), 5:harmonic(1), 7:condition(a0,2),
            8:condition(ap,4), 9:condition(a0,4), 11:[A[i]+hp[i]-1 for i in (0,1)]}


def main():
    if not __debug__:
        raise ValueError('Assertions must be enabled.')
    for i,s in [(3,'0.0315832758935584'), (5,'0.1027175934063754'),
                (7,'0.0921483601458669'), (8,'0.1000710389755572'),
                (9,'0.1046843600994532'), (11,'0.1247366333140069')]:
        for sign in (-1,1):
            p = F(s)+sign*F(2,10**16)
            a,b = gaps(p)[i]
            assert a<=b and (b<0 if sign<0 else a>0), (i,s,decimal(a),decimal(b))
            print(i, decimal(p), decimal(a), decimal(b))
    for i, (a,b) in gaps(F('0.1')).items():
        print('gap at p=0.10', i, decimal(a), decimal(b))
    print('Certified all brackets.')


if __name__=='__main__':
    main()
