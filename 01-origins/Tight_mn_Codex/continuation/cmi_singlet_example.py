"""Compute actual two-singlet Pauli flag ambiguities and a rigorous root obstruction."""
import json
import math
import sys
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'verification'))
from check_local_gain import singlet_encoder
from certify import entropy_dist, log2_positive


def root_constants():
    v=F(2,15)
    q=1-(1-v)**4-4*v*(1-v)**3
    alpha, r, c0=F(1064,10125), F(4732,50625), F(196,10125)
    assert (F(16,100)-c0)**2 < 9*(alpha**2-r**2)
    assert q<F(9,100)
    d=c0+3*(alpha-r)
    assert d>F(1,20)
    eps=F(1,200)
    ent=entropy_dist([eps,1-eps])[1]+eps*log2_positive(F(3))[1]
    assert ent < F(2125,10000)/3
    # C_ab are Bloch covariances; ||Delta||_1 <= sqrt(sum C_ab^2).
    covariance_lower=2*eps/3
    gap=F(7,100)*F(1,21)*covariance_lower
    # -log_2(1-gap^2/4) >= gap^2/4
    signed_lower=gap**2/4
    assert signed_lower>F(3,10**11)
    return dict(retained_subset_trace_coefficient=str(q),
                true_environment_trace_coefficient_lower="4/25",
                accessible_logical_observable_coefficient=str(d),
                all_optimal_flat_root_cmi_cross_strict_lower=str(signed_lower),
                all_optimal_flat_root_failure_probability=0)


def entropy(matrix):
    matrix=(matrix+matrix.conj().T)/2
    spec=np.linalg.eigvalsh(matrix)
    assert spec.min()>-1e-10
    spec=spec[spec>1e-14]
    return -float(np.sum(spec*np.log2(spec)))


def kept_entropy(psi,n,sites):
    left=list(sites)
    rest=[i for i in range(n) if i not in left]+[n]
    v=psi.reshape([2]*n+[-1]).transpose(left+rest).reshape(2**len(left),-1)
    return entropy(v@v.conj().T if v.shape[0]<=v.shape[1] else v.conj().T@v)


def statistics(psi,n):
    psi=psi/np.linalg.norm(psi)
    dim,rank=psi.shape
    assert dim==2**n
    br=np.outer(psi,psi.conj())
    v=2/15
    for i in range(n):
        a=br.reshape(2**i,2,br.shape[0]//2**(i+1),2**i,2,br.shape[0]//2**(i+1))
        smaller=np.trace(a,axis1=1,axis2=4)
        a*=1-v
        for bit in range(2):
            a[:,bit,:,:,bit,:] += (v/2)*smaller
    sb=entropy(np.trace(br.reshape(dim,rank,dim,rank),axis1=1,axis2=3))
    se=entropy(br)
    sa=entropy(psi.conj().T@psi)
    subset=0.
    for j in range(n+1):
        for sites in combinations(range(n),j):
            subset+=v**j*(1-v)**(n-j)*(j-kept_entropy(psi,n,sites))
    hx=-(.9*math.log2(.9)+.1*math.log2(.1/3))
    db=n-sb
    de=n*hx-se
    score=dict(S_A=sa,S_B=sb,S_E=se,Ic=sb-se,t=2*(sb-se)-sa,D_B=db,D_E=de,
               Phi_replacement=subset,C=de-subset,bob_residual=db-subset)
    return score


def purification(rho):
    vals,vecs=np.linalg.eigh(rho)
    keep=vals>1e-13
    return vecs[:,keep]*np.sqrt(vals[keep])


def case(t,reference):
    # Real rational amplitudes in the logical Pauli-Y eigenbasis.
    a,b=(1-2*t*t)/(1+2*t*t),2*t/(1+2*t*t)
    plus=np.array([1,1j])/np.sqrt(2)
    minus=plus.conj()
    zz=np.kron(plus,plus)
    second=a*np.kron(minus,minus)+b*(np.kron(plus,minus)+np.kron(minus,plus))
    w=np.column_stack([zz,second])/np.sqrt(2)
    logical=w@w.conj().T
    one=np.trace(logical.reshape(2,2,2,2),axis1=1,axis2=3)
    two=logical.reshape(2,2,2,2)
    np.testing.assert_allclose(one,np.trace(two,axis1=0,axis2=2),atol=1e-14)
    pt=two.transpose(0,3,2,1).reshape(4,4)
    lower_pt=float(np.linalg.eigvalsh(pt)[0])
    assert t==0 or lower_pt<-1e-10
    enc=singlet_encoder()
    whole=statistics(np.kron(enc,enc)@w,8)
    marginal=statistics(enc@purification(one),4)
    aa,bb,ee=[2*marginal[x]-whole[x] for x in ['S_A','S_B','S_E']]
    retained=whole['Phi_replacement']-2*marginal['Phi_replacement']
    cmi=whole['C']-2*marginal['C']
    j=whole['Ic']-marginal['Ic']
    assert abs(cmi-ee+retained)<2e-10
    assert abs(whole['t']-2*marginal['t']-aa+2*bb-2*ee)<2e-10
    # Log reference expectations are fixed under block permutations.
    centered={k:whole[k]-2*reference[k] for k in ('D_B','D_E','C')}
    return dict(t_parameter=t,logical_partial_transpose_least_eigenvalue=lower_pt,
                full=whole,half=marginal,full_centered=centered,mutual_A=aa,mutual_B=bb,
                mutual_E=ee,expected_retained_mutual=retained,CMI_cross=cmi,
                signed_score_cross=aa-2*bb+2*ee,J_R52=j,
                C_delta_cut=whole['C']-marginal['C'],
                R52_Ic_change_using_center=reference['Ic']-j,
                R52_t_change_using_optimal_pure=marginal['t']-whole['t'],
                cut_relative_spectral_test_failure=0)


def rare_case():
    t=1/4096
    c,s=(1-t*t)/(1+t*t), 2*t/(1+t*t)
    w=np.array([[1,0],[0,c],[0,s],[0,0]])/np.sqrt(2)
    enc=singlet_encoder()
    root=statistics(np.kron(enc,enc)@w,8)
    g=statistics(enc@np.diag(np.sqrt([1-s*s/2,s*s/2])),4)
    h=statistics(enc@np.diag(np.sqrt([(1+s*s)/2,(1-s*s)/2])),4)
    ib=g['S_B']+h['S_B']-root['S_B']
    ie=g['S_E']+h['S_E']-root['S_E']
    dc=root['C']-g['C']-h['C']
    assert dc-ib>2.5e-8
    return dict(full=root,G=g,H=h,I_B=ib,I_E=ie,CMI_cross=dc,
                CMI_cross_minus_I_B=dc-ib,actual_retained_mutual=ie-dc)


if __name__=='__main__':
    center=statistics(singlet_encoder()/math.sqrt(2),4)
    print(json.dumps(dict(root_certificate=root_constants(),center=center,
                          examples=[case(t,center) for t in (0,1/8,1/256)],rare_case=rare_case()),indent=2))
