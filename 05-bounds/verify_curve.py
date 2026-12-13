"""Uniform bound on R(p) for the qubit depolarizing channel.
Python 3.9+ standard library. Run without -O. All proofs use rational comparisons.
The optional worker count in argv[1] only changes runtime.
"""
import json
from multiprocessing import Pool
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'logdet'))
from bound import I, logI, S

def prod(a,b):
    vals=[u*v for u in (a.lo,a.hi) for v in (b.lo,b.hi)]
    return I(min(vals),max(vals))

def small_li(x):
    # 0 <= x <= 1/2. Compute 128 terms with a floor at scale S.
    assert 0<=x<=Q(1,2)
    a,b=x.numerator,x.denominator
    po=S
    ans=0
    for j in range(1,129):
        po=po*a//b
        ans+=po//(j*j)
        if po==0: break
    # accumulated power error <2 ulps, division <1 per term.
    # After an early zero, the floor recurrence would remain zero.
    assert S < 2**128
    return I(Q(ans,S),Q(ans+385,S))

li_one=2*small_li(Q(1,2))+prod(logI(Q(2)),logI(Q(2)))

def li(x):
    # real Li_2 on (-infty, 1] by reflection and the Landen identity
    if x<0:
        t=logI(1-x)
        return -li(x/(x-1))-prod(t,t)*Q(1,2)
    if x==1:return li_one
    if x>Q(1,2):return li_one-li(1-x)-prod(logI(x),logI(1-x))
    return small_li(x)


def J(y):
    # integral of (1-s)*ln(1+cs)/(s*(1+(y-1)s))
    if y==0:return base
    if y==1:return base-logI((1+c))*((1+c)/c)+1
    logy=logI(y)
    if y<1:
        r=c/(1+c-y)
        tail=prod(logI((1+c-y)/(1-y)),logy)-li(r*y)+li(r)
    else:
        r=(1+c-y)/c
        tail=prod(logI(c/(y-1)),logy)+prod(logy,logy)*Q(1,2)+li(r/y)-li(r)
    return base-tail*(y/(y-1))

def phi(y):
    if y==0:return I(1)
    if y==1:return I(Q(1,2))
    return (y*logI(y)-y+1)*(1/(y-1)**2)


def L(z):
    h=1-w+2*w*z*z/(1+z**4)
    return w*(1+h)/((1+z**4)*(1+z*z+z**4)**2)

def L_upper(a,b):
    # 1+h <= 2, and h increases up to z=1 and decreases afterwards.
    z=min(max(a,Q(1)),b)
    h=1-w+2*w*z*z/(1+z**4)
    return w*(1+h)/((1+a**4)*(1+a*a+a**4)**2)
def P_upper(a,b):
    dl=(1+a**4)*(1+a*a+a**4)
    dr=(1+b**4)*(1+b*b+b**4)
    left=1/(1+b**3)+w*(a*a-1)/(dl if a<1 else dr)
    right=1/(1+a**3)+w*(b*b-1)/(dl if b<1 else dr)
    return max(left**2,right**2)

@lru_cache(maxsize=None)
def eval_at(z):
    y=z**6
    j=J(y)
    ph=phi(y)
    assert 0<j.lo<=j.hi<40 and 0<ph.lo<=ph.hi<=1
    return j.hi*q,ph.lo

def exp_lower(x):
    assert x>=0
    s=Q(1)
    for i in range(112,0,-1):
        s=1+s*x/i
    return s

def knot(pair):
    global w,c,q,base
    key,arr=pair
    p=Q(int(key),1000)
    q=p/3
    v=4*q
    eta=1-v
    c=eta/q
    base=-li(-c)
    eval_at.cache_clear()
    w,gamma,t,A0,beta,A1=map(Q,arr)
    assert 0<w<1 and 0<p<=Q(1,8) and min(A0,A1,t,beta,gamma)>0
    b_low=eta+v*logI(v).lo
    assert b_low>v
    fail=3*A0/t
    assert fail<1 and -v*logI(v).lo+v*eta*fail/(2*(1-fail))<beta,(key,fail,beta)
    z=Q(8)
    while True:
        j=eval_at(z)[0]
        l=2*w/z**8
        pr=(1/z**3+w/z**6)**2
        if j+t*l<A0 and j+beta*l+gamma*pr<A1:break
        z*=2
        assert z<=2**17
    todo=[(Q(0),z)]
    n=0
    while todo:
        a,b=todo.pop()
        j=eval_at(a)[0]
        ph=eval_at(b)[1]
        l=L_upper(a,b)
        pr=P_upper(a,b)
        h0=A0-j+(b_low-v)*ph-t*l
        h1=A1-j+(eta-v)*ph-beta*l-gamma*pr
        if min(h0,h1)>0:
            n+=1
        else:
            assert b-a>Q(1,2**36),(key,float(a),float(b),float(h0),float(h1))
            m=(a+b)/2
            todo.extend([(a,m),(m,b)])
    ep=logI(1+1/exp_lower(gamma/(eta*v))).hi
    gain=(3*A1+ep)/logI(Q(2)).lo
    H=-(1-p)*logI(1-p)-p*logI(q)
    rh=1-H.lo/logI(Q(2)).hi
    return p,gain,rh+gain,n,z

def poly(p):return (10*p)**11/480

def low():
    p=Q(1,50)
    v=4*p/3
    c=4*(1-v)/v
    assert c==146
    A=logI(c).lo-2-logI(1+c*c).hi/(2*c)
    L=v*(1-logI(v).lo)
    assert p*(1-v)*A/L>Q('.46')
    assert 3*L/(exp_lower(1)*logI(Q(2)).lo)<Q('.2')
    assert Q('.2')/exp_lower(Q('.46')/p)<poly(p)
    assert logI(Q(2)).lo>Q('.693')

def up(x,nd=16):
    m=10**nd
    y=-((-x.numerator*m)//x.denominator)
    return str(y//m)+'.'+str(y%m).zfill(nd)

def verify():
    if not __debug__:raise RuntimeError("Enable assertions")
    low()
    data=json.loads(Path(__file__).with_name('knots.json').read_text())
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 3) as pool:
        rows=sorted(pool.map(knot,data.items(),chunksize=1))
    # On [a,b] bound at all intermediate p using (i) monotonicity
    # of excess or (ii) convexity of Qss and curvature of Rh+poly.
    a=Q(1,50); ga=None
    print('p      excess_upper(bit)   rate_upper          intervals  zmax  method')
    for p,gain,U,n,z in rows:
        assert a<p and gain<poly(p)
        if gain<poly(a):
            method='monotone'
        else:
            assert ga is not None
            M=1/(Q('.693')*a*(1-a))+Q(11000,480)*(10*p)**9
            assert min(poly(a)-ga,poly(p)-gain)>M*(p-a)**2/8,(float(a),float(p))
            method='convex'
        print('%s  %s  %s  %6d %5d  %s'%(up(p,3),up(gain),up(U),n,z,method))
        if p==Q(1,10):
            assert U<Q('.374554996286') and gain<Q('.002046839947')
        a,ga=p,gain
    assert a==Q(1,8) and U<Q('.279895286')
    # Continue the polynomial bound on [1/8,1/4] by its tangent.
    u=Q(1,8)
    rh_lo=1+((1-u)*logI(1-u).lo+u*logI(u/3).lo)/logI(Q(2)).lo
    assert rh_lo+poly(u)>Q('.28256')
    assert -logI(Q(21)).hi/logI(Q(2)).lo+11*poly(u)/u > Q('-2.26')
    assert Q('.28256')-Q('.28')>Q('.02')/8 and poly(Q(1,4))>2
    print('Knots',len(rows),'intervals',sum(r[3] for r in rows),'ALL PASSED')
if __name__=='__main__':verify()
