"""Small complex-matrix routines reused from the previous test suite. Standard library only."""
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

