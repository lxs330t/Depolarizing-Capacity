#!/usr/bin/env python3
"""Integer-only lower certificate for Q(0.184) - hashing. Python >=3.9."""
from math import isqrt, comb
import sys

S=10**128

def up(a,b):return (a+b-1)//b

def usqrt(x):return isqrt(x)+1

def pw(x,n,high=False):
    """x/S raised to n, scaled by S."""
    v=S
    z=S-1 if high else 0
    while n:
        if n&1:v=(v*x+z)//S
        x=(x*x+z)//S
        n//=2
    return v

def ln_low(x,y):
    """Lower bound for S ln(x/y), x>=y>0."""
    assert x>=y>0
    z=(x-y)*S//(x+y)
    t=z
    a=0
    for j in range(1,1501,2):
        a+=2*t//j
        t=t*z*z//(S*S)
    return a

def walk(k):
    # h = nu^k. sigma^2 = sqrt(306*23)/(sqrt(306*23)+23)
    l=isqrt(306*23*S*S)
    r=23*S
    h=pw(2*(l+r)//375,k)
    hh=pw(up(2*(l+r+1),375),k,True)
    lo=l*S//(2*(l+r))
    hi=up((l+1)*S,2*(l+r+1))
    def dist(a,b,z):
        p=[S]+[0]*k
        for i in range(k):
            p=[(a*(p[abs(j-1)]+(p[j+1] if j<k else 0))+b*p[j]+z)//S for j in range(k+1)]
        return p
    p=dist(lo,S-2*hi,0)
    P=dist(hi,S-2*lo,S-1)
    assert 2*sum(p)-p[0]<=S<=2*sum(P)-P[0]
    return h,hh,p,P

def conv(f,T,A,high):
    z=(S-1 if high else 0)
    data=[ [S]+[0]*A ]
    for t in range(T):
        r=data[-1]
        data.append([(sum(x*y for x,y in zip(f,r[j::-1]))+z)//S for j in range(A+1)])
    return data

def verify(k,n,d,T,A,U,goal):
    # U truncates |a-b|; d=n-m is binary codimension.
    assert k%2==0 and k>0 and n>d+160 and n>T
    h,hh,p,P=walk(k)
    # ex[j] approx exp(j ell/2)
    l=isqrt(306*S*S//23)
    ex=[pw(l,j) for j in range(max(A,k)+1)]
    fx=[pw(l+1,j,True) for j in range(max(A,k)+1)]
    inv=[S*S//x for x in fx]
    D=0
    Q=[]
    for j in range(k+1):
        D+=up(P[j]*S,S+isqrt(S*(S+ex[j])))
        if j:D+=up(P[j]*S,S+isqrt(S*(S+inv[j])))
        m=up(S*S,ex[j])
        Q.append(up(P[j]*usqrt(S*(S+m)),(2 if j==0 else 1)*S))
    p[0]//=2
    low=conv(p,T,A,False)
    high=conv(Q,T,A,True)
    # Inactive loss coefficient, upper bound uniform in T.
    F=pw(S+up(hh*D,S),n,True)
    cost=[up(F*usqrt(S*e),isqrt((1<<(d+1))*S*S)) for e in fx]
    ell=ln_low(306,23)
    # Half-log-likelihood kernel for positive and negative total displacements.
    KP=[];KM=[]
    for j in range(U+1):
        C=ln_low(S*S+inv[j]**2,S*S)
        KP.append(inv[j]*(j*ell+C)//S)
        KM.append(ex[j]*C//S)
    ENV=0
    choose_h=S
    for t in range(1,T+1):
        choose_h=choose_h*(n-t+1)*h//(t*S)
        factors=[comb(t,v) for v in range(t+1)]
        G=0
        for i in range(A+1):
            for j in range(min(U,A-i)+1):
                j2=i+j
                a=sum(factors[v]*low[v][i]*low[t-v][j2] for v in range(t+1))//S
                if not a:continue
                z=up(sum(factors[v]*high[v][i]*high[t-v][j2] for v in range(t+1)),S)
                G+=KM[j]*max(0,a-up(cost[i]*z,S))//S
                if j:G+=KP[j]*max(0,a-up(cost[j2]*z,S))//S
        ENV+=choose_h*G//S
    # b=eta^(2k), upper moment ratio E Z^4 / E Z^2.
    b=pw(up(283*S,375),2*k,True)
    bl=pw(283*S//375,2*k)
    v=pw(S+b,n,True)
    u1=up(2*pw(up(S*S+6*S*b+b*b,S+bl),n,True),1<<(2*d))
    u2=up(3*v,1<<d)
    u3=pw(up(S*S+b*b,S+bl),n,True)
    B=up(v*(S+usqrt((u1+u2+u3)*S)),2*S)
    gain=(ENV-B)*((1<<160)-1)//(1<<160)
    # log(2)<.694, e.g. geometric remainder in the atanh series.
    assert gain*1000*10**goal>(1<<d)*694*S*n*k
    print('k, n, d, T, A, U:',k,n,d,T,A,U)
    print('E_low, B_high scaled by 10^128 (common 2^-d removed):')
    print(ENV,B)
    print('Certified excess > 10^(-%d) bit per use' % goal)

if __name__=='__main__':
    if len(sys.argv)==1:
        verify(120,695556*10**25,287,75,172,6,108)
    else:verify(*map(int,sys.argv[1:]))
