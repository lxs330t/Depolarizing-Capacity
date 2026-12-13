"""Seven physical uses. Supports of correlation tests are in the same Bob output."""
from fractions import Fraction as F
from functools import lru_cache
import json
import math
from pathlib import Path

from four_site import ln, outward, beta
from four_site_five import exp_end, reference_table
from four_site_six import S, N, ceil_div, mul, root, profile


@lru_cache(maxsize=None)
def exponential(i):
    return math.floor(exp_end(F(profile(128,i)[0],S),False)*S)


@lru_cache(maxsize=None)
def curvature(i):
    if not i:
        return S//2
    x=1+F(127*i,N)
    phi=(x*ln(x)[0]-x+1)/(x-1)**2
    return math.floor((127*phi+F(1,2))*S/128)


@lru_cache(maxsize=65536)
def inverse_tail(h):
    l,r=0,N
    while r-l>1:
        mid=(r+l)//2
        if profile(127,mid)[0]>h:
            r=mid
        else:
            l=mid
    return r


def projected(u,tail,sectors):
    if sectors*(u+tail)>=127*u:
        return u+tail
    amp=root(ceil_div(sectors*u,127))+root(ceil_div((127-sectors)*tail,127))
    return mul(amp,amp)


@lru_cache(maxsize=150000)
def envelopes(t0,t1,y0,y1):
    dl=profile(128,t0)[0]
    dh=profile(128,t1)[1]
    j0=t0*y0//N
    j1=ceil_div(t1*y1,N)
    xl=(S+127*j0*S//N)//128
    xh=ceil_div(S+ceil_div(127*j1*S,N),128)
    u=ceil_div(127*j1*j1*S,N*N)
    if xh>=S:
        k=N
    else:
        h=ceil_div((dh-profile(128,j0)[0])*S,S-xh)
        k=inverse_tail(h)
    tail=ceil_div(128*(S-xl)**2*126*k*k,127*S*N*N)
    wh=ceil_div(127*t1*t1*S,N*N)
    w=min(wh,ceil_div(dh*S,curvature(j1)),u+tail)
    return (dl,dh,wh,w,min(w,projected(u,tail,7)),min(w,projected(u,tail,28)),
            min(w,projected(u,tail,63)),exponential(t0))


HGRID=16384


@lru_cache(maxsize=None)
def bennett_lower(i):
    x=F(i,HGRID)
    return math.floor(((1+x)*ln(1+x)[0]-x)*S)


@lru_cache(maxsize=200000)
def bennett_upper(crit):
    # Floating arithmetic only proposes a grid point. The integer test is decisive.
    f=crit/S
    h=math.sqrt(2*f)+f
    if h>0:
        for _ in range(4):
            h-=((1+h)*math.log1p(h)-h-f)/math.log1p(h)
    i=max(1,math.ceil(h*HGRID))
    while bennett_lower(i)<crit:
        i+=1
    return i


def pair_cap(v,cmi):
    pref=mul(root(ceil_div(3*S,7)),v)
    kk=root(21*S)+root(12*v)+pref
    kk2=mul(kk,kk)
    ans=0
    for il,ih in ((0,50),(50,75),(75,90),(90,96),(96,100)):
        var=S+ceil_div(v*(10000-il*il),20000)
        crit=ceil_div(kk2*cmi,var)
        h=bennett_upper(crit)
        inc=ceil_div(var*h*S,kk*HGRID)
        ans=max(ans,ceil_div(pref*ih,100)+inc)
    return mul(ans,ans)


def verify():
    p=F(1,10)
    eta=1-4*p/3
    q=[beta(j,p)[1]/eta**(2*j) for j in range(1,8)]
    a,b=F(19416,100000),F(19839,100000)
    assert max(q[1:])<a and q[0]<a+b
    cut=N//512
    assert (1-2*b)/(2*(1+F(127*cut,N)))-a>F(1,100)
    refs=[]
    for i in (20,21,22,23,24,25,26,27,28,30,32,36,40):
        q=reference_table(p,F(i,200),7,all_coefficients=True)
        r=max(q[4:])
        assert q[1]>=q[2]>=q[3]>=r
        refs.append((q[0],r,q[1]-q[3],q[2]-q[3],q[3]-r))
    boxes=[(cut,N,0,N,0,N)]
    volume=count=0
    smallest=S
    while boxes:
        t0,t1,y0,y1,z0,z1=boxes.pop()
        dl,dh,wh,w,single,low,three,ex=envelopes(t0,t1,y0,y1)
        vl=2*z0*dl//N
        vh=min(single,ceil_div(2*z1*dh,N))
        cmi=ceil_div((N-z0)*dh,N)-vl*vl//(84*S)
        if cmi>=0 and vl<=vh:
            w2=min(low-vl,pair_cap(vh,cmi))
            rhs=min(q0+mul(r,w)+mul(s,vh)+mul(a2,w2)+mul(a3,three)
                    for q0,r,s,a2,a3 in refs)
            gap=(ex-rhs)*S//wh
        else:
            gap=S
        if gap>0:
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
    return dict(dim=128,p="1/10",accepted_boxes=count,
                covered_volume=str(F(volume,N**3)),integer_grid=N,
                fixed_point_scale=S,strict_surplus_per_Wmax_lower=outward(F(smallest,S))[0])


if __name__=="__main__":
    body=json.dumps(verify(),indent=2)+'\n'
    Path(__file__).with_suffix('.json').write_text(body)
    print(body,end='')
