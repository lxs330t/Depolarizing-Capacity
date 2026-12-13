"""Outward bounds on the signed single-block competitor and the binary-record tail."""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, isqrt
from pathlib import Path
import json

from four_site import ln, outward

GRID = 10**28


@lru_cache(None)
def log2(q):
    a,b = ln(q)
    l,u = ln(2)
    x = [i/j for i in (a,b) for j in (l,u)]
    return min(x),max(x)


def sqrt_upper(q):
    return F(1+isqrt(q.numerator*GRID**2//q.denominator),GRID)


def mad_upper(n,p):
    """Mean |W-np| for a binomial W, exact for small n; Stirling upper otherwise."""
    z = int(n*p)
    if n<=512:
        return 2*n*p*(1-p)*comb(n-1,z)*p**z*(1-p)**(n-1-z)
    if not (0<z<n-1):
        return sqrt_upper(n*p*(1-p))
    # Upper Stirling numerator and lower Stirling denominators. D(z/(n-1)||p)>=0.
    # pi>3.14159, exp(x)<=1/(1-x) for 0<=x<1.
    binomial_peak = sqrt_upper(F(n-1,2*z*(n-1-z))/F(314159,100000))/(1-F(1,12*(n-1)))
    return min(sqrt_upper(n*p*(1-p)),2*n*p*(1-p)*binomial_peak)


def score(n,p,capacity_upper):
    hash_lower = 1+(1-p)*log2(1-p)[0]+p*log2(p/3)[0]
    slope = log2(3*(1-p)/p)[1]
    transfer = 30+F(1038,13)*log2(1+F(n,6))[1]
    err = (F(5,2)+mad_upper(n,p)*slope+transfer)/n
    rate = max(0,hash_lower-err)
    return dict(n=str(n), mean_weight_deviation_upper=outward(mad_upper(n,p),9)[1],
                single_block_rate_lower=outward(rate,15)[0],
                hash_to_single_block_upper=outward(err,15)[1],
                total_tail_upper=outward(capacity_upper-rate,15)[1])


def exact_binning_check():
    # Enumerate all fifteen possible one-generator checks on two qubits.
    n=2
    p=F(1,10)
    letters=(1-p,p/3,p/3,p/3)
    weights=[letters[i]*letters[j] for i in range(4) for j in range(4)]
    def sign(x,y):
        a,b=divmod(x,4); c,d=divmod(y,4)
        return ((a*c!=0 and a!=c)+(b*d!=0 and b!=d))%2
    counts=[sum(sign(x,g)==0 for g in range(1,16)) for x in range(1,16)]
    assert set(counts)=={7} and F(7,15)<F(1,2)
    actual=F(0)
    for g in range(1,16):
        masses=[sum(w for x,w in enumerate(weights) if sign(x,g)==s) for s in (0,1)]
        actual+=sum(w*log2(masses[sign(x,g)]/w)[1] for x,w in enumerate(weights))/15
    bound=sum(w*log2(1+(1-w)*F(1,2)/w)[0] for w in weights)
    assert actual < bound
    return dict(collision='7/15', mean_conditional_error_entropy_upper=outward(actual,12)[1],
                binning_bound_lower=outward(bound,12)[0])


if __name__=='__main__':
    upper=F('0.374559468631865')
    data=[score(2**b,F(1,10),upper) for b in (16,22,30,48)]
    assert F(data[-1]['single_block_rate_lower'])>=F('0.372508088486227')
    n=2**48
    lam=2*(30+F(1038,13)*(1+log2(1+F(n,6))[1]))/n
    assert lam<F('2.66e-11')
    print(json.dumps(dict(p='1/10',pilot_upper=str(upper),two_qubit_check=exact_binning_check(),
                          bounds=data,lambda_upper=outward(lam,16)[1]),indent=2))
