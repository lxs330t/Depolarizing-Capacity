"""Independent finite graph, BMS and limiting-kernel checks. No asymptotic theorem uses floating point."""
import math,itertools,random
from math import comb,log,exp,pi,cos,sqrt,tanh,cosh
rng=random.Random(15133)
worst=[0.]
def check(x,y):
    d=abs(x-y);worst[0]=max(worst[0],d);assert d<5e-10,(x,y)
def pairings(l):
    if len(l)==0:yield [];return
    for i in range(1,len(l)):
        for p in pairings(l[1:i]+l[i+1:]):yield [(l[0],l[i])]+p
def avg(n2,n4,s):
    L=[i for i,j in enumerate([2]*n2+[4]*n4) for _ in range(j)]
    n=len(L)//2;z=1+4*n4/n
    ztot=0;count=0;weights=[bin(i).count("1") for i in range(1<<n)]
    for p in pairings(L):
        masks=[(1<<x)^(1<<y) for x,y in p]
        a=[0]; 
        for x in masks:a+= [i^x for i in a]
        ztot+=sum(s**weights[i] for i,x in enumerate(a) if not x)
        count+=1
    f=[1]
    for j in [2]*n2+[4]*n4:
        g=[0]*(len(f)+j//2)
        for i,w in enumerate(f):
            for k in range(j//2+1):g[i+k]+=w*comb(j,2*k)
        f=g
    for j,w in enumerate(f): assert w<=comb(n,j)*z**j+1e-8
    check(ztot/count,sum(comb(n,j)*s**j*f[j]/comb(2*n,2*j) for j in range(n+1)))
    return count
def hn(t):
    a=(1+t)*.5;b=(1-t)*.5
    return -a*log(a)-(b*log(b) if b>0 else 0)
def direct(s):return sum(w*hn(x) for x,w in s)
def ch(a,b):return [(x*y,r*t) for x,r in a for y,t in b]
def mix(a,b):
    return [(abs((x+c*y)/(1+c*x*y)),r*t*(1+c*x*y)/2) for x,r in a for y,t in b for c in [-1,1] if 1+c*x*y>0]
def ker(x,v):
    return min(exp(-abs(x)/2), (1-v)*cosh(x/2))
def test_channel():
    for _ in range(40):
        u,v=rng.random(),rng.random()
        a=[(u,.7),(v,.3)]
        b=[(rng.random(),1.)]
        check(direct(ch(a,b))+direct(mix(a,b)),direct(a)+direct(b))
        for x in (0.,.05,2.,6.,20.):
            assert ker(x,u*v)<=ker(x,u)+ker(x,v)+1e-14
            l=math.log((1+u)/(1-u))
            val=sum(exp(-abs(x-r*l)/2-r*l/2)*(1+r*u)/2 for r in [-1,1])
            check(ker(x,u),val)
        t=rng.random()
        e=ch(ch(a,a),a)
        U=[(x,(1-t)*w) for x,w in a]+[(x,t*w) for x,w in e]
        gap=2*direct(a)-2*direct(mix(a,U))-(1-t)*direct(ch(a,a))-.5*t*direct(ch(a,e))
        assert gap+(1+2*t)*direct(mix(a,a))>=-1e-12
def check_critical():
    l,h=.7,.8
    for _ in range(55):
        m=(l+h)/2
        if m**3+m*m>1:h=m
        else:l=m
    eta=l;p=.75*(1-eta);q=p/3;w=1-p;nu=2*sqrt(q*w)+2*q
    check(eta*eta,nu);check(1/nu,1+eta)
    ell=log(w/q);sig=ell*sqrt(2*sqrt(w*q)/nu)
    g1=((1-2*p)/sqrt(3*p*(1-p))+2/3)/nu+8/(3*eta)
    print("px, z*, sigma^2, g', Bg, BL:",p,1/nu,sig**2,g1,pi*sig/sqrt(8),pi*sig/sqrt(8*g1))
    for m in (3,8,13,34,101):
        v=pi/(2*m+2)
        f=[0]+[cos(v*i) for i in range(-m,m+1)]+[0]
        check(sum(t*t for t in f),m+1)
        for i in range(1,len(f)-1):check(f[i-1]+f[i+1],2*cos(v)*f[i])
    # Direct entropy kernel identity on a small lattice.
    def ent(a):return sum(r*log(1+exp(-x*ell)) for x,r in a)
    def conv(a,b):return [(x+y,r*t) for x,r in a for y,t in b]
    W=[(1,w),(-1,q),(0,2*q)]
    for m in range(2,8):
        v=pi/(2*m+2)
        U=[(i,exp(i*ell/2)*cos(v*i)) for i in range(-m,m+1)]
        Z=sum(r for i,r in U)
        V=[(i,r/Z) for i,r in U]
        h=ent(conv(V,V))
        assert h>=log(2)*(m+1)/Z**2-1e-15
        assert ent(conv(W,conv(V,V)))>=(2*q+2*sqrt(w*q)*cos(v))*h-1e-15
if __name__=="__main__":
    n=sum(avg(a,b,.57)for a,b in [(1,0),(2,0),(0,1),(3,0),(1,1),(2,1),(0,2),(3,1),(1,2)])
    print("Exhaustive labeled socket pairings checked:",n)
    test_channel()
    check_critical()
    print("Max finite equality discrepancy:",worst[0])

