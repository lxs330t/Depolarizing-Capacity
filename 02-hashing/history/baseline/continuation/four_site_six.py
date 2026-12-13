"""Six uses at p=.1. Certified three-dimensional scalar boxes, standard library."""
from fractions import Fraction as F
from functools import lru_cache
import json
import math
from pathlib import Path

from four_site import ln, outward, beta
from four_site_five import UNIT as S, exp_end, reference_table


N=2**17


def ceil_div(a,b):
    return -(-a//b)


def mul(a,b):
    return ceil_div(a*b,S)


def root(a):
    return math.isqrt(a*S)+1


@lru_cache(maxsize=None)
def profile(d,i):
    t=F(i,N)
    x=(1+(d-1)*t)/d
    lo,hi=[x*y for y in ln(d*x)]
    if x<1:
        l,h=ln(1-t)
        lo+=(1-x)*l
        hi+=(1-x)*h
    return math.floor(lo*S),math.ceil(hi*S)


@lru_cache(maxsize=None)
def exponential(i):
    return math.floor(exp_end(F(profile(64,i)[0],S),False)*S)


@lru_cache(maxsize=None)
def curvature(i):
    if not i:
        return S//2
    x=1+F(63*i,N)
    phi=(x*ln(x)[0]-x+1)/(x-1)**2
    return math.floor((63*phi+F(1,2))*S/64)


@lru_cache(maxsize=20000)
def inverse_tail(h):
    # All values with D63(t)<=h/S have t <= returned index/N.
    l,r=0,N
    while r-l>1:
        mid=(r+l)//2
        if profile(63,mid)[0] > h:
            r=mid
        else:
            l=mid
    return r


@lru_cache(maxsize=50000)
def envelopes(t0,t1,y0,y1):
    dl=profile(64,t0)[0]
    dh=profile(64,t1)[1]
    j0=t0*y0//N
    j1=ceil_div(t1*y1,N)
    xl=(S+63*j0*S//N)//64
    xh=ceil_div(S+ceil_div(63*j1*S,N),64)
    # U is the squared norm due to the largest eigenvector; T bounds the tail.
    u=ceil_div(63*j1*j1*S,N*N)
    if xh>=S:
        k=N
    else:
        h=ceil_div((dh-profile(64,j0)[0])*S,S-xh)
        k=inverse_tail(h)
    tail=ceil_div(64*(S-xl)**2*62*k*k,63*S*N*N)
    wh=ceil_div(63*t1*t1*S,N*N)
    w=min(wh,ceil_div(dh*S,curvature(j1)),u+tail)
    if tail>=2*u:
        low=u+tail
    else:
        amp=root(ceil_div(u,3))+root(ceil_div(2*tail,3))
        low=mul(amp,amp)
    return dl,dh,wh,w,min(low,w),exponential(t0)


def verify():
    p=F(1,10)
    eta=1-4*p/3
    a,b=F(19416,100000),F(19839,100000)
    q=[beta(j,p)[1]/eta**(2*j) for j in range(1,7)]
    assert max(q[1:])<a and q[0]<a+b
    cut=N//256
    assert (1-2*b)/(2*(1+F(63*cut,N)))-a>F(1,100)
    refs=[reference_table(p,F(i,100),6) for i in (10,11,12,13,14,16,18,20)]
    boxes=[(cut,N,0,N,0,N)]
    volume=count=0
    smallest=S
    while boxes:
        t0,t1,y0,y1,z0,z1=boxes.pop()
        dl,dh,wh,w,low,ex=envelopes(t0,t1,y0,y1)
        vl=2*z0*dl//N
        vh=ceil_div(2*z1*dh,N)
        cmi=ceil_div((N-z0)*dh,N)-vl*vl//(72*S)
        if cmi>=0 and low>=vl:
            kappa=min(2*S,S+ceil_div(vh,2)+ceil_div(4*root(ceil_div(cmi,2)),3))
            corr=root(6*mul(kappa,cmi))
            mom=mul(root(ceil_div(5*S,12)),vh)+corr
            w2=min(low-vl,mul(mom,mom))
            rhs=min(q0+mul(r,w)+mul(s,vh)+mul(a2,w2) for q0,r,s,a2 in refs)
            gap=(ex-rhs)*S//wh
        else:
            gap=S
        if gap>S//20000:
            count+=1
            volume+=(t1-t0)*(y1-y0)*(z1-z0)
            smallest=min(smallest,gap)
            continue
        tsize=(t1-t0)*N
        if tsize>=t0*max(y1-y0,z1-z0):
            mid=(t0+t1)//2
            assert mid>t0,(t0,t1,y0,y1,z0,z1,gap)
            boxes.extend(((t0,mid,y0,y1,z0,z1),(mid,t1,y0,y1,z0,z1)))
        elif y1-y0>=z1-z0:
            mid=(y0+y1)//2
            assert mid>y0
            boxes.extend(((t0,t1,y0,mid,z0,z1),(t0,t1,mid,y1,z0,z1)))
        else:
            mid=(z0+z1)//2
            assert mid>z0
            boxes.extend(((t0,t1,y0,y1,z0,mid),(t0,t1,y0,y1,mid,z1)))
    assert volume==(N-cut)*N**2
    return dict(dim=64,p="1/10",accepted_boxes=count,
                covered_volume=str(F(volume,N**3)), integer_grid=N,
                fixed_point_scale=S, strict_surplus_per_Wmax_lower=outward(F(smallest,S))[0])


if __name__=="__main__":
    body=json.dumps(verify(),indent=2)+'\n'
    Path(__file__).with_suffix('.json').write_text(body)
    print(body,end='')
