"""Prove strict single- and double-A4 coherent-information optimality at p=1/10."""
from functools import lru_cache
from fractions import Fraction as F
from math import isqrt
from certify import four_spin_dictionary, log_int, outward
from sector_rank import main as check_metric
import json


@lru_cache(None)
def ln(q):
    a, b = log_int(q.numerator)
    c, d = log_int(q.denominator)
    return a-d, b-c


@lru_cache(None)
def nat_deficit_lower(w):
    # Lower F_4(w) by monotonicity in the radial parameter.
    t = F(isqrt((w.numerator << 96)//(3*w.denominator)), 1 << 48)
    x, y = 1+3*t, 1-t
    return (x*ln(x)[0]+3*y*ln(y)[0])/4


def main():
    check_metric()
    v, a, b, _ = four_spin_dictionary(F(1,10))
    p0 = sum(v)
    er, ey = (1-2*(p0-v[0]-v[i])/p0 for i in (1,2))
    s = b/a
    tr = 3*b*b*((1+s)*ln(1+s)[0]-s)/(2*a*s*s)
    f, fy = F('0.348384'), F('0.197128')
    cr = p0*(1-p0)*er**2/2+tr
    cy = p0*(1-p0)*ey**2/2
    assert cy > fy-f*f and er>=ey
    # Single logical qubit, in natural units.
    single = min(p0*er**2/2 + tr - f, p0*ey**2/2-fy)
    assert single > F('0.02')
    # For W<=cut, the second derivative of x ln x gives a common line.
    cut = F(1,1024)
    max_eigen_shift = F(1,16)
    assert 3*cut<max_eigen_shift**2
    small = min(p0*p0*w/(2*(1+max_eigen_shift))+pay-penalty for w,pay,penalty in
                [(ey**4,0,f*f),(er**2,cr,f)])
    assert small>0
    # Two coordinates: total nonidentity Pauli length W, and fraction z
    # in the single-body XZ directions. Each rectangle has rigorous bounds.
    best = min(single,small)
    cells = 0
    intervals = []
    left = cut
    while left<3:
        right = min(2*left,F(3))
        intervals.append((left,right,F(0),F(1)))
        left = right
    while intervals:
        left,right,lo,hi = intervals.pop()
        slope_lo = ey**4+(er**2-ey**4)*lo
        penalty_hi = f*f+(f-f*f)*hi
        bound = p0*p0*nat_deficit_lower(left*slope_lo)/right+cr*lo-ln(1+left*penalty_hi)[1]/left
        if bound >= F(1,500):
            best=min(best,bound)
            cells+=1
            continue
        if (right-left)/left >= hi-lo:
            mid=(left+right)/2
            intervals.extend(((left,mid,lo,hi),(mid,right,lo,hi)))
        else:
            mid=(hi+lo)/2
            intervals.extend(((left,right,lo,mid),(left,right,mid,hi)))
    assert best > F(1,1000)
    return dict(p='1/10', rectangular_cells=cells, natural_unit_single_margin_lower=outward((single,single),10)[0],
                natural_unit_uniform_gap_per_squared_Pauli_norm_lower=outward((best,best),10)[0],
                maximizing_states=['I_2/2','I_4/4'], all_mixed_inputs=True)


if __name__ == '__main__':
    print(json.dumps(main(),indent=2))
