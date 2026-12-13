"""Certified four-spin-pair upper bound retaining Bob's real trine flags."""
from fractions import Fraction as F
from pathlib import Path
import json

from certify import entropy_dist, four_spin_dictionary, log2_positive, log_int, outward, sqrt_bounds


def main():
    cert = json.loads((Path(__file__).parent / 'certificates.json').read_text())
    v, a, b, _ = four_spin_dictionary(F(1, 10))
    p0 = sum(v)
    eta = min(1 - 2*(p0-v[0]-v[i])/p0 for i in (1,2,3))
    u = 1-(v[0]/p0)**2
    ln2lo, ln2hi = log_int(2)
    s = b/a
    # d_* = ( (1+s)*ln(1+s)-s ) / s^2 .
    lower_natural_log = log2_positive(1+s)[0]*ln2lo
    trig = 3*b*b*((1+s)*lower_natural_log-s)/(2*a*s*s*ln2hi)
    tr = F('0.07113322')
    assert trig > tr
    p_retention = p0*(1-p0)*eta*eta/(2*ln2hi)
    base = p0*p0*(1-entropy_dist((u,1-u))[1])
    f0, fy = F(348384,10**6), F(197128,10**6)
    d = sqrt_bounds(a*a-b*b, bits=64)[1]
    for i in (1,2,3):
        f = sum(sqrt_bounds(v[j]*v[j^i],bits=64)[1] for j in range(4))
        f += 3*d if i==2 else 3*(a+d)/2
        f += 1-3*a-p0
        assert f < (fy if i==2 else f0)
    assert (f0-fy)/((1+f0)*ln2hi) > tr
    assert (f0-f0*f0)/((1+f0)*ln2hi) > p_retention + tr
    ref = F(cert['single_pi_at_one_tenth'][1])
    bound = 1+2*ref+2*(log2_positive(1+f0)[1]-base-p_retention-tr)
    assert bound < F('0.587237')
    ic = (1+bound)/2
    slack = 1+F(cert['single_pi_at_one_tenth'][0])-ic
    h = 17
    grid = 32/(h*h*ln2lo)
    assert slack > grid
    def fmt(x, j): return outward((x,x),14)[j]
    return dict(p='1/10', double_rank2_t_upper=fmt(bound,1),
                double_rank2_Ic_upper=fmt(ic,1),
                two_original_competitors_slack_lower=fmt(slack,0),
                trine_sigma_squared_coefficient_lower=fmt(trig,0),
                grid_parameter=h, grid_number_odds=2*h-1,
                grid_slack_lower=fmt(slack-grid,0))


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
