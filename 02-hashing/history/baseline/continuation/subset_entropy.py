"""Independent finite calculation for the 12-qubit Pauli code in subset_entropy.md."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import factorial, floor, ceil, isqrt
from functools import lru_cache
import json
from four_site import ln, outward

SCALE = 10**18
LOG2 = ln(2)


@lru_cache(None)
def log2_ticks(q):
    """Rigorous absolute-error enclosure on a common integer grid."""
    lo, hi = ln(q)
    values = [x/y for x in (lo, hi) for y in LOG2]
    return floor(SCALE * min(values)), ceil(SCALE * max(values))


def constants(p):
    eta = 1-4*p/3
    low, high = ln(1-eta)
    bob = (eta+(1-eta)*low, eta+(1-eta)*high)
    v = p*(1-p)/3
    root = isqrt(v.numerator*SCALE**2//v.denominator)
    nu = (2*F(root,SCALE)+2*p/3, 2*F(root+1,SCALE)+2*p/3)
    eve = (ln(1+3*nu[0])[0]/(2*LOG2[1]), ln(1+3*nu[1])[1]/(2*LOG2[0]))
    return bob, eve


def expected_log(weighted, total):
    assert sum(weighted.values()) == total
    lower = upper = 0
    for q, weight in weighted.items():
        lo, hi = log2_ticks(q)
        lower += weight*lo
        upper += weight*hi
    return F(lower, SCALE*total), F(upper, SCALE*total)


def four_counts():
    return [(row, factorial(4)//prod_factorials(row))
            for row in product(range(5), repeat=4) if sum(row) == 4]


def prod_factorials(row):
    result = 1
    for n in row:
        result *= factorial(n)
    return result


def coset_deficit():
    weights = Counter()
    powers = [27**i for i in range(13)]
    counts = four_counts()
    for (x, mx), (y, my), (z, mz) in product(counts, repeat=3):
        base = powers[x[0]+y[0]+z[0]]
        coset = sum(powers[x[a]+y[b]+z[a^b]] for a,b in product(range(4), repeat=2))
        weights[F(coset, base)] += mx*my*mz*base
    return expected_log(weights, 30**12)


def fourier_syndrome(eta):
    weights = Counter()
    for y in range(16):
        probability16 = sum((-1)**bin(y & (4*a+b)).count("1") *
                            eta**(4*sum(c != 0 for c in (a,b,a^b)))
                            for a,b in product(range(4), repeat=2))
        weights[probability16] += probability16/16
    assert sum(weights.values()) == 1
    return expected_log(weights, 1)


def random_subset(s):
    return 6*s**8-2*s**12


def main():
    p = F(1,10)
    bob, eve = constants(p)
    bob103,eve103 = constants(F(103,1000))
    assert bob103[0] > eve103[1]
    db, de = fourier_syndrome(1-4*p/3), coset_deficit()
    fb = tuple(map(random_subset,bob))
    fe = tuple(map(random_subset,eve))
    assert 0 < de[0] <= de[1] < fe[0] < fe[1] < fb[0] < fb[1] < db[0]
    gain = (db[0]-de[1],db[1]-de[0])
    signed = (4-2*gain[1],4-2*gain[0])
    values = dict(s_b=bob,s_e=eve,s_b_at_103=bob103,s_e_at_103=eve103,
                  actual_bob_deficit=db, actual_environment_deficit=de,
                  bob_random_subset=fb,environment_random_subset=fe,
                  replacement_gain=gain, signed_split=signed)
    print(json.dumps({k:outward(v,14) for k,v in values.items()},indent=2))


if __name__ == "__main__":
    main()
