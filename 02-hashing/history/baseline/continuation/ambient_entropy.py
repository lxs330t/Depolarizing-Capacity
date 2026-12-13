"""Verify an analytic exponent and a four-site actual conditional-entropy identity.

Only the finite entropy diagnostic uses floating point. All decisions in the
asymptotic certificate use integer or rational arithmetic.
"""
import json
from fractions import Fraction as F
from itertools import product
from math import comb


def exponent_certificate():
    # nu = sqrt(3)/5 + 1/15. Strict lower bound by integer squaring.
    lower = F(41307, 100000)
    assert (lower-F(1,15))**2 < F(3,25)
    assert (4*lower/(1+lower))**1000 > 2**225
    # Therefore liminf BKM/M > (225/1000-1/32)/4.
    lower_bkm = (F(225,1000)-F(1,32))/4
    assert lower_bkm > F(48,1000)
    # For the flat-code proof, a sufficiently likely BSC word has weight >=m/17.
    # s = log2(15/14)+(log2(14))/17 exceeds .32.
    assert F(15,14)**425 * 14**25 > 2**136
    # .70-(log2(1+nu))>.19
    upper = F(4131,10000)
    assert (upper-F(1,15))**2 > F(3,25)
    assert (1+upper)**100 < 2**51
    # King min output entropy = h_2(1/15) > 1/3 for the near-Q rank reduction.
    assert 15**15 > 2**5*14**14
    return dict(BKM_per_site_strict_lower=str(lower_bkm),
                binary_typical_information_strict_lower="8/25",
                transverse_cover_exponent_strict_lower="19/100")


def physical_diagnostic():
    import numpy as np

    m = 4
    d = 2**m
    p = .1
    G = (0, 2)
    ghz = np.zeros(d)
    ghz[[0,-1]]=2**-.5
    weight=1/7
    rho=(1-weight)*np.eye(d)/d+weight*np.outer(ghz,ghz)
    A=(1-weight)**.5*np.eye(d)/d**.5
    base=((1-weight)/d)**.5
    A+=( (base**2+weight)**.5-base)*np.outer(ghz,ghz)
    one=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
    indices=list(product(range(4),repeat=m))
    w=np.array([(1-p)**x.count(0)*(p/3)**(m-x.count(0)) for x in indices])
    group=np.array([x[G[0]]*4+x[G[1]] for x in indices])
    mats=[]
    for x in indices:
        v=np.array([[1]])
        for i in x:
            v=np.kron(v,one[i])
        mats.append(A@v.T)
    mats=np.array(mats)
    B=np.einsum('e,eij,eik->jk',w,mats,mats.conj()).real
    spec,V=np.linalg.eigh(B)
    high=spec>2/d
    assert sum(high)==1
    P=V[:,high]@V[:,high].T

    def entropy(lam):
        lam=np.asarray(lam)
        ok=lam>1e-14
        return float(-np.sum(lam[ok]*np.log2(lam[ok])))

    def eigentropy(M):
        eigen=np.linalg.eigvalsh((M+M.conj().T)/2)
        assert eigen.min()>-1e-12
        return entropy(eigen)

    def error_equivocation(proj):
        amps=(mats@proj.T).reshape(len(w),-1)
        amps=np.sqrt(w[:,None])*amps
        masses=np.einsum('ej,ej->e',amps,amps.conj()).real
        mass=masses.sum()
        group_p=np.bincount(group,weights=masses,minlength=16)/mass
        # Actual sample space consists of all Pauli errors, including every label.
        gram=amps@amps.conj().T/mass
        se=eigentropy(gram)
        cond=entropy(group_p)-se
        for i,q in enumerate(group_p):
            ix=np.flatnonzero(group==i)
            cond += q*eigentropy(gram[np.ix_(ix,ix)]/q)
        return dict(mass=float(mass), H_XG_given_RB=cond,
                    H_Xall_given_RB=entropy(masses/mass)-se)

    def h2(x):
        return entropy([x,1-x])
    raw=error_equivocation(np.eye(d))
    good=error_equivocation(np.eye(d)-P)
    bad=error_equivocation(P)
    f=bad['mass']
    weighted=(1-f)*good['H_XG_given_RB']+f*bad['H_XG_given_RB']
    assert raw['H_XG_given_RB'] <= weighted+1e-12
    assert weighted-raw['H_XG_given_RB'] <= h2(f)+1e-12
    # H(X_G | RB) = D(E) - D(E_H). Compute E_H directly on the other sites.
    H=[i for i in range(m) if i not in G]
    order=H+list(G)
    R=rho.reshape([2]*(2*m)).transpose(order+[m+i for i in order]).reshape(4,4,4,4)
    marginal=np.trace(R,axis1=1,axis2=3)
    ops=[np.kron(a,b) for a in one for b in one]
    ww=np.array([(1-p,p/3,p/3,p/3)[i]*(1-p,p/3,p/3,p/3)[j]
                 for i,j in product(range(4),repeat=2)])
    E=np.sqrt(np.outer(ww,ww))*np.array([[np.trace(a@marginal@b.conj().T)
                                          for b in ops] for a in ops])
    difference=raw['H_Xall_given_RB']-(entropy(ww)-eigentropy(E))
    assert abs(difference-raw['H_XG_given_RB']) < 1e-11
    return dict(M=m,p=p,GHZ_weight="1/7",cut=list(G),cutoff="2/16",raw=raw,good=good,bad=bad,
                actual_weighted_conditional=weighted,
                information_loss_from_Bob_pinching=weighted-raw['H_XG_given_RB'],
                independent_full_minus_marginal_deficit=difference)


if __name__ == "__main__":
    print(json.dumps(dict(exponent=exponent_certificate(),
                          four_qubit_floating=physical_diagnostic()),indent=2))
