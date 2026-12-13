"""Standalone certificates for the physical Pauli Gram and its entropy comparison."""
import json
import math
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path


def ln(q):
    """Outward rational endpoints, with Decimal.ln rounded to nearest."""
    q = F(q)
    with localcontext() as ctx:
        ctx.prec = 60
        def log_integer(n):
            if n == 1:
                return F(0), F(0)
            a = Decimal(n).ln()
            return F(a.next_minus()), F(a.next_plus())
        a, b = log_integer(q.numerator), log_integer(q.denominator)
        return a[0]-b[1], a[1]-b[0]


def outward(x, n=14):
    def fmt(a):
        k = abs(a)
        return ('-' if a < 0 else '') + f'{k//10**n}.{k%10**n:0{n}d}'
    lo, hi = x if isinstance(x, tuple) else (x, x)
    return fmt(math.floor(lo*10**n)), fmt(math.ceil(hi*10**n))


def beta(j, p):
    # The letters 0,P differ under the Pauli shift. The two remaining letters
    # have equal masses and contribute multiplicity 2 at each such position.
    a, b = 1-p, p/3
    low = high = F(0)
    for i in range(j+1):
        for h in range(j-i+1):
            g = j-i-h
            multiplicity = math.comb(j, i)*math.comb(j-i, h)*2**g
            u, v = a**i*b**(j-i), a**h*b**(j-h)
            if u == v:
                l, r = u, u
            else:
                u, v = max(u,v), min(u,v)
                l, r = (x*u*v/(u-v) for x in ln(u/v))
            low += multiplicity*l
            high += multiplicity*r
    return low, high


def spectrum_lower(d, t):
    x = (1+(d-1)*t)/d
    deficit = x*ln(d*x)[0]
    if x < 1:
        deficit += (1-x)*ln(1-t)[0]
    return deficit


def exp_minus_one_minus_linear(x, slope):
    # All unretained terms are positive.
    assert x >= 0 and slope < 1
    term = x
    total = (1-slope)*term
    for j in range(2, 10):
        term *= x/j
        total += term
    return total


def spectral_cells(d, a, s):
    # Below cut, D >= W / [2 (1+(d-1) cut)] follows from f''(x)=1/x.
    cut = F(1, 4*d)
    tiny = (1-2*s)/(2*(1+(d-1)*cut))-a
    assert tiny > 0
    todo = [(cut, F(1))]
    count = 0
    lower = tiny
    length = F(0)
    while todo:
        lo, hi = todo.pop()
        val = exp_minus_one_minus_linear(spectrum_lower(d,lo), 2*s)
        margin = val/((d-1)*hi**2)-a
        if margin > F(1,1000):
            length += hi-lo
            count += 1
            lower = min(lower, margin)
        else:
            assert hi-lo > F(1,10**9), "scalar comparison failed"
            mid = (lo+hi)/2
            todo.extend(((lo,mid),(mid,hi)))
    assert length+cut == 1
    return dict(dimension=d, scalar_cells=count, low_regime_end=str(cut),
                strict_surplus_per_W_lower=outward(lower)[0])


def single_bit_deficit(r):
    return sum((1+s*r)/2*ln(1+s*r)[1] for s in (-1, 1))


def flagged_flat():
    m = 512
    # The 2-qubit tag and the m length-four blocks are all original input sites.
    # In each data block tag 00 enforces Z1=+1, all other tags enforce ZZZZ=+1.
    eta = F(13,15)
    eps = F(1,4)
    db_upper = m*(eps*single_bit_deficit(eta)+(1-eps)*single_bit_deficit(eta**4))+ln(4)[1]
    # For even j, beta_j >= (2 sqrt(.03))^j/(j+1). Replace 2 sqrt(.03) by 1/3.
    c = F(1,3)
    assert c*c < F(12,100)
    # 1+V >= eps^2/(m+1) * sum_{j even} binom(m,j) c^j.
    gram_lower = ln(eps**2*((1+c)**m+(1-c)**m)/(2*(m+1)))[0]
    assert gram_lower > db_upper
    return dict(segments=m, physical_sites=2+4*m, flat_rank_log2=2+3*m,
                bob_deficit_nats_upper=outward(db_upper)[1],
                log_bkm_nats_lower=outward(gram_lower)[0],
                divergent_surplus_per_segment_nats_lower=outward(
                    ln(1+c)[0]-eps*single_bit_deficit(eta)-(1-eps)*single_bit_deficit(eta**4))[0])


def main():
    p = F(1,10)
    eta = 1-4*p/3
    a, s = F(19416,10**5), F(19839,10**5)
    q = {j: tuple(v/eta**(2*j) for v in beta(j,p)) for j in range(1,5)}
    assert q[1][1] < a+s and max(q[j][1] for j in (2,3,4)) < a
    out = dict(bkm_ratios={str(j): outward(v) for j,v in q.items()},
               full_four=spectral_cells(16,a,s), flagged_flat=flagged_flat())
    body = json.dumps(out,ensure_ascii=False,indent=2)+'\n'
    Path(__file__).with_suffix('.json').write_text(body)
    print(body, end='')


if __name__ == '__main__':
    main()
