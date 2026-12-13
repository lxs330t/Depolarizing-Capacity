"""Direct complex-matrix diagnostics for (5)-(11), no third-party modules.
Matrices use index order qubit A', qubit G (if present), reference.
The numerical checks do not prove an all-dimensional statement.
"""
import random, math, itertools
rng=random.Random(7302943)
def mat(n,m,f):
    return [[f(i,j) for j in range(m)] for i in range(n)]
def eye(n):
    return mat(n,n,lambda i,j:int(i==j))
def adj(a):
    return [list(map(complex.conjugate,map(complex,row))) for row in zip(*a)]
def plus(*aa):
    return [[sum(x) for x in zip(*r)] for r in zip(*aa)]
def times(k,a):
    return [[k*x for x in r] for r in a]
def mul(a,b):
    bt=list(zip(*b))
    return [[sum(x*y for x,y in zip(r,c)) for c in bt] for r in a]
def sub(a,b):
    return plus(a,times(-1,b))
def flat(a):
    return [x for r in a for x in r]
def vec(a):
    return [[x] for x in flat(a)]
def undo(a,n):
    return mat(n,n,lambda i,j:a[n*i+j][0])
def ip(a,b):
    return sum(x.conjugate()*y for x,y in zip(flat(a),flat(b))).real
def norm(a):
    return ip(a,a)**.5
def kron(a,b):
    n,m=len(b),len(b[0])
    return mat(len(a)*n,len(a[0])*m,lambda i,j:a[i//n][j//m]*b[i%n][j%m])
def solve(a,b):
    n=len(a)
    rows=[x+y for x,y in zip(a,b)]
    for i in range(n):
        j=max(range(i,n),key=lambda j:abs(rows[j][i]))
        rows[i],rows[j]=rows[j],rows[i]
        piv=rows[i][i]
        assert abs(piv)>1e-16
        rows[i]=[x/piv for x in rows[i]]
        z=rows[i]
        for j in range(n):
            if j!=i:
                r=rows[j]
                t=r[i]
                if t:
                    rows[j]=[y-t*x for x,y in zip(z,r)]
    return [r[n:] for r in rows]
def random_state(n):
    m=mat(n,n,lambda i,j:complex(rng.gauss(0,1),rng.gauss(0,1)))
    m=plus(mul(m,adj(m)),times(.7,eye(n)))
    return times(1/ip(m,eye(n)),m)
def syl(a,b,t,x):
    m=len(a)
    K=plus(kron(a,eye(m)),times(t,kron(eye(m),list(zip(*b)))))
    return undo(solve(K,vec(x)),m)
def km(a,b,t,x):
    return plus(mul(a,x),times(t,mul(x,b)))
def addG(x,n):
    return mat(4*n,4*n,lambda i,j: x[(i//(2*n))*n+i%n][(j//(2*n))*n+j%n] if i//n%2==j//n%2 else 0)
def traceG(x,n):
    return mat(2*n,2*n,lambda i,j:sum(x[(2*(i//n)+g)*n+i%n][(2*(j//n)+g)*n+j%n] for g in (0,1)))
I=eye(2)
P=[[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]
def coef(x,pauli,n):
    return mat(n,n,lambda i,j:sum(x[k*n+i][l*n+j]*pauli[l][k] for k in range(len(pauli)) for l in range(len(pauli))))
def eps(i,j,k):
    return ((j-i)*(k-j)*(k-i))//2
swap=mat(4,4,lambda i,j: int(i==2*(j%2)+j//2))
idx=range(3)
worst=[0.0]
def ck(d):
    worst[0]=max(worst[0],abs(d))
    assert abs(d)<2e-9,d

def check(p,t,n):
    q=p/3
    eta=1-4*q
    nu=2*math.sqrt(q*(1-p))+2*q
    c=(math.sqrt(2*(1-p))+math.sqrt(2*q))/2
    k=(math.sqrt(1-p)-math.sqrt(q))/(math.sqrt(1-p)+math.sqrt(q))
    V=kron(times(c,sub(eye(4),times(k,swap))),eye(n))
    iv=solve(V,eye(4*n))
    def images(r):
        R=coef(r,I,n)
        O=times(.5,kron(I,R))
        B=plus(times(eta,r),times(1-eta,O))
        E=mul(mul(V,addG(r,n)),V)
        ck(norm(sub(traceG(E,n),plus(times(nu,r),times(1-nu,O)))))
        return R,[coef(r,h,n) for h in P],O,B,E
    a,b=[random_state(2*n) for _ in range(2)]
    R,X,o,B,E=images(a)
    S,Z,u,C,F=images(b)
    Y=syl(B,C,t,B)
    Y0=kron(I,syl(R,S,t,R))
    Ye=syl(E,F,t,E)
    h=[times(.5,coef(Y,pa,n)) for pa in P]
    yy=sub(Y,Y0)
    rE=sub(E,km(E,F,t,addG(Y,n)))
    res=ip(rE,sub(Ye,addG(Y,n)))
    diff=ip(B,Y)-ip(E,Ye)
    ck(diff-((1-nu/eta)*ip(yy,plus(km(B,C,t,yy),km(o,u,t,yy)))-res))
    W=mul(mul(iv,rE),iv)
    def jmul(l,j):
        return plus(mul(X[l],h[j]),times(t,mul(h[j],Z[l])))
    D={}
    for l,j in itertools.product(idx,repeat=2):
        D[l,j]=times(-(1-k*k)/2,coef(W,kron(P[l],P[j]),n))
        rhs=plus(times(-k*k,jmul(l,j)),times(-k,jmul(j,l)),
                 times(k*int(l==j),plus(*(jmul(i,i) for i in idx))),
                 *(times(1j*k*eps(i,j,l),sub(mul(R,h[i]),times(t,mul(h[i],S)))) for i in idx))
        ck(norm(sub(D[l,j],rhs)))
    def pencil(h,sign):
        return [plus(mul(R,h[i]),times(sign*t,mul(h[i],S)),
                  *(times(-.5j*(1-k)*eps(i,j,l),sub(mul(X[l],h[j]),times(sign*t,mul(h[j],Z[l])))) for j,l in itertools.product(idx,repeat=2))) for i in idx]
    v=pencil(h,-1)
    s=pencil(h,1)
    for i in idx:
        ck(norm(sub(times(2j*k,v[i]),plus(*(times(eps(i,j,l),D[l,j]) for j,l in itertools.product(idx,repeat=2))))))
    def asvec(h):
        return sum([vec(a) for a in h],[])
    def apply(x):
        return flat(asvec(pencil([undo([[y] for y in x[i*n*n:(i+1)*n*n]],n) for i in idx],1)))
    A=list(map(list,zip(*(apply(x) for x in eye(3*n*n)))))
    ck(norm(sub(A,adj(A))))
    mv=ip(asvec(v),solve(A,asvec(v)))
    mass=ip(asvec(h),asvec(s))
    assert res+1e-11>=mv/40
    assert diff<=200*(.25-p)*mass-mv/40+1e-11

if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    cases=list(itertools.product([.2,.24,.2499999999,.25],[.0007,.3,1.,13.,713.],[1,2,3]))
    for p,t,n in cases: check(p,t,n)
    print("Checked",len(cases),"full-rank noncommuting pairs. Maximum identity residual:",worst[0])

