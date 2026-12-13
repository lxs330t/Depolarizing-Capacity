"""All-input finite singlet converses at lengths 4, 6 and 8.

Only the eigensolver hints are floating; acceptance uses bounded int64
products, Python integers, rational entropy and continuity estimates.
"""
import itertools
import json
import math
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

import numpy as np

from balanced_cut import conditional_g
from certify import entropy_dist, outward
from regrouping import add, entropy_pauli, exact, scale


@lru_cache(maxsize=3)
def singlet_numerator(n):
    m=n//2
    mult=math.comb(n,m)//(m+1)
    base=math.lcm(*(math.comb(m,j) for j in range(m+1)))
    dim=2**n
    rho=np.zeros((dim,dim),dtype=np.int64)
    zero_m=[i for i in range(dim) if i.bit_count()==m]
    for x,y in itertools.product(zero_m,repeat=2):
        j=(x^y).bit_count()//2
        rho[x,y]=(-1)**j*base//math.comb(m,j)
    den=base*(m+1)*mult
    assert rho.trace()==den
    return rho,den


def dephasing_outputs(counts):
    """Exact Bob and environment numerators in a product Pauli eigenbasis."""
    n=sum(counts); dim=2**n
    rho, den=singlet_numerator(n)
    z2=np.zeros((2,2),dtype=np.int64); ident=np.eye(2,dtype=np.int64)
    transforms=[(np.array([[1,1],[1,-1]]),z2),
                (np.array([[1,0],[1,0]]),np.array([[0,-1],[0,1]])),(ident,z2)]
    u=np.array([[1]],dtype=np.int64);v=np.array([[0]],dtype=np.int64)
    for count,(a,b) in zip(counts,transforms):
        for _ in range(count):
            u,v=np.kron(u,a)-np.kron(v,b),np.kron(u,b)+np.kron(v,a)
    normal=2**(counts[0]+counts[1])
    assert np.array_equal(u@u.T+v@v.T,normal*np.eye(dim,dtype=np.int64))
    assert not (v@u.T-u@v.T).any()
    assert (4*dim**2*int(abs(rho).max()))<2**60
    real=u@rho@u.T+v@rho@v.T
    imag=v@rho@u.T-u@rho@v.T
    den*=normal
    assert real.trace()==den and not imag.diagonal().any()
    x=np.arange(dim)
    h=x[:,None]^x
    weights=np.array([i.bit_count() for i in range(dim)])
    factors=4**weights*5**(n-weights)
    assert max(int(abs(real).max()),int(abs(imag).max()))*int(factors.max())<2**60
    bob=(real*factors[h],imag*factors[h],den*5**n)
    # Diagonal characteristic function of the input in the flagged eigenbasis.
    fourier=(-1)**weights[x[:,None]&x]
    mu=fourier@real.diagonal()
    amp=3**(n-weights)
    assert int(amp.max())**2*int(abs(mu).max())<2**60
    env=(amp[:,None]*mu[h]*amp,np.zeros_like(real),den*10**n)
    return bob,env


def rounded_integers(a,den,grid):
    # Python integers avoid overflow when scaling an exact rational entry.
    return np.array((a.astype(object)*grid+den//2)//den,dtype=np.int64)


def float_hint_entropy(real,imag,den):
    d=len(real);grid=2**44
    assert real.trace()==den and np.array_equal(real,real.T) and np.array_equal(imag,-imag.T)
    lam,vec=np.linalg.eigh((real.astype(float)+1j*imag.astype(float))/float(den))
    diag=np.maximum(0,np.rint(grid*lam).astype(np.int64))
    diag[np.argmax(diag)]+=grid-int(diag.sum())
    assert min(diag)>=0 and diag.sum()==grid
    a,b=rounded_integers(real,den,grid),rounded_integers(imag,den,grid)
    v,w=np.rint(grid*vec.real).astype(np.int64),np.rint(grid*vec.imag).astype(np.int64)

    def bounded_rows(c,f):
        return all(sum(int(x)**2+int(y)**2 for x,y in zip(row,col))<4*grid**2
                   for row,col in zip(c,f))

    assert bounded_rows(a,b) and bounded_rows(v.T,w.T)
    limb=2**22

    def split(c):
        hi,lo=np.divmod(c,limb)
        assert int(abs(hi).max())<=2*limb and int(abs(lo).max())<limb
        return hi,lo

    def mul(c,f):
        hi,lo=c; gh,gl=f
        assert 4*d*limb**2<2**63
        leading=(hi@gh).astype(object)*limb
        middle=leading+(hi@gl)+(lo@gh)
        return middle*limb+(lo@gl)

    vh,wh=split(v),split(w)
    vt,wt=tuple(x.T for x in vh),tuple(x.T for x in wh)
    ah,bh=split(a),split(b)
    # Each short dot product fits in int64. Higher binary places are recombined in Python integers.
    gr=mul(vt,vh)+mul(wt,wh)-grid**2*np.eye(d,dtype=object)
    gi=mul(vt,wh)-mul(wt,vh)
    rr=mul(ah,vh)-mul(bh,wh)-v.astype(object)*diag
    ri=mul(ah,wh)+mul(bh,vh)-w.astype(object)*diag

    def norm_up(c,f):
        t=sum(int(x)**2 for x in c.flat)+sum(int(x)**2 for x in f.flat)
        return F(math.isqrt(t)+1,grid**2)

    ortho=norm_up(gr,gi); residual=norm_up(rr,ri)
    grid_error=F(d,grid)
    assert ortho<F(1,10) and grid_error<1
    # Compare to the unitary polar factor of (v+iw)/grid.
    frob=grid_error+3*ortho+residual
    sqrt_d_upper=math.isqrt(d-1)+1
    delta=F(sqrt_d_upper,2)*frob
    assert delta<F(1,100)
    h=entropy_dist([F(int(z),grid) for z in diag])
    err=delta*(d-1).bit_length()+conditional_g(delta)[1]
    return (h[0]-err,h[1]+err),delta


def finite_upper(n):
    branches=[]; total=exact(0); count=0; radius=F(0)
    for i in range(n+1):
        for j in range(i,n+1):
            k=n-i-j
            if k<j:continue
            labels=(i,j,k)
            times=math.factorial(n)//math.prod(math.factorial(v) for v in labels)
            times*=len(set(itertools.permutations(labels)))
            bob,env=dephasing_outputs(labels)
            sb,eb=float_hint_entropy(*bob); se,ee=float_hint_entropy(*env)
            ic=add(sb,scale(-1,se))
            total=add(total,scale(F(times,3**n),ic))
            branches.append(dict(axis_counts=labels,multiplicity=times,ic=outward(ic,8)))
            count+=times; radius=max(radius,eb,ee)
    assert count==3**n
    hashing=add(exact(1),scale(-1,entropy_pauli(F(1,10))))
    missing=add(hashing,scale(-F(1,n),total))
    return total,dict(length=n,all_singlet_inputs_upper=outward(total)[1],
                      extension_uniform_input_ic=outward(total),max_spectrum_trace_radius=outward(exact(radius),10)[1],
                      original_capacity_minus_fixed_block_capacity_per_site_lower=outward(missing)[0],
                      axis_patterns=branches)


def valence_basis():
    """Integer product-singlet columns for all noncrossing matchings of eight positions."""
    def matchings(group):
        if not group:
            yield ()
            return
        for j in range(1,len(group),2):
            for left in matchings(group[1:j]):
                for right in matchings(group[j+1:]):
                    yield ((group[0],group[j]),)+left+right
    pairs=list(matchings(tuple(range(8))))
    assert len(pairs)==14
    cols=np.zeros((256,14),dtype=np.int64)
    for j,links in enumerate(pairs):
        for word in range(256):
            factors=[((word>>b)&1)-((word>>a)&1) for a,b in links]
            cols[word,j]=math.prod(factors)
    return cols


def eight_spin_code():
    payload=json.loads(Path(__file__).with_name('singlet8_code.json').read_text())
    basis=valence_basis().astype(object)
    u=basis@np.array(payload['real_coefficients'],dtype=object)
    v=basis@np.array(payload['imag_coefficients'],dtype=object)
    rank=u.shape[1]
    trace=int((u*u+v*v).sum())
    gram_r=rank*(u.T@u+v.T@v)-trace*np.eye(rank,dtype=object)
    gram_i=rank*(u.T@v-v.T@u)
    square=sum(int(z)**2 for z in gram_r.flat)+sum(int(z)**2 for z in gram_i.flat)
    delta=F(math.isqrt(square)+1,trace)
    assert rank==4 and delta<F(1,10**9)
    def noise_num(a):
        for site in range(8):
            left,right=2**site,rank*2**(7-site)
            block=a.reshape(left,2,right,left,2,right)
            reduced=np.trace(block,axis1=1,axis2=4)
            block*=13
            for bit in (0,1):
                block[:,bit,:,:,bit,:]+=reduced
        return a
    x,y=u.ravel(),v.ravel()
    real=noise_num(np.outer(x,x)+np.outer(y,y))
    imag=noise_num(np.outer(y,x)-np.outer(x,y))
    den=trace*15**8; total=0; ic=exact(0); max_radius=F(0)
    for wt in range(9):
        ix=np.array([i*rank+r for i in range(256) if i.bit_count()==wt for r in range(rank)])
        er,ei=real[np.ix_(ix,ix)],imag[np.ix_(ix,ix)]
        mass=int(er.trace())
        if not mass:continue
        total+=mass
        d=len(ix)//rank
        br=np.trace(er.reshape(d,rank,d,rank),axis1=1,axis2=3)
        bi=np.trace(ei.reshape(d,rank,d,rank),axis1=1,axis2=3)
        sb,r1=float_hint_entropy(br,bi,mass);se,r2=float_hint_entropy(er,ei,mass)
        max_radius=max(max_radius,r1,r2)
        ic=add(ic,scale(F(mass,den),add(sb,scale(-1,se))))
    assert total==den
    # Polar normalization preserves the original singlet support and makes this a flat rank-four competitor.
    continuity=2*(4*delta+conditional_g(delta)[1])
    lower=2*ic[0]-2-continuity
    assert lower>F("0.31366560")
    return dict(flat_rank=rank,polar_purification_trace_distance=outward(exact(delta),15)[1],
                physical_max_spectrum_trace_radius=outward(exact(max_radius),10)[1],
                raw_coherent_info=outward(ic),certified_flat_score_lower=outward(exact(lower))[0])


if __name__=='__main__':
    print(json.dumps(dict(finite_upper=[finite_upper(n)[1] for n in (4,6,8)],eight_spin_code=eight_spin_code()),indent=2))
