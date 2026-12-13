#!/usr/bin/env python3
"""Certify the filtered-purification bound. All decisions use rational enclosures.
Run from the extracted supplement. Requires Python 3.9+ only.
"""
from fractions import Fraction as Q
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'logdet'))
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

base=-li(Q(-26))
def J(y):
    # integral of (1-s)*ln(1+26s)/(s*(1+(y-1)s))
    if y==0:return base
    if y==1:return base-logI(Q(27))*Q(27,26)+1
    logy=logI(y)
    if y<1:
        r=Q(26)/(27-y)
        tail=prod(logI((27-y)/(1-y)),logy)-li(r*y)+li(r)
    else:
        r=(27-y)/26
        tail=prod(logI(Q(26)/(y-1)),logy)+prod(logy,logy)*Q(1,2)+li(r/y)-li(r)
    return base-tail*(y/(y-1))

def phi(y):
    if y==0:return I(1)
    if y==1:return I(Q(1,2))
    return (y*logI(y)-y+1)*(1/(y-1)**2)

w=Q(47,100)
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
    assert 0<j.lo<=j.hi<7 and 0<ph.lo<=ph.hi<=1
    return j.hi/30,ph.lo

v=Q(2,15)
eta=1-v
b_low=eta+v*logI(v).lo
A0=Q('0.0024')
A1=Q('0.000143')
gamma=Q('0.799')
beta=Q('0.271')
def verify():
    todo=[(Q(0),Q(8))]
    n=0
    lowgap=[Q(1),Q(1)]
    while todo:
        a,b=todo.pop()
        j=eval_at(a)[0]
        ph=eval_at(b)[1]
        l=L_upper(a,b)
        p=P_upper(a,b)
        h0=A0-j+(b_low-v)*ph-l/4
        h1=A1-j+(eta-v)*ph-beta*l-gamma*p
        if min(h0,h1)>0:
            n+=1
            lowgap=[min(lowgap[0],h0),min(lowgap[1],h1)]
        else:
            assert b-a>Q(1,2**32),(a,b,h0,h1)
            m=(a+b)/2
            todo.extend([(a,m),(m,b)])
    z=Q(8)
    j=eval_at(z)[0]
    l=2*w/z**8
    p=(1/z**3+w/z**6)**2
    assert j+l/4<A0 and j+beta*l+gamma*p<A1
    print('finite intervals',n,'smallest certified slacks (nat)',*[float(h) for h in lowgap])
    print('tail bounds',float(j+l/4),float(j+beta*l+gamma*p))
    fail=12*A0
    assert -v*logI(v).lo+v*fail/(2*(1-fail))<beta
    # Exp(-gamma/(eta*v)) upper by positive Taylor terms for exp(+...).
    x=gamma/(eta*v)
    s=Q(1)
    for i in range(68,0,-1):
        s=1+s*x/i
    ep=logI(1+1/s).hi
    gain=(3*A1+ep)/logI(Q(2)).lo
    H=-Q(9,10)*logI(Q(9,10))-Q(1,10)*logI(Q(1,30))
    rlo=1-H.hi/logI(Q(2)).lo
    rhi=1-H.lo/logI(Q(2)).hi
    print('extra in bits <=',float(gain),'Q <=',float(rhi+gain))
    tn=rhi+gain-Q('0.372508088486227')
    print('T_G + T_lambda at 2^48 <',float(tn))
    assert Q('0.372508156338603160')<rlo<rhi<Q('0.372508156338603161')
    assert gain<Q('.002051312293262') and rhi+gain<Q('.374559468631865')
    assert tn<Q('.002051380145638')
    assert J(Q(31)).hi/30-(b_low-v)*phi(Q(31)).lo < Q('-0.000093')
    assert J(Q(32)).lo/30-(eta+v*logI(v).hi-v)*phi(Q(32)).hi > 0
    assert logI(Q(71)).lo>Q('4.26') and logI(Q(71**2+1)).hi<Q('8.53')
    assert eta<1 and Q(71,75)/(Q(4,75)*(1-logI(Q(4,75)).lo))>Q('4.5')
    assert logI(Q(2)).hi<Q('0.694') and 1-logI(v).hi>3
    assert 2/(3*Q('.694')*(1+Q(1,15)))>Q('.90')
    assert Q('1.000344')*(1+Q('.694')/3)**2/2 < Q('.759')
    print('OK')
if __name__=='__main__':
    verify()
