"""Rational two-site signal and three physically distinguishable basis pointers."""
from fractions import Fraction as F
import json
import numpy as np
from interior_flags import entropy_interval
from certify import entropy_dist
from four_site import outward
from itertools import product


def channel(rho, position, n, eta=F(13,15)):
    size=1<<n
    mask=1<<(n-1-position)
    out=rho*eta
    for i,j in product(range(size),repeat=2):
        if (i^j)&mask: continue
        i0=i&~mask
        j0=j&~mask
        out[i,j]+=(1-eta)*(rho[i0,j0]+rho[i0|mask,j0|mask])/2
    return out


def trace_first(rho):
    d=len(rho)//2
    return rho[:d,:d]+rho[d:,d:]


def reduce_last(rho):
    return rho[::2,::2]+rho[1::2,1::2]


def entropy(a):
    if a.ndim==1:
        return entropy_dist(a.tolist())
    z,_=entropy_interval(a)
    return z


def add(a,b):
    return (a[0]+b[0],a[1]+b[1])


def sub(a,b):
    return (a[0]-b[1],a[1]-b[0])


def singlet_coefficient():
    # v0 is the product of two pair singlets, v1/sqrt(3) its triplet-triplet partner.
    v0=np.zeros(16,dtype=object)
    v1=np.zeros(16,dtype=object)
    for i,sign in [(5,1),(6,-1),(9,-1),(10,1)]:
        v0[i]=F(sign,2)
        v1[i]=F(-1,2)
    v1[3]=v1[12]=1
    assert v0@v0==1 and v1@v1==3 and v0@v1==0
    b0=np.outer(v0,v0)
    cross=np.outer(v1,v0)
    for site in range(4):
        b0=channel(b0,site,4)
        cross=channel(cross,site,4)
    # Tr outside supp(E_0) of the environment of the other orthogonal codeword.
    # W_b^* W_a is the transpose/conjugate of the corresponding physical B block.
    work=np.concatenate([b0,cross.T],axis=1)
    for i in range(16):
        pivot=work[i,i]
        assert pivot>0
        work[i,:]=work[i,:]/pivot
        for j in range(16):
            if j!=i:
                work[j,:]=work[j,:]-work[j,i]*work[i,:]
    coeff=1-np.trace(cross@work[:,16:])/3
    assert 0<coeff<1
    return coeff


def main():
    t=F(1,10000)
    q=t*t/(1+t*t)
    psi=np.array([1,t,0,0,0,0,1,-t],dtype=object)
    rb=channel(channel(np.outer(psi,psi)/(2+2*t*t),1,3),2,3)
    pd=np.array([1,0,0,t],dtype=object)
    rh=channel(np.outer(pd,pd)/(1+t*t),1,2)
    bob=trace_first(rb)
    h4=entropy_dist([F(9,10)]+[F(1,30)]*3)
    e_h=entropy(rh)
    s0=entropy_dist([F(14,15),F(1,15)])
    chi=sub(e_h,s0)
    ie=sub(add(h4,e_h),entropy(rb))
    ib=sub(add((F(1),F(1)),entropy(trace_first(bob))),entropy(bob))
    pointer_length=512
    # Two independent repetitions: nu>0.41, and 2exp(-512*.41^2/2)<2^-57.
    # ln(2)<0.7 certifies e^-42 <2^-60.
    assert pointer_length*F(41,100)**2/2 > 60*F(7,10)
    # h2(e)+e <= e log2(1/e)+3e <= 62/2^59 for e<=2^-59.
    penalty=F(62,2**59)
    signed_actual=(ie[0]-ib[1]-penalty,ie[1]-ib[0]+penalty)
    classical_upper=chi[1]/3
    assert signed_actual[0]>classical_upper>0
    coeff=singlet_coefficient()
    return dict(t=str(t),q=str(q),repeat_length_per_pointer_bit=pointer_length,
                four_spin_environment_slope=str(coeff),four_spin_slope_interval=outward(coeff),
                pointer_fano_penalty_upper=outward(penalty,17)[1],
                ideal_pointer_environment_MI=outward(ie),
                ideal_pointer_Bob_MI=outward(ib),weak_environment_Holevo=outward(chi),
                every_local_POVM_external_gain_upper=outward(classical_upper)[1],
                true_cross_Ic_gain_lower=outward(signed_actual[0])[0],
                true_cross_Ic_minus_all_measurement_credit_lower=
                    outward(signed_actual[0]-classical_upper)[0])


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
