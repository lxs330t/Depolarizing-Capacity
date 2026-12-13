"""Exact algebra for representative rational filters. Python 3.9+, no imports outside stdlib."""
from math import comb,prod
from fractions import Fraction as Q

def poly(x,m):
    # for odd m, sin(m arcsin x)/(m x)
    return sum((-1)**j*comb(m,2*j+1)*x**(2*j)*(1-x*x)**((m-1)//2-j)
            for j in range((m+1)//2))/m

def phi(x,m):
    return (1-x*x)**m*poly(x,m)**2

def coefficients(m):
    assert m%2==1
    poles=sorted(z*(Q(1,4)+Q(i,8*m)) for i in range(1,2*m+1) for z in [1,-1])
    a=[(1+z)/(1-z) for z in poles]
    c=[2*phi(1/z,m)/(1-1/z)/(1-z)/prod(1-y/z for y in poles if z!=y) for z in poles]
    return poles,a,c

def check(m):
    poles,a,c=coefficients(m)
    assert min(a)>=Q(1,3) and max(a)<=3
    # After a common denominator each side has degree at most 4m.
    # Equality at 4m+1 distinct points proves the rational identity.
    for j in range(-2*m,2*m+1):
        x=Q(j,2*m)
        s=(1+x)/2
        g=phi(x,m)/prod(1-z*x for z in poles)
        r=sum(v*(1-s)/((1-s)*u+s) for u,v in zip(a,c))
        assert r==g
        assert 0<=g<=1
        if x: assert g*(m*x)**2<=1
    a=sum(map(abs,c))
    print("m=%d, d=%d, sum|c| < 2^%d, exact partial fractions passed." %
          (m,4*m,1+a.numerator.bit_length()-a.denominator.bit_length()))

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Assertions required")
    assert Q(28,3)*Q(9,512)*400-Q(8,3)*5>1
    assert (1+Q(1,3))*Q(4,3)**4<5
    assert 19200*12<Q(9,2)*Q(27,10)**16
    for m in (3,7,13,29,41): check(m)

