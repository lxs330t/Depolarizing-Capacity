"""Outward rational proof for seven physical odds in the pilot binary tests."""
import json
from fractions import Fraction as F

from certify import log2_positive, outward
from sector_rank2 import main as rank_two


def scale(s, interval):
    lo, hi = interval
    return (s*lo,s*hi) if s>=0 else (s*hi,s*lo)


def add(*intervals):
    return sum(x for x,y in intervals),sum(y for x,y in intervals)


def point(x):
    return x,x


a=F(1,27)


def kernel(t):
    if not t:
        return point(F(0))
    return add(scale(1+t,log2_positive(1+t)),
               scale(-1-a*t,log2_positive(1+a*t)),
               scale(-(1-a)*t,log2_positive(t)),scale(a*t,log2_positive(a)))


def derivative(t):
    return add(log2_positive(1+t),scale(-a,log2_positive(1+a*t)),
               scale(a-1,log2_positive(t)),scale(a,log2_positive(a)))


def main():
    nodes=[F(0),F(3,20),F(3,5),F(3,2),F(7,2),F(8),F(20),F(70)]
    tangents=[F(x) for x in ('0.05406','0.34322','0.99611','2.36648',
                               '5.39650','12.69646','34.93658','102.05578')]
    eps=F(9,1000)
    c=F(1,50)
    alpha=eps/(F(1,10)+c*F(9,10))
    margin=[]
    for j,(left,tangency) in enumerate(zip(nodes,tangents)):
        v=kernel(tangency)
        slope=derivative(tangency)
        chord_at_left=kernel(left)
        tangent_at_left=add(v,scale(left-tangency,slope))
        margin.append(chord_at_left[0]+alpha*(1+c*left)-tangent_at_left[1])
        if j+1<len(nodes):
            right=nodes[j+1]
            chord_slope=scale(1/(right-left),add(kernel(right),scale(-1,chord_at_left)))
        else:
            chord_slope=point(F(0))
        assert slope[1]<chord_slope[0]+alpha*c and margin[-1]>0
    root_credit=F(rank_two()['two_original_competitors_slack_lower'])
    net=root_credit-16*eps
    assert net>F('0.0239897868557')
    return dict(p='1/10',odds=[str(x) for x in nodes[1:]],per_bit_per_experiment_error_upper=str(eps),
                error_of_signed_upper_for_eight_sites=str(16*eps),
                minimum_kernel_tangent_margin=outward((min(margin),min(margin)),12)[0],
                all_optimal_flat_roots_slack_lower=outward((net,net),14)[0])


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
