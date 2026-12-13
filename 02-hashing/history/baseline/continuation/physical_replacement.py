"""A full physical repetition-code example and its replacement-record ambiguity.

All reported entropy bounds use exact weights and outward rational logarithms.
Pauli coordinates use I,X,Z,Y = 0,1,2,3.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import defaultdict
import json
from certify import entropy_dist, log2_positive, outward


def sub(x,y):
    return x[0]-y[1],x[1]-y[0]


def rep(n,p):
    if n==0:
        return dict(ambient=(F(0),F(0)), bob=(F(0),F(0)), ic=(F(0),F(0)))
    w=[1-p,p/3,p/3,p/3]
    stabilizer=[tuple(2*b for b in z) for z in product((0,1),repeat=n) if sum(z)%2==0]
    cosets=defaultdict(F)
    syndrome=defaultdict(F)
    for e in product(range(4),repeat=n):
        prob=F(1)
        for i in e:
            prob*=w[i]
        key=min(tuple(a^b for a,b in zip(e,s)) for s in stabilizer)
        cosets[key]+=prob
        syndrome[tuple((e[i]^e[i+1])&1 for i in range(n-1))]+=prob
    env=entropy_dist(list(cosets.values()))
    synd=entropy_dist(list(syndrome.values()))
    raw=tuple(n*x for x in entropy_dist(w))
    bob_entropy=tuple(1+x for x in synd)
    return dict(ambient=sub(raw,env), bob=sub((n,n),bob_entropy), ic=sub(bob_entropy,env))


def certificate(n,p):
    er=4*p/3
    zero=F(0)
    prior=n*er-(1-(1-er)**n) if n else zero
    data=rep(n,p)
    residual=sub(data['ambient'],(prior,prior))
    bcredit=sub(data['bob'],(prior,prior))
    assert residual[0]>=0 and bcredit[0]>=0
    return dict(data,average_input_on_erased=(prior,prior),
                flag_ambiguity=residual,bob_residual=bcredit)


def serialize(d):
    return {k:outward(v,14) for k,v in d.items()}

def rank_cover_certificate():
    n, j = 65536, 5939
    # Weight-j probability exceeds 2^-255, hence twice exp(-256).
    assert (comb(n,j)*9**(n-j) << 255) > 10**n
    gap = F(n,10)-j
    log27 = log2_positive(27)
    surplus = tuple(gap*x-1 for x in log27)
    coeff = tuple(F(3,20)*x for x in log27)
    return dict(length=n, noise_weight=j,
                probability_strictly_above="2^-255",
                required_half_trace_distance_at_most="exp(-256)",
                strict_rank_surplus_lower_bound_bits=outward(surplus,12),
                moderate_deviation_coarse_coefficient=outward(coeff,12))

def four_site_singlet_marginal():
    weights = [F(1, 2)] + [F(1, 6)] * 3
    purity = sum(x*x for x in weights)
    assert purity == F(1, 3)
    collision_entropy = log2_positive(1/purity)
    return dict(two_site_eigenvalues=list(map(str, weights)),
                purity=str(purity),
                von_neumann_minus_collision_bits=outward(
                    sub(entropy_dist(weights), collision_entropy), 14))


if __name__=='__main__':
    p=F(1,10)
    d2=certificate(2,p)
    d3=certificate(3,p)
    rh=sub((1,1),entropy_dist([1-p]+[p/3]*3))
    real=sub(sub(d3['ic'],d2['ic']),rh)
    via_flags=sub(sub(d3['flag_ambiguity'],d2['flag_ambiguity']),
                  sub(d3['bob_residual'],d2['bob_residual']))
    assert max(real[0],via_flags[0])<=min(real[1],via_flags[1])
    print(json.dumps(dict(p=str(p), n3=serialize(d3), n2=serialize(d2),
                          J_one_minus_Rh=outward(real,14),
                          same_via_binary_flags=outward(via_flags,14),
                          four_spin_singlet_center=four_site_singlet_marginal(),
                          physical_rank_cover=rank_cover_certificate()),indent=2))
