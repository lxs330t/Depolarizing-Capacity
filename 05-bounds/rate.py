"""Evaluate the continuous approximation (4). Decimal output is for display.
Run verify_curve.py for the rational certificate. No external libraries required.
"""
import argparse
import math

def hashing(p):
    if not 0<=p<=1:
        raise ValueError('total Pauli error probability must be in [0,1]')
    if p==0:return 1.
    if p==1:return 1.-math.log2(3.)
    return 1.+(1.-p)*math.log2(1.-p)+p*math.log2(p/3.)

def estimate(p):
    """Returns (lower, midpoint, continuous upper, worst-case abs. error)."""
    lo=max(0.,hashing(p))
    if p>=.25:return 0.,0.,0.,0.
    s=min(p,.125)
    width=(10*s)**11/480
    if p<=.125:
        return lo,lo+width/2,lo+width,width/2
    hi=(hashing(s)+width)*(1-4*p)/(1-4*s)
    return lo,(lo+hi)/2,hi,(hi-lo)/2

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('p',type=float,nargs='*',default=[0,.04,.05,.08,.10,.11,.12,.125,.15,.18,.20,.25])
    args=parser.parse_args()
    print('p       lower         midpoint      cont.upper    err.radius    tighter.upper')
    for p in args.p:
        lo,mid,hi,err=estimate(p)
        upper=.56*max(0.,1-4*p) if p>=.125 else hi
        print(f'{p:<7.5g} {lo:.10f}  {mid:.10f}  {hi:.10f}  {err:.6e}  {upper:.10f}')
