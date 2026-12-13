"""Directed integer bounds for anti_check.md. Python 3.9+, standard library."""
from fractions import Fraction as F
from math import factorial, isqrt
from functools import lru_cache
from collections import defaultdict

D = 10**24
w,q,d = 8161,613,10000             # p_0=.1839
nu = F(w-q,d)**2                    # eta_0^2, NOT nu(p_0)

def ceil(a,b): return -((-a)//b)

def loglow(a,b):
    # 1 <= a/b <= 2
    assert b<=a<=2*b
    z=a-b
    t=a+b
    v=z*D//t
    x=0
    for i in range(1,80,2):
        x+=2*v//i
        v=v*z*z//(t*t)
    return x

log2lo=loglow(2,1)
@lru_cache(maxsize=100000)
def logbound(a,b,up=False):
    if a<b: return -logbound(b,a,not up)
    k=max(0,a.bit_length()-b.bit_length())
    if (b<<k)>a: k-=1
    return loglow(a,b<<k)+k*log2lo+(512*(k+1) if up else 0)

def double_H_upper(r,s):
    if r*s==0: return 0
    return r*logbound(r+s,r,True)+s*logbound(r+s,s,True)

def gap1():
    c=F(q,d)+F(w*q,(w-q)*d)*F(logbound(w,q,True),D)
    top=F(double_H_upper(w,q)+double_H_upper(q,q),d*D)
    a,b=F(234,1000),F(308,1000)
    assert c<a and top<b
    assert b-a > sum((k-1)*nu**k/(2*k*(2*k-1)) for k in range(2,8))
    margin=sum(nu**k/(2*k*(2*k-1)) for k in range(1,8))-b
    assert margin>F(12,1000)
    print('one-body pivot margin per x >',float(margin))

def probabilities(j):
    for k in range(j+1):
        for l in range(j-k+1):
            h=j-k-l
            count=2**h*factorial(j)//(factorial(k)*factorial(l)*factorial(h))
            yield count,w**k*q**(j-k),w**l*q**(j-l)

@lru_cache(None)
def e_upper(i,k,m):
    # E_P(sqrt(k/m)). Cancel the logarithms of the common denominator.
    s=0
    for count,a,b in probabilities(i):
        z=isqrt(D**2*((a-b)**2*m+4*a*b*k)//m)+1
        z=min(z,(a+b)*D)
        r,t=(a+b)*D+z,(a+b)*D-z
        if t>0: v=r*logbound(r,2*D,True)+t*logbound(t,2*D,True)
        else: v=r*logbound(r,2*D,True)
        v-=2*D*(a*logbound(a,1)+b*logbound(b,1))
        s+=count*v
    return F(s,4*d**i*D**2)

def f_upper(i):
    s=0
    for count,a,b in probabilities(i):
        a,b=max(a,b),min(a,b)
        if a==b: s+=count*a*D
        else: s+=count*ceil(a*b*logbound(a,b,True),a-b)
    return F(s,2*d**i*D)

def check_ratio():
    pmin=F(18384175,10**8)
    pmax=F(18384176,10**8)
    le=1-4*pmax/3
    he=1-4*pmin/3
    assert le**3+le**2<1<he**3+he**2
    assert F(7548,10000)<le<he<F(755,1000)
    smin=1-2*pmax/(3*le**2)
    smax=1-2*pmin/(3*he**2)
    assert F(78,100)<smin<smax<F(8,10)
    assert (F(755,1000)**18)/2<F(4,1000)
    assert (1+F(755,1000)**6)*F(406,1000)<F(1,2)
    for i in (2,3,4,12):
        r=e_upper(i,1,1)
        print('pivot',i,'E(1)/eta^(2i) <',float(r/le**(2*i)),'margin >',float(nu**i/2-r))
        if i==12:
            total=(r+f_upper(i))/le**(2*i)
            print('E + F ratio <',float(total))
            assert total<F(494,1000)
        if i==4: assert r/le**(2*i)<F(406,1000)
        if i in (2,3): assert r/le**(2*i)<F(49,100) and nu**i/2-r>F(4,1000)

def orbit_data(i,j,c,h):
    bins={(0,0,0,0):1}
    for N,maps in zip([i-c-h,j-c-h,c,h],
       [[(0,2),(1,3),(),()],[(0,1),(2,3),(),()],[(0,3),(1,2),(),()],[(0,),(1,),(2,),(3,)]]):
        for _ in range(N):
            new=defaultdict(int)
            for a,m in bins.items():
                for z in maps:
                    new[tuple(u+(v in z) for v,u in enumerate(a))]+=m
            bins=new
    n=i+j-c-h
    # Canonicalize under the Klein four group, factor out common monomials.
    sums=defaultdict(int)
    for v,count in bins.items():
        y=min(tuple(v[k^z] for k in range(4)) for z in range(4))
        lo=min(y)
        hi=max(y)
        key=tuple(t-lo for t in y)
        sums[key]+=count*w**lo*q**(n-hi)
    assert sum(m*sum(w**t*q**(max(z)-t) for t in z) for z,m in sums.items())==4*d**n
    return n,list(sums.items())

@lru_cache(maxsize=100000)
def quad_upper(z,k,m):
    a,b,c,e=(w**t*q**(max(z)-t) for t in z)
    if k==0:
        return 2*D**2*(double_H_upper(a,c)+double_H_upper(b,e))
    r=isqrt(D**2*((a-b)**2*m+4*a*b*k)//m)
    s=isqrt(D**2*((c-e)**2*m+4*c*e*k)//m)
    l=(a-b)*(c-e)*(m-k)-(a+b)*(c+e)*k
    value=0
    for u in (1,-1):
        aa=(a+b)*D+u*r+(u==1)
        for v in (1,-1):
            bb=(c+e)*D+v*s+(v==1)
            Z=u*v*l
            overlap=ceil(Z*D**3,m*(r+(Z<0))*(s+(Z<0)))
            value+=(D+overlap)*double_H_upper(aa,bb)
    return ceil(value,2)

def kernel_upper(data,k,m):
    n,terms=data
    return F(sum(count*quad_upper(z,k,m) for z,count in terms),8*D**3*d**n)

def bob_lower(i,j,k,m):
    x=F(k,m)
    y=x*nu**i
    return sum(y**l/(2*l*(2*l-1)) for l in range(1,10))+(1-x)*nu**j/2

def grid():
    for i in range(1,12):
        cases=0
        worst=F(1)
        for j in range(2,9 if i<=3 else i+3):
            for h in range(1,min(i,j)+1,2):
                for c in range(min(i,j)-h+1):
                    data=orbit_data(i,j,c,h)
                    stack=[(0,1)]
                    while stack:
                        k,m=stack.pop()
                        assert m<=131072,(i,j,h,c,k,m)
                        upper=e_upper(i,k+1,m)+kernel_upper(data,k,m)
                        # Both positive terms are bounded at their own lower endpoints if i>j.
                        gap=bob_lower(i,j,k,m)-upper
                        if i>j: gap-=nu**j/(2*m)
                        if i>=4: gap/=nu**i
                        if gap>(F(1,1000) if i<=3 else F(1,100)):
                            worst=min(gap,worst)
                            cases+=1
                        else: stack.extend([(2*k,2*m),(2*k+1,2*m)])
        print('finite pivot',i,'accepted',cases,'intervals,',
              'margin >' if i<=3 else 'scaled margin >',float(worst),flush=True)

if __name__=='__main__':
    check_ratio()
    gap1()
    grid()
