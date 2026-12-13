"""Check the Pauli lift with NO assumed commutation and verify Taylor coefficients exactly."""
from matrix_primitives import *
from fractions import Fraction as F
def xyz(i,v):
    a,b,c=v
    return mat(4,4,lambda j,k: a*int(k==i+1) if j==0 else b*int(j==i+1) if k==0 else 1j*c*eps(i,k-1,j-1))
def channel(p,rho):
    n=len(rho)//2;q=p/3;eta=1-4*q
    t=[math.sqrt(1-p)]+[math.sqrt(q)]*3
    r=coef(rho,I,n);x=[coef(rho,j,n) for j in P]
    B=plus(times(eta,rho),times((1-eta)/2,kron(I,r)))
    e=[times(s,kron(x,eye(n))) for s,x in zip(t,[I]+P)]
    c=[[coef(mul(mul(u,rho),v),I,n) for v in e] for u in e]
    E=mat(4*n,4*n,lambda i,j:c[i//n][j//n][i%n][j%n])
    return B,E,r,x
def lift(p,n,t):
    q=p/3;w=1-p;r=math.sqrt(q*w);eta=1-4*q;nu=2*r+2*q
    B,E,R,X=channel(p,random_state(2*n));C,F0,S,Z=channel(p,random_state(2*n))
    H=[times(.5,coef(syl(B,C,t,B),u,n)) for u in [I]+P]
    m=[H[1:]]+[[mat(n,n,lambda i,j:rng.random()+1j*rng.random()) for _ in idx] for h in range(2)]
    h=4/9*(.25-p)
    pars=[(eta/nu+h,eta/nu+h,eta/nu-r/q*h),(1,1,-r/q),(1,-1,0)]
    Y=plus(kron(I,H[0]),*(kron(u,a) for u,a in zip(P,H[1:])))
    Y1=plus(kron(eye(4),H[0]),*(kron(xyz(i,v),g[i]) for g,v in zip(m,pars) for i in idx))
    ck(ip(B,Y)-ip(E,Y1))
    def form(u,v,l,r1,o1,o2):
        return sum(ip(u[i],plus(times(l,mul(R,v[i])),times(t*r1,mul(v[i],S)),
            *(times(-1j*eps(i,j,k),sub(times(o1,mul(X[k],v[j])),times(t*o2,mul(v[j],Z[k])))) for j,k in itertools.product(idx,repeat=2)))) for i in idx)
    diff=ip(Y1,km(E,F0,t,Y1))-ip(Y,km(B,C,t,Y))
    calc=-form(m[0],m[0],1,1,eta,eta)
    for u,(a,b,c) in zip(m,pars):
        for v,(d,e,f) in zip(m,pars):
            calc+=form(u,v,w*a*d+q*(b*e+2*c*f),w*b*e+q*(a*d+2*c*f),
                       r*(a*f+c*d)+q*(b*e+c*f),r*(b*f+c*e)+q*(a*d+c*f))
    ck(diff-calc)
    # Single conditional expectation bound, left multiplication.
    Ri=coef(solve(B,eye(len(B))),I,n)
    col=mat(n,1,lambda i,j:rng.random()+1j*rng.random())
    ell=3/(4*(1-eta))+1/(4*(1+3*eta))
    assert ip(col,mul(Ri,col))<=4*ell*ip(col,solve(R,col))+1e-8
def mid(p,s):
    q=p/3;w=1-p;eta=1-4*q;x=2*s-1
    omega=times(.25,plus(eye(4),times(.5,kron(P[2],P[2]))))
    diff=mat(4,4,lambda i,j:int({i,j}=={0,3}))
    def v(y):
        u=4*w*(1+y)+6*q*(1-y);t=4*q*(1+y)+6*q*(1-y)
        return (w*t+q*u-4*(1+y)*w*q)/(u*t-4*(1+y)**2*w*q)
    for W,D,r in zip(channel(p,omega)[:2],channel(p,diff)[:2],
                     [8*eta**2/(1+eta/2),64*q*(v(x)+v(-x))]):
        ck(r-ip(D,syl(times(1-s,W),W,s,D)))
class Jet:
    def __init__(self,a,b=0,c=0):
        self.co=a.co if isinstance(a,Jet) else tuple(map(F,(a,b,c)))
    def __add__(self,y):return Jet(*[a+b for a,b in zip(self.co,Jet(y).co)])
    __radd__=__add__
    def __neg__(self):return Jet(*[-a for a in self.co])
    def __sub__(self,y):return self+-Jet(y)
    def __rsub__(self,y):return Jet(y)+-self
    def __mul__(self,y):
        a,b,c=self.co;d,e,f=Jet(y).co;return Jet(a*d,a*e+b*d,a*f+b*e+c*d)
    __rmul__=__mul__
    def __truediv__(self,y):
        a,b,c=Jet(y).co;return self*Jet(1/a,-b/a**2,b*b/a**3-c/a**2)
def exact():
    for sign in [0,1]:
        p=Jet(F(1,4),-sign);q=p/3;w=1-p;eta=1-4*q
        x=Jet(0,1-sign)
        def v(y):
            l=4*w*(1+y)+6*q*(1-y);u=4*q*(1+y)+6*q*(1-y)
            return (w*u+q*l-4*(1+y)*w*q)/(l*u-4*(1+y)*(1+y)*w*q)
        gap=8*eta*eta/(1+eta/2)-64*q*(v(x)+v(-x))
        assert gap.co[0]==0 and gap.co[1 if sign else 2]==(F(56,3) if sign else F(-31,24))
    r=Jet(F(1,4),F(-1,3)); assert (r*r).co[:2]==(q*w).co[:2]
    a=eta/(2*r+2*q)+Jet(0,F(4,9));c=eta/(2*r+2*q)-Jet(0,F(4,9))*r/q
    assert ((w+q)*a*a+2*q*c*c-1).co[:2]==(0,F(224,27))
    assert (2*r*a*c+q*(a*a+c*c)-eta).co[:2]==(0,F(56,27))
    poly=lambda x:32*x**3-144*x**2+144*x-27
    lo=F('0.243651847075015');hi=lo+F(1,10**15)
    assert poly(lo)<0<poly(hi)
    a=lo/3;b=hi/3
    mu=2*b+4*(1-lo)*b/(1-2*b)
    assert 2*b*((1-2*a)*mu/(2*(1-hi)*a+a*(1-2*b)))**2<1
    assert F(31,1792)/F(27,1568)==F(217,216)
    print("Taylor coefficients and root bracket verified with exact rationals")
    print("b-, b+, n sqrt(eps) bound",*(math.pi**2*math.sqrt(x) for x in [27/1568,31/1792]),math.pi**2*math.sqrt(27/1568)/math.log(7/3))
if __name__=="__main__":
    exact()
    for p,n,t in itertools.product([.18,.23,.249999,.25],[1,2,3],[.0125,.9,1.3,9.]):
        lift(p,n,t)
    for p,s in itertools.product([.18,.23,.25],[.001,.2,.5,.7,.99]):mid(p,s)
    print("48 noncommuting lift tests, 15 local curvature tests. Max residual",worst[0])

