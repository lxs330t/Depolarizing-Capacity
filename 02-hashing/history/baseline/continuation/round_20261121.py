"""Combine finite-domain rate certificates with rigorous rational arithmetic."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json

HERE = Path(__file__).resolve().parent

def read(name):
    return json.loads((HERE/(name+".json")).read_text())

def decimal_bound(q, digits=18, upper=True):
    scale=10**digits
    scaled=q*scale
    n=-((-scaled.numerator)//scaled.denominator) if upper else scaled.numerator//scaled.denominator
    assert n >= 0
    return f"{n//scale}.{n%scale:0{digits}d}"

def transfer_at_power(d):
    # k=1 in (4) of rate_bridge.md; cost of imposing the singlet is at most
    # 336(d-3) by spin_recoupling.md at n=2**d.
    assert d>=12 and d%2==0
    root=isqrt(2*(d+1)-1)+1
    n=2**d
    return F(16*root,2**(d//2))+F(16*(d+1)+336*(d-3)+d+3+4*(d+1)+4,n)

def main():
    weak=read('interior_weak')['1/1000000']
    lo,hi=map(F,weak['capacity_interval'])
    # The first endpoint is a lower bound on the hashing rate itself.
    e=transfer_at_power(96)
    pilot=read('rate_bridge')
    upper=F(read('interior_flags')['anchor_certificates']['1/10']['capacity'][1])
    fp={n:decimal_bound(upper-F(v['singlet_score_rate_lower']),12)
        for n,v in pilot['finite_blocks'].items()}
    lower=F(pilot['hashing'][0])
    return dict(pilot_capacity_lower=decimal_bound(lower,12,False),
                pilot_capacity_upper=decimal_bound(upper,12),
                pilot_gap_from_recorded_hash_lower=decimal_bound(upper-lower,12),
                pilot_total_tail_upper=fp,
                weak_p="1/1000000",weak_n="2^96",uniform_transfer_upper=decimal_bound(e),
                weak_single_block_rate_lower=decimal_bound(lo-e,18,False),
                weak_total_tail_upper=decimal_bound(hi-lo+e),
                weak_capacity_interval=weak['capacity_interval'])
if __name__=='__main__':
    print(json.dumps(main(),indent=2))
