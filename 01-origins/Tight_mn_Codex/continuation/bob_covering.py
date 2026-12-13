"""A finite flat physical code illustrating the distinction between trace and collision estimates."""
from fractions import Fraction as F
from decimal import Decimal, localcontext, ROUND_CEILING, ROUND_FLOOR
from random import Random
import json

def row_weights(m, r):
    rng = Random(20261121)
    words = [0]
    rows = []
    for i in range(r):
        a = rng.getrandbits(m)
        if a in words:
            raise ValueError("dependent row, change example")
        rows.append(a)
        words += [a ^ x for x in words]
    counts = {}
    for x in words[1:]:
        w = bin(x).count("1")
        counts[w] = counts.get(w, 0) + 1
    return rows, counts

def rounded(x, upward):
    with localcontext() as ctx:
        ctx.prec=60
        ctx.rounding = ROUND_CEILING if upward else ROUND_FLOOR
        return str((Decimal(x.numerator) / Decimal(x.denominator)).quantize(Decimal('1e-19')))

def main():
    m, r, d = 192, 16, 6
    eta = F(13, 15)
    rows, counts = row_weights(m,r)
    v = sum(num * eta**(2*w) for w,num in counts.items())
    # Upper square root by exact integer square comparison.
    from math import isqrt
    scale = 10**30
    up = F(isqrt(v.numerator * scale**2 // v.denominator) + 1, scale)
    assert up**2 >= v
    gamma = F(1,2**d)
    collision = gamma**2*(1+eta**2)**(d+r)
    assert 8*F(197,225)**16 < 1
    assert 4**1000 > 3**1000 * 2**415
    asymptotic_lower=(F(3,16)*F(415,1000)-F(2,128))/F(129,128)-F(15,2048)
    assert asymptotic_lower > F(54,1000)
    return dict(masked_log_BKM_false_surplus_per_site_lower=rounded(asymptotic_lower,False),p="1/10", data_qubits=m, parity_checks=r, tag_qubits=d,
                code_dimension_log2=m-r+d, parity_rows_hex=[hex(i) for i in rows],
                bulk_chi_square_upper=rounded(v, True),
                Bob_half_trace_upper=rounded(gamma+up/2,True),
                Bob_collision_factor_lower=rounded(collision,False))
if __name__=="__main__":
    print(json.dumps(main(), indent=2))
