"""Diagnostic using actual physical outputs. Not used by the rational certificate."""
import numpy as np
from math import log
P=np.array([np.eye(2),[[0,1],[1,0]],[[0,-1j],[1j,0]],np.diag([1,-1])],complex)
w=np.array([27,1,1,1])/30
V=np.einsum('i,iba->bia',np.sqrt(w),P)
def mm(a,b):
    c=np.einsum('ij,jk->ik',a,b)
    assert np.all(np.isfinite(c))
    return c
def entropy(a):
    l=np.linalg.eigvalsh(a)
    return float(-(l[l>1e-15]@np.log2(l[l>1e-15])))
def outer(v):
    return np.outer(v,v.conj())
def channel(A,which):
    out=np.einsum('bea,ac,dfc->bedf',V,A,V.conj())
    return np.einsum('bede->bd',out) if which=='B' else np.einsum('bebf->ef',out)
def at_cut(x):
    R=np.trace(x,axis1=0,axis2=2)
    r,U=np.linalg.eigh(R)
    assert r.min()>0
    X=2*x.reshape(2*len(r),-1)
    T=np.kron(np.eye(2),R)
    l,Q=np.linalg.eigh(X)
    y=np.maximum(0,l)[None,:]/np.tile(r,2)[:,None]
    mu=np.tile(r,2)[:,None]*np.abs(mm(np.kron(np.eye(2),U).conj().T,Q))**2/2
    assert abs(mu.sum()-1)<1e-10 and abs((mu*y).sum()-1)<1e-10
    cost=mu*(y-1)**2
    assert cost.sum()<=3.00001
    B=np.einsum('bea,azcx,dec->bzdx',V,x,V.conj()).reshape(2*len(r),-1)
    E=np.einsum('bea,azcx,bfc->ezfx',V,x,V.conj()).reshape(4*len(r),-1)
    for u in (.01,1,20):
        K=np.trace((mm(X,np.linalg.inv(X+u*np.eye(len(X))))).reshape(x.shape),axis1=0,axis2=2)/2
        H=mm(R,np.linalg.inv(R+u*np.eye(len(r))))
        def ld(A):return np.log(np.linalg.eigvalsh(A)).sum()
        lhs=ld(np.kron(np.diag(w),R)+u/30*np.eye(len(E)))-ld(E+u/30*np.eye(len(E)))
        rhs=2*(ld(T+u*np.eye(len(T)))-ld(X+u*np.eye(len(T))))+ld(np.eye(len(r))+26*H)-ld(np.eye(len(r))+26*K)
        assert abs(lhs-rhs)<1e-9
    h=.53+.47*2*y**(1/3)/(1+y**(2/3))
    M=np.sqrt(np.tile(r,2)[:,None]/2)*h*(mm(np.kron(np.eye(2),U).conj().T,Q))
    assert np.linalg.eigvalsh(np.diag(np.tile(r,2)/2)-mm(M,M.conj().T)).min()>-1e-10
    v=2/15
    f=(mu*(1-h*h)).sum()
    js=(entropy(B)-(1-v)*entropy(X/2)-v*entropy(T/2))*log(2)
    bound=-v*f*log(v)+v*f*f/(2*(1-f))+np.log1p(np.exp(-.799/(v*(1-v))))+.799*(mu*(np.sqrt(y)-h)**2).sum()
    assert js<=bound+1e-10
    return dict(excess_bits=entropy(B)-entropy(E)-(1-entropy(np.diag(w))),
                mass_above_31=float(mu[y>31].sum()),moment_above_31=float(cost[y>31].sum()),
                moment_total=float(cost.sum()),filter_failure=float(f))
def run():
    z=1/512
    g=(1-z*z)/(1+z*z);s=2*z/(1+z*z)
    av=[np.diag([1,0]),np.diag([0,1])]
    cv=[outer(np.array([g,s])),outer(np.array([g,-s]))]
    def two(A,C):return sum(np.kron(a,c) for a,c in zip(A,C))/2
    x1=two(av,[channel(c,'E') for c in cv]).reshape(2,4,2,4)
    x2=two(cv,[channel(a,'B') for a in av]).reshape(2,2,2,2)
    a,b=at_cut(x1),at_cut(x2)
    assert abs(a['excess_bits']-0.000001241480114)<1e-11
    assert abs(b['excess_bits']+0.372511442169274)<1e-11
    print('A1,E2',a,'A2,B1',b,sep='\n')
    rng=np.random.default_rng(328)
    for d in (2,3,4,6,10):
        for rank in (1,d,2*d):
            for _ in range(4):
                A=rng.normal(size=(2*d,rank))+1j*rng.normal(size=(2*d,rank))
                A*=np.exp(rng.uniform(-3,0,size=(2*d,1)))
                A=mm(A,A.conj().T)
                if rank==1:A+=.00001*np.eye(len(A))
                at_cut((A/A.trace()).reshape(2,d,2,d))
    print('60 additional complex trials passed')
if __name__=='__main__':run()
