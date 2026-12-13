"""Rational enclosures for the rank-three exclusion in A4 x A4."""
from fractions import Fraction as F
import json
from pathlib import Path

from certify import four_spin_dictionary, log2_positive, log_int, outward, sqrt_bounds


def upper_sqrt(x):
    return sqrt_bounds(x, bits=75)[1]


def main():
    cert = json.loads((Path(__file__).parent / "certificates.json").read_text())
    v, alpha, beta, constant = four_spin_dictionary(F(1, 10))
    p0 = sum(v)
    attenuation = []
    transverse = upper_sqrt(alpha**2 - beta**2)
    for i in (1, 2, 3):
        zero = sum(upper_sqrt(v[j]*v[j ^ i]) for j in range(4))
        trine = 3*transverse if i == 2 else 3*(alpha + transverse)/2
        attenuation.append(zero + trine + constant)
    f = F(348384, 10**6)
    assert max(attenuation) < f
    eta = min(1-2*(p0-v[0]-v[i])/p0 for i in (1,2,3))
    u = (1-(v[0]/p0)**2)/3
    binary = u*log2_positive(4*u)[0] + (1-u)*log2_positive(4*(1-u)/3)[0]
    base = p0*p0*binary
    bob_slope = p0*(1-p0)*eta*eta/(9*log_int(2)[1])
    h0 = 1+f*f/3
    h1 = 2*f*(1-f)/9
    assert h1/((h0+h1)*log_int(2)[1]) > bob_slope
    single_hi = F(cert['single_pi_at_one_tenth'][1])
    rank3 = 2*single_hi + log2_positive(F(4,3))[1]
    rank3 += 2*(log2_positive(h0+h1)[1] - base - bob_slope)
    lower = F(cert['YY_flat_double_at_one_tenth'][0])
    assert rank3 < F('0.199131') < lower
    rank2_upper = 2*v[0]-p0
    ic_2_upper = (1+rank2_upper)/2
    slack = 1+F(cert['single_pi_at_one_tenth'][0])-ic_2_upper
    grid19 = 32/(19**2*log_int(2)[0])
    q = F(269,10125)
    residual_entanglement = (F(196,269)**2-F(1,2))
    # If all positive-odds loss fractions were small, integrating their
    # chords could not attain the universal strict K lower bound.
    h = 2**21
    cstar_upper = F(361,1000)
    from certify import H
    cstar = H(F(11,15))[1] - F(9,10)*H(F(25,27))[0]
    assert cstar < cstar_upper
    fraction = (F(1,32400000000) - 16/(h*h*log_int(2)[0]))/(8*cstar_upper)
    assert slack-grid19>F('0.008') and fraction>F('0.0000000000088')
    def bounds(x):
        return outward((x,x),14)
    return dict(p="1/10", env_metric_eigenvalue_uppers=[bounds(x)[1] for x in attenuation],
                rank3_flat_score_upper=bounds(rank3)[1], attainable_rank2_score_lower=str(lower),
                rank_of_every_optimal_flat_root=2, rank2_flat_score_upper=str(rank2_upper),
                exact_cut_coherent_slack_lower=bounds(slack)[0],
                grid19_cut_coherent_slack_lower=bounds(slack-grid19)[0],
                sector22_pair_probability=str(q*q),
                entanglement_fidelity_minus_half=str(residual_entanglement),
                weighted_separable_test_gap=str(q*q*residual_entanglement),
                grid_all_ties_odds_count=2*h-1, fractional_loss_strict_lower=outward((fraction,fraction),18)[0])


if __name__ == "__main__":
    print(json.dumps(main(),indent=2))
