"""Certify the original noise rate, the finite-block transfer and physical hybrid examples.

Run from any directory with Python 3 and NumPy. The witnesses and decisions
use integer or rational intervals. No optimizer is needed to reproduce them.
"""
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from balanced_cut import conditional_g, rational_instrument
from certify import (entropy_dist, four_spin_dictionary, log2_positive, log_int,
                     matrix_entropy, outward, sqrt_bounds)
from regrouping import add, entropy_pauli, exact, length_dependent_floor, scale


P = F(1, 10)
HASHING = add(exact(1), scale(-1, entropy_pauli(P)))


def certify_frame(m, basis, multiplicity):
    """Exact degrading isometry; shrink a rational basis to a POVM and keep the remainder."""
    n = len(m)
    eye = np.eye(n, dtype=object)
    labels = np.arange(n) // multiplicity
    assert n == 4*multiplicity and basis.shape == m.shape == (n, n)
    for i, j in np.ndindex(n, n):
        x, y = labels[i], labels[j]
        sign = -1 if x and y and x != y else 1
        assert m[i, j] == sign*m[j, i]
    gram = m @ m.T
    gram = gram / gram.trace()
    pinched = (labels[:, None] == labels[None, :])*gram
    raw_capacity = add(exact(1), matrix_entropy(gram, bits=65), scale(-1, matrix_entropy(pinched, bits=65)))
    excess_norm = max(sum(abs(x) for x in row) for row in basis @ basis.T-eye)
    h = 1+excess_norm
    # Row mass of the failed measurement, returned with the identity correction.
    joint = (m @ basis)**2/(h*(m*m).sum())
    failed = gram.diagonal()-joint.sum(axis=1)
    assert min(failed) >= 0
    recovered = [F(0) for _ in range(4)]
    for i, j in np.ndindex(n, n):
        recovered[labels[i]^labels[j]] += joint[i, j]
    for i in range(n):
        recovered[labels[i]] += failed[i]
    assert sum(recovered) == 1 and min(recovered) >= 0
    error = 1-recovered[0]
    assert 0 < error < F(1, 4)
    if error <= P:
        extra_noise = (P-error)/(1-F(4, 3)*error)
        assert error+extra_noise-F(4, 3)*error*extra_noise == P
        id_fraction = 0
        cost = raw_capacity
    else:
        extra_noise = 0
        id_fraction = 1-P/error
        assert (1-id_fraction)*error == P
        cost = add(exact(id_fraction),scale(1-id_fraction,raw_capacity))
    # An independent matrix check on an operator basis of the input qubit.
    a = np.asarray(m, dtype=float)
    a /= np.linalg.norm(a)
    paulis = [np.eye(2), np.array([[0,1],[1,0]]), np.array([[0,-1j],[1j,0]]), np.diag([1,-1])]
    ops = [paulis[i] for i in labels]
    largest_error = 0.
    for r in paulis:
        comp = np.array([[a[i]@a[j]*np.trace(ops[j]@ops[i]@r) for j in range(n)] for i in range(n)])
        deg = np.array([[sum(a[k,i]*a[k,j]*np.trace(ops[i]@ops[k]@r@ops[k]@ops[j])
                             for k in range(n)) for j in range(n)] for i in range(n)])
        largest_error = max(largest_error, float(np.linalg.norm(comp-deg)))
    assert largest_error < 1e-12
    return cost, dict(capacity_interval=outward(cost), relative_to_hashing=outward(add(cost,scale(-1,HASHING))),
                      probability_before_twirl=[outward(exact(x),14) for x in recovered],
                      error_after_twirl=outward(exact(error),14),
                      measurement_failure=outward(exact(sum(failed)),15),
                      extra_noise=outward(exact(extra_noise),14), identity_fraction=outward(exact(id_fraction),14),
                      floating_degrader_residual=largest_error)


def frames():
    a, b, c = 888243823, 185209083, 41667267
    m = np.array([[a,b,b,b],[b,c,0,0],[b,0,c,0],[b,0,0,c]],dtype=object)*F(1)
    z = F(106632,10**6)
    co, si = (1-3*z*z)/(1+3*z*z), 2*z/(1+3*z*z)
    o = np.eye(4,dtype=object)*F(1)
    o[0,0], o[0,1:], o[1:,0] = co, si, si
    o[1:,1:] -= (1+co)/3
    assert np.array_equal(o@o.T, np.eye(4,dtype=object))
    u4, report4 = certify_frame(m,o,1)
    witness = json.loads(Path(__file__).with_name('rate_frame.json').read_text())
    unit = F(1,witness['denominator'])
    m = np.array(witness['amplitudes'],dtype=object)*unit
    o = np.array(witness['measurement_columns'],dtype=object)*unit
    upper, report = certify_frame(m,o,witness['multiplicity'])
    assert upper[1] < u4[0] < F('0.411850213')
    assert upper[1] < F('0.411011113149') and upper[1]-HASHING[0] < F('0.038502956810')
    return upper, dict(simple_four_flags=report4, mixed_flags=report)


def general_rate_upper():
    """Check both clone channels on four matrix units and the interpolation weights."""
    # Integer amplitudes of the symmetric cloner, in units of 1/sqrt(6).
    cloner = np.zeros((2, 2, 2, 2), dtype=np.int64)
    for bit in (0, 1):
        cloner[bit, bit, bit, bit] = 2
        cloner[0, 1, 1-bit, bit] = cloner[1, 0, 1-bit, bit] = 1
    matrix = cloner.reshape(8, 2)
    assert np.array_equal(matrix.T @ matrix, 6*np.eye(2, dtype=np.int64))
    for i, j in np.ndindex(2, 2):
        left, right = cloner[:, :, :, i], cloner[:, :, :, j]
        target = np.eye(2, dtype=np.int64)*(i == j)
        target[i, j] += 4
        assert np.array_equal(np.einsum('abc,dbc->ad', left, right), target)
        assert np.array_equal(np.einsum('abc,adc->bd', left, right), target)
    upper = F('0.411011113149')
    examples = {}
    for p in (F(1, 20), P, F(3, 20), F(1, 5), F(1, 4)):
        endpoint = F(0) if p < P else F(1, 4)
        weight = (p-endpoint)/(P-endpoint)
        assert 0 <= weight <= 1 and weight*P+(1-weight)*endpoint == p
        rate = weight*upper+(1-weight)*int(endpoint == 0)
        examples[str(p)] = outward(exact(rate))[1]
    return examples


def hash_floor(n):
    """Select a rational error cutoff by a small grid and certify a singlet code at this length."""
    best = length_dependent_floor(n,P)[1]
    chosen = None
    # Grid choices are immaterial to rigor. The type count, dimension floor and both failure bounds below are exact.
    logn = n.bit_length()
    grid_scale = math.isqrt(n*logn)
    for m in range(4,25):
        cutoff = P+F(max(1,grid_scale*m//32),n)
        if cutoff >= F(3,4):
            continue
        kl = add(scale(cutoff,log2_positive(cutoff/P)),
                 scale(1-cutoff,log2_positive((1-cutoff)/(1-P))))
        exp_tail = math.floor(n*kl[0])
        if exp_tail < 2:
            continue
        tail = F(1,2**exp_tail)
        # d_n >= 2^n/(n+1)^2, Hamming ball cardinality <= 2^(n H_4(cutoff)).
        available = math.floor(n*(1-entropy_pauli(cutoff)[1]))
        for exp_code in range(4,2*logn+1):
            k = available-2*logn-2*exp_code
            e = tail+F(1,2**exp_code)
            if k<=0 or e>=F(1,2):
                continue
            # h2(e) <= 1; the strict inequality e>0 is harmless at this step.
            score = k-2-4*k*e
            if score>best:
                best=score
                chosen=dict(cutoff=str(cutoff), logical_qubits=k, error_upper=str(e),
                            tail_exponent=exp_tail, code_exponent=exp_code)
    return best,chosen


def coding_cost(n,k):
    """Rational upper enclosure for C(n,k) in the transfer theorem."""
    L = n//k
    assert n%2==0 and L>=6
    # The dyadic rational square-root helper below allows arguments above 1.
    def root_upper(x):
        unit = 2**50
        return F(math.isqrt(x.numerator*unit**2//x.denominator)+1,unit)
    ln_n, ln_l = log_int(n+1)[1], log_int(L+1)[1]
    log_n, log_l = log2_positive(n+1)[1], log2_positive(L+1)[1]
    spin = min(n,14*min(n//2,math.ceil(root_upper(2*n*ln_n)))+6+12*log_n)
    x=2*ln_l
    eps=(2*k+2)*(2*root_upper(x/L)+x/L)
    bins=k*L+2*(L+1).bit_length()+2
    return (spin+n-k*L+2*L*eps+log2_positive(4*bins)[1]+4*log_l+3+F(52*k*L,(L+1)**2))/n


def pauli_checks():
    a,b=1-P,P/3
    eta=a-b
    nu=2*sqrt_bounds(a*b,bits=80)[1]+2*b
    ln2=log_int(2)[1]
    radial=eta**2/(2*ln2)-nu
    assert radial>0 and nu<eta**6 and nu**2*(2*ln2)**5<1
    weights,alpha,beta,p2=four_spin_dictionary(P)
    p0=sum(weights)
    w=[v/p0 for v in weights]
    overlap=[]
    for i in (1,2,3):
        j,k=sorted({1,2,3}-{i})
        overlap.append(2*sqrt_bounds(w[0]*w[i])[1]+2*sqrt_bounds(w[j]*w[k])[1])
    shrink=min(2*(w[0]+v)-1 for v in w[1:])
    singlet_radial=p0*(shrink**2/2-max(overlap))/ln2-3*alpha*sqrt_bounds(1-(beta/alpha)**2)[1]-p2
    assert shrink>0 and singlet_radial>F(15,100)
    def binary_radius(r):
        return entropy_dist([(1+r)/2,(1-r)/2])
    r=1-F(2,2**15)
    lo,hi=sqrt_bounds(eta**2+4*a*b*r*r,bits=90)
    w=a+b
    se=add(entropy_dist([w,1-w]),scale(1-w,binary_radius(r)),
           scale(w,(binary_radius(hi/w)[0],binary_radius(lo/w)[1])))
    bias_ic=add(binary_radius(eta*r),scale(-1,se))
    # A five-site code with two overlapping Z parity checks.
    checks=((0,1,2),(2,3,4))
    generators=[sum(2<<(2*i) for i in sites) for sites in checks]  # represent Z by binary label 2
    group=(0,generators[0],generators[1],generators[0]^generators[1])
    cosets={}; syndrome=[F(0)]*4
    for e in range(4**5):
        weight=sum(bool((e>>(2*i))&3) for i in range(5))
        prob=a**(5-weight)*b**weight
        key=min(e^g for g in group)
        cosets[key]=cosets.get(key,0)+prob
        syn=sum((sum((e>>(2*i))&1 for i in sites)%2)<<j for j,sites in enumerate(checks))
        syndrome[syn]+=prob
    assert sum(cosets.values())==sum(syndrome)==1
    enhancement=add(scale(5,entropy_pauli(P)),scale(-1,entropy_dist(cosets.values())),
                    exact(-2),entropy_dist(syndrome))
    assert bias_ic[1]<-F(8,10**6) and enhancement[1]<0
    return dict(one_site_radial_gap_coefficient_lower=outward(exact(radial))[0],
                four_spin_radial_gap_coefficient_lower=outward(exact(singlet_radial))[0],
                biased_input_Ic=outward(bias_ic,15),private_rate_lower=outward(add(HASHING,scale(-1,bias_ic)))[0],
                overlapping_five_site_Ic_minus_hash=outward(enhancement))


def instrument_entropies(maps, source, uses):
    """Return S(B),S(BR) of the direct sum of output blocks for a two-dimensional reference."""
    d=2**uses
    rho=source.reshape(d,2,d,2)
    sb=se=exact(0)
    mass=F(0)
    words=list(itertools.product((0,1),repeat=uses))
    for branches in itertools.product(maps,repeat=uses):
        n=math.prod(b.shape[-1] for b in branches)
        rb=np.zeros((2*n,2*n),dtype=object)
        for i,j in np.ndindex(d,d):
            out=np.array([[F(1)]],dtype=object)
            for u,b in enumerate(branches):
                out=np.kron(out,b[words[i][u],words[j][u]])
            rb+=np.kron(out,rho[i,:,j,:])
        bob=np.trace(rb.reshape(n,2,n,2),axis1=1,axis2=3)
        mass+=np.trace(bob)
        sb=add(sb,matrix_entropy(bob,bits=68));se=add(se,matrix_entropy(rb,bits=68))
    assert mass==1
    return sb,se


def hybrid_example(maps,z):
    """The second environment is a physical context for the first block."""
    x,y=(1-z*z)/(1+z*z),2*z/(1+z*z)
    v=[np.array([x,j*y],dtype=object) for j in (1,-1)]
    init=np.zeros((2,2,2),dtype=object)
    for i in range(2):
        init[i,:,i]=v[i]
    def pure(t):
        return np.outer(t.ravel(),t.ravel())*F(1,2)
    sb, env_joint=instrument_entropies(maps,pure(init),2)
    b1,env1=instrument_entropies(maps,pure(np.eye(2,dtype=object)),1)
    i1=add(b1,scale(-1,env1))
    gain=add(env1,scale(-1,env_joint))
    total=F(0)
    for b in maps:
        for i in (0,1):
            assert np.array_equal(b[i,i],np.diag(np.diag(b[i,i])))
        for f,g in zip(np.diag(b[0,0]),np.diag(b[1,1])):
            w=(f+g)/2
            if w==0: continue
            q=f/(f+g);total+=w
            # Contract the sole off-diagonal coefficient in the posterior purification.
            r=sqrt_bounds(q*(1-q),bits=85)[0]
            joint=np.zeros((2,2,2,2),dtype=object)
            for i,j in np.ndindex(2,2):
                prob=(q if i==0 else 1-q) if i==j else r
                joint[:,i,:,j]=prob*np.outer(v[i],v[j])
            _,post=instrument_entropies(maps,joint,1)
            gain=add(gain,scale(w,post))
    assert total==1
    # Include both the trine approximation and the contracted posterior purification.
    delta=F(1,2**78)
    err=5*(8*delta+conditional_g(delta)[1])
    def padded(a):return a[0]-err,a[1]+err
    gain=padded(gain)
    total_ic=padded(add(sb,scale(-1,env_joint)))
    return dict(half_angle=str(z),context_excess=outward(gain,15),first_unconditional_Ic=outward(padded(i1)),
                two_blocks_Ic=outward(total_ic),flat_t=outward(add(scale(2,total_ic),exact(-1))))


def main():
    u,frame_report=frames()
    physical=np.zeros((2,2,2,2),dtype=object)
    for i,j in np.ndindex(2,2):
        physical[i,j,i,j]=1-F(4,3)*P
        if i==j: physical[i,j]+=F(2,3)*P*np.eye(2,dtype=object)
    example=hybrid_example([physical],F(1,512))
    singlet=hybrid_example(rational_instrument(four_spin_dictionary(P),88),F(1,32768))
    assert F(example['context_excess'][0])>F(1,10**6)
    assert F(singlet['context_excess'][0])>0
    finite={}
    for n in (65536,2**22,2**30,2**48):
        a,witness=hash_floor(n)
        finite[str(n)]=dict(singlet_score_rate_lower=outward(exact(a/n))[0],coding_witness=witness,
                            full_tail_upper=outward(add(u,exact(-a/n)))[1])
    bridge={f'{n},{k}':outward(exact(coding_cost(n,k)))[1]
            for n,k in ((2**30,32),(2**40,64),(2**48,256),(2**60,1024))}
    print(json.dumps(dict(p=str(P),hashing=outward(HASHING),frames=frame_report,general_rate_upper=general_rate_upper(),finite_blocks=finite,
                          pauli_comparison=pauli_checks(),
                          transfer_cost=bridge,physical_pair=example,singlet_pair=singlet),indent=2))


if __name__=='__main__':
    main()
