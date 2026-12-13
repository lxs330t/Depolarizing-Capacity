"""Pull the [22] Schur-register observables back to one actual four-spin singlet."""
from fractions import Fraction as F
from itertools import permutations, product
from functools import lru_cache
import argparse
import json

from cmi_schur import CHARACTERS, CLASSES, cycle_type, pauli_action

GROUP = list(permutations(range(4)))
IDENTITY = tuple(range(4))
DIMER = {5:1, 6:-1, 9:-1, 10:1}
TRIPLET = {3:2, 12:2, 5:-1, 6:-1, 9:-1, 10:-1}
BASIS = (DIMER, TRIPLET)
NORMS = (4, 12)

def mul(g, h):
    return tuple(g[h[i]] for i in range(4))

def inv(g):
    return tuple(g.index(i) for i in range(4))

@lru_cache(None)
def basis_action(g):
    # The label of the ket after sending site i to site g[i].
    return [sum(((b>>(3-i))&1) << (3-g[i]) for i in range(4)) for b in range(16)]

def representation(g):
    labels = basis_action(g)
    return tuple(tuple(F(sum(row.get(labels[b],0)*x for b,x in col.items()), n)
                       for col in BASIS) for n,row in zip(NORMS,BASIS))

def matmul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))

def difference(a,b):
    return tuple(tuple(x-y for x,y in zip(row,other)) for row,other in zip(a,b))

def ratio(a,b):
    values={x/y for r,t in zip(a,b) for x,y in zip(r,t) if y}
    assert len(values)==1 and all(y or x==0 for r,t in zip(a,b) for x,y in zip(r,t))
    return next(iter(values))

def physical_pullbacks(p):
    # E*(U_g) = K*(U_{g^-1}) D_g. Use integer Pauli actions throughout.
    one_prob = p.denominator * 3
    numer = (3*(p.denominator-p.numerator),)+(p.numerator,)*3
    words=[]
    for e in product(range(4), repeat=4):
        from_weight=1
        for k in e:
            from_weight*=numer[k]
        phase_vectors = [pauli_action(ket, e) for ket in BASIS]
        words.append((from_weight, phase_vectors))
    result={}
    for g in GROUP:
        labels=basis_action(inv(g))
        data=[[0,0],[0,0]]
        for weight,vecs in words:
            for i,row in enumerate(vecs):
                for j,col in enumerate(vecs):
                    data[i][j]+=weight*sum(row[labels[b]][0]*rr+row[labels[b]][1]*ii for b,(rr,ii) in enumerate(col))
        matrix=tuple(tuple(F(entry,one_prob**4*NORMS[i]) for entry in row)
                     for i,row in enumerate(data))
        result[g]=matmul(matrix,representation(g))
    return result

def schur_pullbacks(p):
    theta=physical_pullbacks(p)
    chars=dict(zip(CLASSES,CHARACTERS['22']))
    def after_sector(g):
        return tuple(tuple(sum((F(1,12)*chars[cycle_type(h)]*theta[mul(h,g)][i][j]
                      for h in GROUP),F(0)) for j in range(2)) for i in range(2))
    mass=ratio(after_sector(IDENTITY),representation(IDENTITY))
    assert mass>0
    reflection=(1,0,2,3)
    rotation=(1,2,0,3)
    plane=ratio(after_sector(reflection),representation(reflection))/mass
    y=ratio(difference(after_sector(rotation),after_sector(inv(rotation))),
            difference(representation(rotation),representation(inv(rotation))))/mass
    return mass,plane,y

def closed_form(p):
    den=63-96*p+40*p*p
    mass=4*p*p*den/81
    plane=5*(3-2*p)**2/den
    return mass,plane,2*plane-1

def validate_polynomial():
    # Before dividing by the branch mass, every entry is a polynomial of degree <=4.
    # Five strictly positive sample points identify it; p=0 is a zero-mass limit.
    for p in (F(1,8),F(1,4),F(1,2),F(3,4),F(1)):
        assert schur_pullbacks(p)==closed_form(p)

def summary(p):
    mass,plane,y=schur_pullbacks(p)
    assert (mass,plane,y)==closed_form(p) and 1-2*plane+y==0
    # Every actual maximizer has at least one two-logical-Pauli covariance >1/300.
    # Pinsker and norm-1 conditional observables bound the branch mutual information below.
    gain=min(abs(plane),abs(y))
    conditional=gain**4/F(2*300**2)
    weighted=mass**2*conditional
    row=dict(p=str(p),sector='[22]',probability=str(mass),plane_transfer=str(plane),
             y_transfer=str(y),Pauli_probabilities={k:str(t) for k,t in
             zip('IXYZ',(plane,(1-plane)/2,F(0),(1-plane)/2))},
             two_block_identity_branch_weight=str(plane**2))
    if p==F(1,10):
        row.update(conditional_information_lower_rational=str(conditional),
                   weighted_information_lower_rational=str(weighted))
    return row

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--p',default='1/10')
    options=cli.parse_args()
    validate_polynomial()
    print(json.dumps(summary(F(options.p)),indent=2))
