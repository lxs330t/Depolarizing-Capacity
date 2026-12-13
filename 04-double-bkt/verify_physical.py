"""Direct matrix check of the two-state reduction using Schmidt blocks.
There is no full-rank assumption on the larger (environmental) system."""
import math,random
from matrix_primitives import *
from verify_right import channel
def qroot(a):
    d=(a[0][0]*a[1][1]-a[0][1]*a[1][0]).real
    t=math.sqrt(max(0,d))
    return times(1/math.sqrt(a[0][0].real+a[1][1].real+2*t),plus(a,times(t,eye(2))))
def ket():
    u=mat(2,1,lambda a,b:rng.gauss(0,1)+1j*rng.gauss(0,1))
    return times(1/norm(u),u)
def run():
    for p in (.1,.1819,.195,.224,.245,.25):
        w=1-p;q=p/3;a=1-2*q;b=2*q;e=1-4*q
        t=[math.sqrt(w)]+[math.sqrt(q)]*3
        def iso(x):return [list(row) for row in zip(*[flat(times(d,mul(g,x))) for g,d in zip([I]+P,t)])]
        for k in range(27):
            u,v=ket(),ket()
            z=norm(mul(adj(u),v))**2
            X,Y=iso(u),iso(v)
            R=mul(X,adj(X));S=mul(Y,adj(Y));C=mul(X,adj(Y))
            Rp=qroot(R);Sp=qroot(S)
            ck(ip(Rp,Sp)-(z+(1-z)*math.sqrt(1-e*e)))
            re=mul(adj(X),solve(Rp,X));se=mul(adj(Y),solve(Sp,Y))
            ae=norm(mul(solve(qroot(Rp),C),solve(qroot(Sp),I)))**2
            ck(ae-ip(re,se))
            ck(ae-z-(1-z)*e*e/a+b*(1-math.sqrt(b/a))**2*z*(1-z))
    print("162 random pure pairs. Max discrepancy",worst[0])
if __name__=='__main__':run()

