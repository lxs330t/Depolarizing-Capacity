"""Finite-dimensional checks of the Pauli recovery identities."""
import itertools
import json
import math
from functools import reduce
from pathlib import Path

import numpy as np


PAULI = [np.eye(2), np.array([[0, 1], [1, 0]]),
         np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
RNG = np.random.default_rng(532026)


def check(n, m, p, kind):
    dim, k = 2**n, 2**m
    labels = list(itertools.product(range(4), repeat=n))
    unitary = np.array([reduce(np.kron, [PAULI[a] for a in word]) for word in labels])
    one = np.array([1-p, p/3, p/3, p/3])
    prob = np.array([np.prod(one[list(word)]) for word in labels])
    if kind == "full":
        w = np.eye(dim)
    elif kind == "repetition":
        w = np.eye(dim)[:, [0, dim-1]]
    else:
        rand = RNG.normal(size=(dim, k)) + 1j * RNG.normal(size=(dim, k))
        w, _ = np.linalg.qr(rand)
    code = w @ w.conj().T
    shifted = unitary @ w
    blocks = np.sqrt(prob)[:, None, None] * shifted
    x = np.hstack(blocks)
    bob = x @ x.conj().T
    lam, vec = np.linalg.eigh(bob)
    inverse = (vec * (1 / np.sqrt(lam))) @ vec.conj().T
    root = x.conj().T @ inverse @ x
    gram = x.conj().T @ x
    assert np.allclose(root @ root, gram, atol=1e-11)
    z = root.reshape(len(labels), k, len(labels), k).trace(axis1=1, axis2=3) / k
    mass = abs(z)**2
    fidelity = mass.sum()
    assert np.linalg.eigvalsh(z).min() > -1e-10
    assert np.max(mass.sum(axis=1) - prob) < 1e-12
    assert np.max(mass.sum(axis=0) - prob) < 1e-12
    diag = np.diag(mass).sum()
    individual = []
    for j in range(len(labels)):
        effect = prob[j] * inverse @ shifted[j] @ shifted[j].conj().T @ inverse
        individual.append(np.trace(shifted[j].conj().T @ effect @ shifted[j]).real / k)
    pgm = np.dot(prob, individual)
    assert diag <= pgm + 1e-12
    assert sum(individual) <= dim/k + 1e-12
    assert pgm <= sum(sorted(prob, reverse=True)[:dim//k]) + 1e-12
    words = np.array(labels)
    distances = np.count_nonzero(words[:, None] != words[None, :], axis=2)
    for d in range(n+1):
        degree = sum(math.comb(n, j)*3**j for j in range(d+1))
        assert mass[distances <= d].sum() <= degree*diag + 1e-12
    # Independently sum via the character table of the two-copy Pauli map.
    bell = np.column_stack([op.flatten()/np.sqrt(dim) for op in unitary])
    left = bell.conj().T @ np.kron(code, code.conj()) @ bell
    right = bell.conj().T @ np.kron(inverse, inverse.conj()) @ bell
    char = np.ones((4, 4))
    for i in range(1, 4):
        for j in range(1, 4):
            char[i, j] = 1 if i == j else -1
    for t in [0., 0.37, 1.]:
        k1 = t*np.outer(char @ one, char @ one) + (1-t)*(char * one**2) @ char.T
        total = reduce(np.kron, [k1]*n)
        lhs = np.trace(left @ (total * right)).real / k**2
        assert abs(lhs - np.sum(mass * (t**distances))) < 1e-11
    if kind == "full":
        assert abs(fidelity-np.dot(one, one)**n) < 1e-11
    optimum = None
    if kind == "repetition":
        # For n=3 the stabilizers are III, ZZI, IZZ, ZIZ.
        stab = [0, 60, 15, 51]
        masses = {}
        for i, lab in enumerate(labels):
            synd = (((lab[0] in (1,2)) != (lab[1] in (1,2))),
                    ((lab[1] in (1,2)) != (lab[2] in (1,2))))
            coset = min(i ^ s for s in stab)
            masses.setdefault(synd, {}).setdefault(coset, 0.)
            masses[synd][coset] += prob[i]
        collision = sum(sum(v*v for v in group.values())/sum(group.values())
                        for group in masses.values())
        optimum = sum(max(group.values()) for group in masses.values())
        assert abs(collision-fidelity) < 1e-11
        assert (1-fidelity)/2 <= 1-optimum+1e-12 <= 1-fidelity+1e-12
    return dict(n=n,m=m,p=p,code=kind,transpose=float(fidelity),diagonal=float(diag),
                optimal=optimum,by_distance=[float(mass[distances==d].sum()) for d in range(n+1)])


if __name__ == "__main__":
    cases = [(1,1,.2,"full"),(2,2,.2,"full"),(3,3,.2,"full"),
             (2,1,.01,"random"),(2,1,.2,"random"),(3,1,.2,"random"),
             (3,2,.2,"random"),(3,1,.25,"random"),(3,1,.2,"repetition")]
    print(json.dumps([check(*case) for case in cases], indent=2))
