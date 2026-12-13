"""Rational certificates for physical replacements, the three-use comparison and rate bounds.

Run with Python 3.10+ and NumPy. Logarithms in the curvature proof are natural.
"""
import itertools
import json
import math
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from certify import entropy_dist, entropy_term, log_int, matrix_entropy, outward
from rate_bridge import HASHING, P, certify_frame, hash_floor, hybrid_example, instrument_entropies
from regrouping import add, exact, scale


def ln(x):
    x = F(x)
    low_n, high_n = log_int(x.numerator)
    low_d, high_d = log_int(x.denominator)
    return low_n-high_d, high_n-low_d


def exp_upper(x):
    with localcontext() as ctx:
        ctx.prec = 52
        ctx.rounding = ROUND_CEILING
        y = Decimal(x.numerator)/Decimal(x.denominator)
        # Decimal.exp is correctly rounded. Move to the next decimal above it.
        return F(y.exp().next_plus())


def beta(weight, p=P):
    """BKM coefficient in the exact original Pauli Gram (natural entropy units)."""
    weights = (1-p, p/3, p/3, p/3)
    total = exact(0)
    for word in itertools.product(range(4), repeat=weight):
        u = math.prod(weights[i] for i in word)
        v = math.prod(weights[i^1] for i in word)
        term = exact(u) if u == v else scale(u*v/(u-v), ln(u/v))
        total = add(total, term)
    return total


ETA = 1-4*P/3
QUAD = F(19416, 100000)
SINGLE = F(19839, 100000)
ALPHA7 = F(307, 1000)
CUT = F(11, 25)


def relative_binary_eighth(x):
    total = scale(x, ln(8*x))
    if x < 1:
        total = add(total, scale(1-x, ln(8*(1-x)/7)))
    return total


def intensity(x):
    return 1-(1-x)*F(8, 7)*(QUAD+SINGLE)/ALPHA7


def high_peak_lower(lo, hi):
    """Outward lower bound on the scalar expression throughout [lo,hi]."""
    v = (8*hi-1)/7
    tilt = 2*SINGLE*v/intensity(lo)
    moment = (3*exp_upper(10*tilt/7)+3*exp_upper(-4*tilt/7)+exp_upper(-18*tilt/7))/7
    return (relative_binary_eighth(lo)[0]-(7*QUAD+3*SINGLE)*v*v
            -(1-lo)*intensity(hi)*ln(moment)[1])


def check_three():
    rat = {j: scale(1/ETA**(2*j), beta(j)) for j in (1, 2, 3)}
    assert rat[1][1] < QUAD+SINGLE and max(rat[j][1] for j in (2,3)) < QUAD
    alpha4 = F(3, 8)*ln(3)[0]
    assert alpha4 > max(rat[1][1], rat[2][1])
    assert F(6,35)*ln(6)[0] > ALPHA7
    q = 8*CUT
    phi = (q*ln(q)[0]-q+1)/(q-1)**2
    kappa = (7*phi+F(1,2))/8
    small_factor = QUAD/kappa+2*SINGLE
    assert small_factor < 1 and intensity(CUT) > 0
    pending = [(CUT, F(1))]
    covered = 0
    min_lower = F(1)
    count = 0
    while pending:
        lo, hi = pending.pop()
        lower = high_peak_lower(lo, hi)
        if lower > 0:
            covered += hi-lo
            min_lower = min(min_lower, lower)
            count += 1
        else:
            assert hi-lo > F(1,10**8), "three-site large-eigenvalue certificate did not close"
            mid = (lo+hi)/2
            pending.extend(((lo, mid),(mid, hi)))
    assert covered == 1-CUT
    return dict(bkm_ratios={str(j): outward(v,14) for j,v in rat.items()},
                alpha4_lower=outward(exact(alpha4))[0], small_spectrum_factor_upper=outward(exact(small_factor))[1],
                scalar_cells=count, covered_range=['11/25','1'], min_large_spectrum_margin_nats=outward(exact(min_lower),14)[0],
                max_Ic={str(j):outward(scale(j,HASHING)) for j in (1,2,3)})


def locally_uniform_four():
    # Sufficient spectral comparison with W1=0 for all four-qubit states.
    r2 = scale(1/ETA**4,beta(2))[1]
    r34 = max(scale(1/ETA**(2*j),beta(j))[1] for j in (3,4))
    alpha = F(15,224)*ln(15)[0]
    switch = F(1,12)
    eta_max = 1-4*switch/3
    assert beta(2,switch)[1]/eta_max**4 < alpha and r34 < alpha
    peak = F(3,5)
    q = 16*peak
    small = (15*((q*ln(q)[0]-q+1)/(q-1)**2)+F(1,2))/16
    assert small>r2 and r2>r34
    min_w = (16*peak-1)**2/15
    margin = (alpha-r34)*min_w-(r2-r34)*6*eta_max**4
    assert margin>0
    return dict(small_peak_coefficient_lower=outward(exact(small))[0],
                large_peak_margin_nats=outward(exact(margin))[0], small_noise_endpoint=str(switch))


def local_account():
    channel = np.zeros((2,2,2,2), dtype=object)
    for i,j in np.ndindex(2,2):
        channel[i,j,i,j] = ETA
        if i == j:
            channel[i,j] += F(2,3)*P*np.eye(2,dtype=object)
    maps = [channel]
    z = F(1,512)
    x,y = (1-z*z)/(1+z*z),2*z/(1+z*z)
    amps = np.zeros((2,2,2),dtype=object)
    amps[0,:,0] = (x,y)
    amps[1,:,1] = (x,-y)
    def pure(a, factor):
        return np.outer(a.ravel(),a.ravel())*factor
    s_b, s_e = instrument_entropies(maps, pure(amps,F(1,2)),2)
    b_1, e_1 = instrument_entropies(maps, pure(np.eye(2,dtype=object),F(1,2)),1)
    b_2, e_2 = instrument_entropies(maps, pure(np.diag([x,y]),F(1)),1)
    joint = add(s_b,scale(-1,s_e))
    first = add(b_1,scale(-1,e_1))
    second = add(b_2,scale(-1,e_2))
    mi_b = add(b_1,b_2,scale(-1,s_b))
    mi_e = add(e_1,e_2,scale(-1,s_e))
    bonus = add(mi_e,scale(-1,mi_b))
    net = add(joint,scale(-2,HASHING))
    d1 = tuple(map(F,hybrid_example(maps,z)['context_excess']))
    d2 = add(net,scale(-1,d1))
    removal = add(joint,scale(-1,first))
    subset_entropy = entropy_dist([x*x,y*y])
    # At this stage B1 is the BSC output of the physical Z-basis codeword.
    q = 1-2*P/3
    conditional = np.array([[x*x,x*y*(2*q-1)],[x*y*(2*q-1),y*y]],dtype=object)
    h_given = matrix_entropy(conditional,bits=78)
    ib = add(subset_entropy,scale(-1,h_given))
    cmi = add(h_given,scale(-1,removal))
    assert min(d1)>0 and bonus[0]>0 and d2[1]<0 and subset_entropy[1]<HASHING[0]
    largest_pair = add(scale(2,HASHING),scale(-1,joint))
    assert largest_pair[0]>0 and ib[0]>0 and cmi[0]>0
    return {key:outward(value,15) for key,value in dict(I_B=mi_b,I_E=mi_e,correlation_bonus=bonus,
             marginal_Ic_2=second,second_marginal_deficit=add(HASHING,scale(-1,second)),
             hybrid_1=d1,hybrid_2=d2,net=net,entropy_removed=subset_entropy,
             removed_given_B1=h_given,I_removed_B1=ib,I_R_E2_given_E1=cmi,
             increment_when_restoring_2=removal,independent_replacement_gain=largest_pair).items()}


def disconnected_pairs():
    pairs = 32
    z = ETA**2
    # D(B_pair||I/4) in nats. Every weight-2 or weight-4 nontrivial moment below is 1.
    d_b = add(scale((1+z)/2,ln(1+z)),scale((1-z)/2,ln(1-z)))
    quadratic = add(scale(pairs,beta(2)),scale(math.comb(pairs,2),beta(4)))
    assert quadratic[0]>pairs*d_b[1]
    # In the rank-two ZZ code every environment coset is a rank-one 2x2 block.
    probabilities = (1-P,P/3,P/3,P/3)
    c_e=exact(0)
    for i,j in itertools.product(range(4),repeat=2):
        if (i,j)>(i^1,j^1):
            continue
        u,v=probabilities[i]*probabilities[j],probabilities[i^1]*probabilities[j^1]
        c_e=add(c_e,entropy_dist([u,v]),scale(-1,entropy_term(u+v)))
    return dict(pair_count=pairs,bob_nats=outward(scale(pairs,d_b)),
                env_quadratic_weights_2_and_4_nats=outward(quadratic),env_per_pair_bits=outward(c_e))


def hidden_seed(local_strength):
    bits=10
    pairs=24
    def multiply_by_x(v):
        return sum((0,2,3,1)[(v>>(2*j)) & 3]<<(2*j) for j in range(bits//2))
    columns=set(range(1,2**bits))
    data=[]
    for _ in range(2*pairs):
        v=min(columns)
        triple={v,multiply_by_x(v),v^multiply_by_x(v)}
        assert len(triple)==3 and triple<=columns
        data.append(triple)
        columns-=triple
    pilots=sorted(columns)
    # Disjoint nonzero spans imply exact uniformity on each set of two sites.
    spans=data+[{v} for v in pilots]
    assert sum(map(len,spans))==len(set.union(*spans))==2**bits-1
    weights=[sum((v & w).bit_count()%2 for w in pilots) for v in range(1,2**bits)]
    assert min(weights)>0
    p_fail=sum(count*(1-2*P/3)**w for w,count in ((w,weights.count(w)) for w in set(weights)))
    step=F(local_strength)-bits*p_fail
    assert step>F(12,10**7) and (F(29,30))**64<F(1,8)
    return dict(seed_bits=bits,pairs=pairs,pilots=len(pilots),physical_uses=2*pairs+len(pilots),
                log2_flat_rank=bits+pairs,minimum_pilot_distance=min(weights),
                erasure_decoding_failure_upper=outward(exact(p_fail),16)[1],
                each_first_hybrid_gain_lower=outward(exact(step),15)[0])


def covariant_witness(path=None):
    if path is None:
        path=Path(__file__).with_name('gain_frame.json')
    data = json.loads(Path(path).read_text())
    unit = F(1,data['grid'])
    def unpack(arr, twisted):
        blocks = [np.array(m,dtype=object)*unit for m in arr]
        if twisted:
            a,b,c,e = blocks
            assert np.array_equal(a,a.T) and np.array_equal(c,c.T) and np.array_equal(e,-e.T)
            blocks = [a,b,b.T,c,e]
        a,b,bt,c,e = blocks
        return np.block([[a,b,b,b],[bt,c,e,e],[bt,e,c,e],[bt,e,e,c]])
    m=unpack(data['amplitude_blocks'],True)
    o=unpack(data['readout_blocks'],False)
    upper, details=certify_frame(m,o,len(m)//4)
    assert upper[1] < F('0.410968364832')
    assert upper[1]-HASHING[0] < F('0.038460208494')
    return upper,details


def main():
    u, details = covariant_witness()
    tails = {}
    for n in (2**22,2**30,2**48):
        floor, _ = hash_floor(n)
        tails[str(n)] = outward(add(u,exact(-floor/n)))[1]
    pair=local_account()
    print(json.dumps(dict(noise=str(P), finite=check_three(),four_locally_uniform=locally_uniform_four(),
                          physical_pair=pair,hidden_seed=hidden_seed(pair['hybrid_1'][0]),
                          quadratic_obstruction=disconnected_pairs(),extension=details,
                          finite_total_tail=tails),indent=2))


if __name__ == '__main__':
    main()

