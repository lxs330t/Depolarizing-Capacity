"""Exact total-spin readout on one or two noisy singlet blocks, total error 1/10."""
from fractions import Fraction as F
from itertools import product
from four_site import outward
from subset_entropy import log2_ticks, SCALE
import json


def spin_numerators(n, side, middle):
    # One initial zero and one initial one. Their signed weight change is -1,0,1.
    q = [1]
    for _ in range(n//2):
        row = [0]*(len(q)+2)
        for i,v in enumerate(q):
            row[i] += side*v
            row[i+1] += middle*v
            row[i+2] += side*v
        q = row
    q.append(0)
    p = [(2*j+1)*(q[n//2+j]-q[n//2+j+1]) for j in range(n//2+1)]
    denominator = (2*side+middle)**(n//2)
    assert min(p)>=0 and sum(p)==denominator
    return p,denominator


def measure(n):
    b,db = spin_numerators(n,14,197)
    u,du = spin_numerators(n,1,2)
    def total_variation(segments):
        total = 0
        for outcomes in product(range(len(b)),repeat=segments):
            x,y = 1,1
            for j in outcomes:
                x *= b[j]*du
                y *= u[j]*db
            total += max(0,x-y)
        return F(total,(db*du)**segments)
    ymax = max(F(x*du,y*db) for x,y in zip(b,u))
    assert ymax == F(b[0]*du,u[0]*db)
    bob_lo = bob_hi = 0
    for x,y in zip(b,u):
        lo, hi = log2_ticks(F(x*du,y*db))
        bob_lo += x*lo
        bob_hi += x*hi
    bob = (F(bob_lo,SCALE*db),F(bob_hi,SCALE*db))
    # The exact second-moment bound uses gamma=nu. Upper-rounding nu
    # increases the maximal likelihood ratio for the singlet input.
    nu_upper = F(413077,1000000)
    assert (nu_upper-F(1,15))**2 > F(12,100)
    side = (1-nu_upper**2)/4
    v,dv = spin_numerators(n,side.numerator,side.denominator-2*side.numerator)
    eve = F(log2_ticks(F(v[0]*du,u[0]*dv))[1],SCALE)
    assert bob[0] > eve
    return {'one_block_min_trace_distance':outward(total_variation(1)),
            'two_blocks_min_trace_distance':outward(total_variation(2)),
            'max_likelihood_ratio':outward(ymax),
            'reference_bob_deficit':outward(bob),
            'reference_environment_deficit_upper':outward(eve)[1],
            'reference_Ic_minus_hash_upper':outward(eve-bob[0])[1]}


if __name__=='__main__':
    print(json.dumps({n:measure(n) for n in (4,12,32,64,128,256)}, indent=2))
