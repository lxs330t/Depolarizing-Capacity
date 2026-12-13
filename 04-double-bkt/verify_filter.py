"""Compare the Schur complement identity with direct logdet and the integrated curvature with the entropy kernel."""
from matrix_primitives import *
from verify_right import channel
def ldet(h):
    # Positive Hermitian Cholesky via scalar elimination.
    h=[row[:] for row in h];r=0
    for j in range(len(h)):
        assert abs(h[j][j].imag)<1e-9 and h[j][j].real>0
        r+=math.log(h[j][j].real)
        for i in range(j+1,len(h)):
            a=h[i][j]/h[j][j]
            for k in range(j+1,len(h)):h[i][k]-=a*h[j][k]
    return r
def experiments():
    a=[.61,.85,1.26,1.48];c=[.73,-1.1,.47,-.56];m=len(c)
    theta=.017;tau=.009
    t=[1.,1.]+a
    T=mat(m+2,m+2,lambda i,j:t[i]*int(i==j))
    X=mat(m+2,m+2,lambda i,j: int(min(i,j)==1 and max(i,j)>1))
    V=mat(m+2,m+2,lambda i,j: c[max(i,j)-2] if min(i,j)==0 and max(i,j)>1 else 0)
    omega=times(.25,plus(eye(4),times(.5,kron(P[2],P[2]))))
    D=mat(4,4,lambda i,j:int({i,j}=={0,3}))
    for p in [.21,.2499,.25]:
        for W,B in zip(channel(p,omega)[:2],channel(p,D)[:2]):
            n=len(W);Id=eye(n)
            for u in [.002,.03,.14,.6,2.]:
                A=plus(W,times(u,Id));R=L=A;C=times(0,Id)
                for k in range(m):
                    Ak=plus(times(a[k],W),times(u,Id));s=solve(Ak,W)
                    L=sub(L,times((theta*c[k])**2,mul(B,solve(Ak,B))))
                    R=sub(R,times(tau**2,mul(W,s)))
                    C=plus(C,times(c[k],mul(B,s)))
                actual=plus(kron(T,W),times(theta,kron(V,B)),times(u,eye(n*(m+2))))
                plusx=plus(actual,times(tau,kron(X,W)))
                minusx=sub(actual,times(tau,kron(X,W)))
                ck(ldet(plusx)-ldet(minusx))
                ck(ldet(actual)-ldet(plusx)-ldet(A)+ldet(sub(R,times(theta**2*tau**2,mul(adj(C),solve(L,C))))))
    def phi(t):return sum(w/(z+t) for z,w in zip(a,c))
    def integ(fn):
        # Simpson quadrature on x=ln(y)
        dx=.01
        return sum(fn(math.exp(i*dx))*math.exp(i*dx)*(2+2*(i%2)-int(abs(i)==4000)) for i in range(-4000,4001))*dx/3
    for x,y in [(.96,.004),(.11,.23),(.2,.19),(.51,.022)]:
        ck(integ(lambda r:phi(r/y)**2/((x+r)*(y+r)))-integ(lambda t:phi(t)**2/((x+t*y)*(1+t))))
if __name__=='__main__':
    experiments()
    print("30 direct Schur tests, 4 integral checks. Max discrepancy",worst[0])

