"""Certified one-bit reciprocal comparison using rational Bernstein coefficients."""
from fractions import Fraction as R
from math import comb, isqrt

def add(*polys):
    z = [R(0)] * max(map(len, polys))
    for f in polys:
        for i, c in enumerate(f):
            z[i] += c
    return z

def mul(*polys):
    z = [R(1)]
    for f in polys:
        r = [R(0)] * (len(z)+len(f)-1)
        for i, c in enumerate(z):
            for j, d in enumerate(f):
                r[i+j] += c*d
        z = r
    return z

def positive(f):
    """Prove positivity on [-1,1] via Bernstein bisection on [0,1] twice."""
    n = len(f)-1
    count = depth = 0
    halves = []
    for sign in [-1,1]:
        halves.append(([sum(f[i]*sign**i*R(comb(j,i),comb(n,i))
                            for i in range(j+1)) for j in range(n+1)], 0))
    while halves:
        z, h = halves.pop()
        if min(z)>0:
            count += 1
            depth = max(h, depth)
            continue
        assert z[0]>0 and z[-1]>0 and h<200
        a,b = [],[]
        while z:
            a.append(z[0])
            b.append(z[-1])
            z = [(l+r)/2 for l,r in zip(z,z[1:])]
        halves.extend([(a,h+1),(b[::-1],h+1)])
    return count, depth

def prove(p, d):
    p = R(p)
    q = p/3
    e = 1-4*q
    r = q*(1-p)
    den = 10**40
    sq = R(isqrt(r.numerator*den**2//r.denominator)+1, den)
    assert sq**2>=r
    C = e**2/(2*d*(sq+q))
    assert C>1
    h = (1+e)/2
    Bp,Bm = [1,2,C],[1,-2,C]
    A2 = mul([1,e],[1,e])
    D = mul(Bp,Bm)
    L = add(D,mul([-h**2],A2,Bm),mul([-(1-h)**2],A2,Bp))
    F = add(mul(L,L),mul([-4*h**2*(1-h)**2],A2,A2,D))
    assert F[0]==0 and F[1]==0
    print('p',p,'d',d,'L',positive(L),'F/t^2',positive(F[2:]))

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Do not disable assertions')
    prove('0.031403589819366',3)
    prove('0.050947953437102',2)
    prove('0.102331047900515',1)
