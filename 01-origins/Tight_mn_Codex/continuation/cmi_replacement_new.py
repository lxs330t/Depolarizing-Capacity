"""Outward checks for the binary-support CMI on real singlet and parity inputs."""
from fractions import Fraction
from math import comb
import json
from four_site import outward
from subset_entropy import log2_ticks, SCALE
from singlet_bob import spin_numerators


def multiplicity(n, twice_spin):
    if twice_spin < 0 or twice_spin > n or (n-twice_spin) % 2:
        return 0
    r = (n-twice_spin)//2
    return comb(n,r) - (comb(n,r-1) if r else 0)


def spin_subset(n, ell):
    """Relative entropy of the ell-site marginal of the uniform total singlet."""
    d = multiplicity(n, 0)
    low = high = total = 0
    for j2 in range(ell%2, min(ell,n-ell)+1, 2):
        b = multiplicity(n-ell, j2)
        mass = multiplicity(ell,j2)*b
        x,y = log2_ticks(Fraction((1<<ell)*b, d*(j2+1)))
        low += mass*x
        high += mass*y
        total += mass
    assert total == d
    return Fraction(low,SCALE*d),Fraction(high,SCALE*d)


def erase_deficit(n):
    lo = hi = 0
    for ell in range(n+1):
        a,b = spin_subset(n,ell)
        weight = comb(n,ell)*2**ell*13**(n-ell)
        lo += weight*a
        hi += weight*b
    return lo/15**n, hi/15**n


def clone_lower(n):
    # nu>0.413076. Add actual depolarization to the physical environment clone.
    gamma = Fraction(413076,10**6)
    assert (gamma-Fraction(1,15))**2 < Fraction(12,100)
    f = (1-gamma**2)/4
    b,bd = spin_numerators(n, f.numerator, f.denominator-2*f.numerator)
    u,ud = spin_numerators(n,1,2)
    return sum(x*log2_ticks(Fraction(x*ud,y*bd))[0] for x,y in zip(b,u))/(Fraction(SCALE)*bd)


def reference(n):
    lo,hi=erase_deficit(n)
    l=clone_lower(n)
    assert l>hi
    return dict(n=n, subset_deficit_bits=outward((lo,hi)),
                true_environment_deficit_lower_bits=outward(l)[0],
                true_binary_CMI_lower_bits=outward(l-hi)[0])


def single_deficit(bias):
    lo=hi=0
    for x in [1+bias,1-bias]:
        a,b=log2_ticks(x)
        lo+=x*a
        hi+=x*b
    return lo/(2*SCALE),hi/(2*SCALE)


def parity(n):
    lam=Fraction(2,15)
    eta=Fraction(13,15)
    a,b=Fraction(3,5),Fraction(4,5)
    d=single_deficit(a)[0]
    # Exact equal-weight pairs along the full Pauli at all even lengths.
    de=d*comb(n,n//2)*Fraction(3,100)**(n//2)
    phi=lam**n+lam**(n-1)*(1-lam)*single_deficit(b)[1]
    # ln(1+x)<=x (x>=0) and d(r)>=r²/(2ln2).
    nu=Fraction(414,1000)
    assert (nu-Fraction(1,15))**2 > Fraction(12,100)
    upper_ratio=2*(a*a*nu**n+b*b*nu**(n-1))/(a*a*eta**(2*n)+b*b*eta**(2*n-2))
    assert de>phi and upper_ratio<1
    return dict(n=n,true_CMI_over_true_environment_deficit_lower=outward(1-phi/de)[0],
                real_environment_over_Bob_deficit_upper=outward(upper_ratio)[1])


if __name__=='__main__':
    print(json.dumps(dict(singlet=[reference(n) for n in (4,16,32,64,128)],
                          binary_history=[parity(n) for n in (8,16,32,64)]),indent=2))
