"""Exact rational spin-instrument entropy intervals for the coherent non-stabilizer root.

Only the trine x coordinate is approximated, with a proved channel continuity
budget. Realification preserves each Hermitian eigenvalue twice.
"""
import json
import math
from fractions import Fraction as F
from itertools import product
import numpy as np

from certify import entropy_dist, four_spin_dictionary, log2_positive, maps_from_model, matrix_entropy, outward


def add(*intervals):
    return sum(x[0] for x in intervals),sum(x[1] for x in intervals)


def scale(v,x):
    return (v*x[0],v*x[1]) if v>=0 else (v*x[1],v*x[0])


def amplitudes(t):
    a,b=(1-2*t*t)/(1+2*t*t),2*t/(1+2*t*t)
    rr=np.array([1,0,0,-1],dtype=object)*F(1,2)
    ii=np.array([0,1,1,0],dtype=object)*F(1,2)
    vv=np.array([1,0,0,1],dtype=object)
    re=np.column_stack([rr,a*rr+b*vv])
    im=np.column_stack([ii,-a*ii])
    return re,im


def source(re,im,d,r):
    x,y=re.ravel(),im.ravel()
    return ((np.outer(x,x)+np.outer(y,y)).reshape(d,r,d,r)/F(2),
            (np.outer(y,x)-np.outer(x,y)).reshape(d,r,d,r)/F(2))


def instruments(model):
    _,a,r,_=model
    zero,tr0,last=maps_from_model(model)
    nominal=F(math.isqrt(3*(1<<120)),1<<60)
    assert nominal**2<3<(nominal+F(1,1<<60))**2
    tr=[tr0]
    for sign in (-1,1):
        tr.append(np.array([[a+r/2,sign*nominal*r/2],
                            [sign*nominal*r/2,a-r/2]],dtype=object).reshape(2,2,1,1))
    return [zero,*tr,last]


def spectral(re,im,bits=40):
    assert np.array_equal(re,re.T) and np.array_equal(im,-im.T)
    if not im.any():
        return matrix_entropy(re,bits=bits)
    return scale(F(1,2),matrix_entropy(np.block([[re,-im],[im,re]]),bits=bits))


def mapped_entropies(re,im,n,instr,model,bits=40):
    d=2**n
    ref=re.size//d
    s=source(re,im,d,ref)
    eb=ee=(F(0),F(0))
    mass=0
    for labels in product(range(5),repeat=n):
        size=math.prod(instr[k].shape[-1] for k in labels)
        blocks=[np.zeros((size*ref,size*ref),dtype=object) for _ in range(2)]
        for i,j in np.ndindex(d,d):
            m=np.array([[F(1)]],dtype=object)
            for k,label in enumerate(labels):
                off=n-k-1
                m=np.kron(m,instr[label][i>>off&1,j>>off&1])
            for h,block in enumerate(blocks):
                block+=np.kron(m,s[h][i,:,j,:])
        b=[np.trace(block.reshape(size,ref,size,ref),axis1=1,axis2=3) for block in blocks]
        mass+=sum(b[0].diagonal())
        eb=add(eb,spectral(*b,bits=bits))
        ee=add(ee,spectral(*blocks,bits=bits))
    assert mass==1
    _,a,_,c=model
    multiplicity=add(scale(3*n*a,log2_positive(3)),scale(n*c,log2_positive(5)))
    # Two effects have perturbation norm below 2^-60. Up to two channel
    # uses, so total half trace difference below 2^-58 for Bob and RB.
    # S(RB) and S(B) change by < 2^-50 for these dimensions <= 512.
    margin=F(1,1<<50)
    return [add(e,multiplicity,(-margin,margin)) for e in (eb,ee)]


def main():
    t=F(1,8)
    model=four_spin_dictionary(F(1,10))
    instr=instruments(model)
    re,im=amplitudes(t)
    sb,se=mapped_entropies(re,im,2,instr,model)
    mb,me=mapped_entropies(re,im,1,instr,model)
    # The rest of the original input together with R purifies the one-block marginal.
    rb=source(re,im,2,4)
    ma=spectral(*(np.trace(a,axis1=1,axis2=3) for a in rb))
    full_ic=add(sb,scale(-1,se)); half_ic=add(mb,scale(-1,me))
    full_t=add(scale(2,full_ic),(-1,-1))
    half_t=add(scale(2,half_ic),scale(-1,ma))
    ia=add(scale(2,ma),(-1,-1))
    ib=add(scale(2,mb),scale(-1,sb))
    ie=add(scale(2,me),scale(-1,se))
    v=F(2,15)
    q=1-(1-v)**4-4*v*(1-v)**3
    strict_cmi=ie[0]-q*q*ia[1]
    assert strict_cmi>F('0.0147') and full_t[0]>F('0.17400662')
    # Two-qubit partial-transpose determinant in the real logical-Y basis.
    a,b=(1-2*t*t)/(1+2*t*t),2*t/(1+2*t*t)
    # Compute the determinant directly over rational numbers.
    data=np.array([[1,0,0,0],[0,b*b,b*b,a*b],[0,b*b,b*b,a*b],[0,a*b,a*b,a*a]],dtype=object)/F(2)
    pt=data.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
    from itertools import permutations
    det=sum((-1)**sum(I[i]>I[j] for i in range(4) for j in range(i+1,4))*
            math.prod(pt[i,I[i]] for i in range(4)) for I in permutations(range(4)))
    assert det<0
    return dict(t_parameter=str(t),exact_partial_transpose_determinant=str(det),
                full_t=outward(full_t,10),half_t=outward(half_t,10),
                I_A=outward(ia,10),I_B=outward(ib,10),I_E=outward(ie,10),
                CMI_cross_lower_using_all_retained_subsets=outward((strict_cmi,)*2,10)[0],
                J_R52=outward(add(full_ic,scale(-1,half_ic)),10),
                R52_signed_change_pure_replacement=outward(add(half_t,scale(-1,full_t)),10))


def rare_amplitude():
    t=F(1,4096)
    c,s=(1-t*t)/(1+t*t), 2*t/(1+t*t)
    eps=s*s
    re=np.array([[1,0],[0,c],[0,s],[0,0]],dtype=object)
    im=np.zeros(re.shape,dtype=object)
    model=four_spin_dictionary(F(1,10))
    instr=instruments(model)
    sb,se=mapped_entropies(re,im,2,instr,model,bits=54)
    mb,me=mapped_entropies(re,im,1,instr,model,bits=54)
    flip=re.reshape(2,2,2).transpose(1,0,2).reshape(4,2)
    hb,he=mapped_entropies(flip,im,1,instr,model,bits=54)
    sa=entropy_dist([eps/2,1-eps/2])
    sh=entropy_dist([(1+eps)/2,(1-eps)/2])
    ia=add(sa,sh,(-1,-1))
    ib=add(mb,hb,scale(-1,sb))
    ie=add(me,he,scale(-1,se))
    excess=add(ie,scale(-1,ib))
    q=F(1496,16875)
    net=excess[0]-q*q*ia[1]
    assert net>F(20,10**9)
    ic=add(sb,scale(-1,se))
    ic_h=add(hb,scale(-1,he))
    score=add(scale(2,ic),(-1,-1))
    delta=add(scale(2,ic_h),scale(-1,sh),scale(-1,score))
    return dict(t=str(t),epsilon=str(eps),I_A=outward(ia,13),I_B=outward(ib,13),
                I_E=outward(ie,13),I_E_minus_I_B=outward(excess,13),
                CMI_cross_minus_I_B_strict_lower=outward((net,net),13)[0],
                total_t=outward(score,13),replace_G_by_pure_t_change=outward(delta,13),
                full_success_probability=1)


if __name__=='__main__':
    print(json.dumps(dict(coherent_tilt=main(),rare_amplitude=rare_amplitude()),indent=2))
