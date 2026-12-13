"""Rigorous continuum certificate on [0,0.1] by convex tangents and physical anchors."""
from fractions import Fraction as F
import json
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from four_site import ln, outward
from interior_weak import point

C = F(11563,10000)


def add(*intervals):
    return sum(x[0] for x in intervals), sum(x[1] for x in intervals)


def scale(c,x):
    endpoints=(c*x[0],c*x[1])
    return min(endpoints),max(endpoints)


def check_secant(l,u,a,b):
    # F in nats is target upper minus affine upper on Q, multiplied by ln2.
    slope=(b-a)/(u-l)
    def d_float(x):
        return -math.log(2)*float(slope)+math.log(x/(3*(1-x)))-float(C)*x*(2*math.log(x)+1)
    if d_float(float(l))>=0:
        p=l
    elif d_float(float(u))<=0:
        p=u
    else:
        left,right=l,u
        for i in range(20):
            mid=(left+right)/2
            if d_float(float(mid))>0:
                right=mid
            else:
                left=mid
        p=(left+right)/2
    value=a+slope*(p-l)
    score=add(scale(1-value,ln(2)),scale(p,ln(p/3)),scale(1-p,ln(1-p)),scale(-C*p*p,ln(p)))
    derivative=add(scale(-slope,ln(2)),ln(p/(3*(1-p))),scale(-2*C*p,ln(p)),(-C*p,-C*p))
    tangents=[add(score,scale(x-p,derivative))[0] for x in (l,u)]
    bound=min(tangents)
    assert bound>0
    return bound


def main():
    # The analytic weak-noise estimate uses 0<t<=1/2048.
    alpha=F(21,17); t=F(1,2048)
    assert 2*alpha**2+(3-alpha)**2 < F(25,4)
    assert 1+6*t+3*alpha**2*t**2<F(101,100)
    assert 2*alpha/3+(1-alpha/3)*(1-3*t/2)>F(7,5)
    assert 3*F(7,5)**2/F(101,100)>F(23,4)
    assert 3*(1-2*t)/F(101,100)>F(29,10)
    assert 3*(1-4*t)/4>F(1,2)
    assert 3**5<2**8
    small=(F(27,4)*(1+F(8,50))+F(12,10))/F(29,10)**2
    assert small<C

    # A fixed-p genuine capacity gap is monotone increasing with p.
    l=F(1,1024); end=F(3,200); max_ratio=0; count=0
    while l<end:
        u=min(end,l*F(21,20))
        hi=F(point(u)['gap_above_hashing_upper'])
        base=scale(-l*l,ln(l))[0]/ln(2)[1]
        ratio=hi/base
        assert ratio<C
        max_ratio=max(max_ratio,ratio); count+=1;l=u

    # Every convex interpolation of the two labelled degradable extensions is physical.
    rows=json.loads((HERE/'results.json').read_text())
    points=sorted((F(z['p']),F(z['capacity_upper'])) for z in rows if F(z['p'])>=end)
    assert points[0][0]==end and points[-1][0]==F(1,10)
    lines=[dict(left=str(l),right=str(u),lower_surplus_nats=outward(check_secant(l,u,a,b),12)[0])
           for (l,a),(u,b) in zip(points,points[1:])]
    return dict(coefficient=str(C),small_noise_max_ratio=outward(small,7)[1],
                weak_noise_geometric_intervals=count,
                weak_noise_max_ratio=outward(max_ratio,9)[1],affine_certificates=lines)
if __name__=='__main__':
    print(json.dumps(main(),indent=2))
