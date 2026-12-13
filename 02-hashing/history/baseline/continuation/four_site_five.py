"""Physical entropy at five uses. All tile acceptance uses integer enclosures."""
import json
import math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

from four_site import beta, ln, outward, spectral_cells


UNIT = 10**13


def up(q):
    return math.ceil(q*UNIT)


def mul_up(a, b):
    return (a*b+UNIT-1)//UNIT


def mul_down(a, b):
    return a*b//UNIT


def exp_end(q, upper):
    with localcontext() as ctx:
        ctx.prec = 57
        ctx.rounding = ROUND_CEILING if upper else ROUND_FLOOR
        v = (Decimal(q.numerator)/Decimal(q.denominator)).exp()
        return F(v.next_plus() if upper else v.next_minus())


def reference_table(p, reference, m, all_coefficients=False):
    a, b = 1-p, p/3
    c, d = 1-reference, reference/3
    eta = 1-4*p/3
    single_chi = a*a/c+3*b*b/d
    relative_low = m*(a*ln(a/c)[0]+3*b*ln(b/d)[0])
    factor = F(1) if p == reference else exp_end(-relative_low, True)
    q = []
    for j in range(m+1):
        total = F(0)
        for i in range(j+1):
            for h in range(j-i+1):
                g = j-i-h
                u, v = c**i*d**(j-i), c**h*d**(j-h)
                pair = a**(i+h)*b**(2*j-i-h)
                u, v = max(u,v), min(u,v)
                kern = 1/u if u == v else ln(u/v)[1]/(u-v)
                total += math.comb(j,i)*math.comb(j-i,h)*2**g*pair*kern
        q.append(up(factor*single_chi**(m-j)*total/eta**(2*j)))
    if all_coefficients:
        return q
    rest = max(q[3:])
    assert q[1] >= q[2] >= rest and min(q) > 0
    return q[0], rest, q[1]-rest, q[2]-rest


@lru_cache(maxsize=None)
def profile(d,t):
    x = (1+(d-1)*t)/d
    low, high = [x*z for z in ln(d*x)]
    if x < 1:
        a,b = ln(1-t)
        low += (1-x)*a
        high += (1-x)*b
    return math.floor(low*UNIT), up(high), math.floor(exp_end(low,False)*UNIT), up((d-1)*t*t)


def tile(t0,t1,z0,z1, tables,m):
    dl, _, ex, _ = profile(2**m,t0)
    _, dh, _, wh = profile(2**m,t1)
    vl = math.floor(2*z0*dl)
    vh = math.ceil(2*z1*dh)
    # sum I(i:j) <= (m/2) TC, and sum D_i >= W1/2+W1^2/(12m).
    rest = math.ceil((1-z0)*dh)-mul_down(vl,vl)//(12*m)
    if rest < 0 or wh < vl:
        return None
    sq = math.isqrt(2*m*rest*UNIT)+1
    c = math.isqrt((m-1)*UNIT**2//(2*m))+1
    w2 = min(wh-vl,mul_up(mul_up(c,vh)+sq,mul_up(c,vh)+sq))
    bounded = min(q0+mul_up(qr,wh)+mul_up(qv,vh)+mul_up(qp,w2)
                  for q0,qr,qv,qp in tables)
    return F(ex-bounded,wh)


def two_moment_check(m,p):
    refs=[p*F(i,10) for i in (10,11,12,13,14,16,18,20)]
    tables=[reference_table(p,x,m) for x in refs]
    cut=F(1,4*2**m)
    eta=1-4*p/3
    ratios=[beta(j,p)[1]/eta**(2*j) for j in range(1,m+1)]
    a=F(math.ceil(max(ratios[1:])*10**6),10**6)
    s=F(math.ceil((ratios[0]-a)*10**6),10**6)
    assert ratios[0]<=a+s and max(ratios[1:])<=a
    tiny=(1-2*s)/(2*(1+(2**m-1)*cut))-a
    assert tiny>0
    lower=tiny
    todo=[(cut,F(1),F(0),F(1))]
    area=F(0)
    kept=empty=0
    while todo:
        t0,t1,z0,z1=todo.pop()
        gap=tile(t0,t1,z0,z1,tables,m)
        if gap is None or gap>F(1,2000):
            area+=(t1-t0)*(z1-z0)
            if gap is None:
                empty+=1
            else:
                kept+=1
                lower=min(lower,gap)
        elif (t1-t0)/t0>z1-z0:
            assert t1-t0>F(1,10**8)
            mid=(t1+t0)/2
            todo.extend(((t0,mid,z0,z1),(mid,t1,z0,z1)))
        else:
            assert z1-z0>F(1,10**8)
            mid=(z1+z0)/2
            todo.extend(((t0,t1,z0,mid),(t0,t1,mid,z1)))
    assert area==1-cut
    return dict(noise_endpoint=str(p), reference_noises=[str(x) for x in refs],
                low_regime_end=str(cut), integer_scale=UNIT, nonempty_cells=kept,
                infeasible_cells=empty, covered_area=str(area),
                strict_surplus_per_Wmax_lower=outward(lower)[0])


def lower_noise():
    out={}
    # Use some slack in each endpoint so the same outward algorithm certifies it.
    for m,p in ((6,F(77,1000)),(8,F(51,1000)),(10,F(29,1000)),(12,F(14,1000))):
        eta=1-4*p/3
        q=[beta(j,p)[1]/eta**(2*j) for j in range(1,m+1)]
        a=F(math.ceil(max(q[1:])*10**6),10**6)
        b=F(math.ceil((q[0]-a)*10**6),10**6)
        assert a+b >= q[0] and b >= 0
        out[str(m)]=dict(noise_endpoint=str(p),a=str(a),b=str(b),**spectral_cells(2**m,a,b))
    return out


if __name__=='__main__':
    extra=[(6,F(89,1000)),(8,F(68,1000)),(10,F(50,1000)),(12,F(39,1000))]
    result=dict(full_five=two_moment_check(5,F(1,10)),additional_lengths=lower_noise(),
                two_moment_extensions={str(m):two_moment_check(m,p) for m,p in extra})
    body=json.dumps(result,indent=2)+'\n'
    Path(__file__).with_suffix('.json').write_text(body)
    print(body,end='')
