from fractions import Fraction
from functools import reduce
from itertools import product
from math import comb

import numpy as np


paulis = [np.eye(2), np.array([[0, 1], [1, 0]]),
          np.array([[0, -1j], [1j, 0]]), np.diag([1., -1.])]


def labels(n, p):
    words = np.array(list(product(range(4), repeat=n)))
    prob = np.prod(np.array([1-p, p/3, p/3, p/3])[words], axis=1)
    ops = np.array([reduce(np.kron, (paulis[i] for i in word)) for word in words])
    return words, prob, ops


def entropy(state):
    eig = np.linalg.eigvalsh(state)
    eig = eig[eig > 1.e-13]
    return -np.sum(eig * np.log2(eig))


def trace_norm(matrix):
    return np.sum(abs(np.linalg.eigvalsh(matrix)))


def direct(code, p):
    dim, k = code.shape
    words, q, ops = labels(dim.bit_length()-1, p)
    y = (ops @ code) * np.sqrt(q)[:, None, None]
    x = np.hstack(y)
    bob = x @ x.conj().T
    eig, v = np.linalg.eigh(bob)
    root = x.conj().T @ ((v / np.sqrt(eig)) @ v.conj().T) @ x
    z = root.reshape(len(q), k, len(q), k).trace(axis1=1, axis2=3)/k
    dist = (words[:, None, :] != words[None, :, :]).sum(axis=2)
    poly = np.bincount(dist.ravel(), weights=(abs(z)**2).ravel())
    y = y.transpose(0, 2, 1).reshape(-1, dim) / np.sqrt(k)
    rho = y @ y.conj().T
    env = rho.reshape(len(q), k, len(q), k).trace(axis1=1, axis2=3)
    delta = rho - np.kron(env, np.eye(k)/k)
    return words, q, ops, poly, bob, rho, env, delta


def subgroup(*generators):
    space = {0}
    for h in generators:
        space |= {g ^ h for g in space}
    return sorted(space)


def pinched(matrix, space, number, k=1):
    idx = np.arange(number)
    mask = np.isin(idx[:, None] ^ idx[None, :], space)
    return matrix*np.repeat(np.repeat(mask, k, 0), k, 1)


def check_leak(code, p, spaces):
    k = code.shape[1]
    words, q, ops, _, _, rho, env, delta = direct(code, p)
    full_leak = np.log2(k) + entropy(env) - entropy(rho)
    results = []
    for space in spaces:
        joint_l = pinched(rho, space, len(q), k)
        env_l = pinched(env, space, len(q))
        obs = trace_norm(pinched(delta, space, len(q), k))
        leak = np.log2(k) + entropy(env_l) - entropy(joint_l)
        assert -.0000001 < full_leak - leak < np.log2(len(q)/len(space)) + 1.e-9
        assert leak >= obs**2/(2*np.log(2))-1.e-10
        if len(space) == 2:
            h = space[1]
            a = code.conj().T @ ops[h] @ code
            a -= np.trace(a)*np.eye(k)/k
            beta = 2*np.sqrt((1-p)*p/3) + 2*p/3
            prediction = trace_norm(a)/k * beta**np.count_nonzero(words[h])
            assert abs(obs - prediction) < 1.e-10
        results.append((round(obs, 10), round(leak, 10)))
    return results


def low_degree_error(bob, n, d, ops, words):
    eig, v = np.linalg.eigh(bob)
    target = (v * np.sqrt(eig)) @ v.conj().T
    low = ops[np.count_nonzero(words, axis=1) <= d]
    columns = np.array([(target @ op @ target).flatten() for op in low]).T
    coefs = np.linalg.lstsq(columns, target.flatten(), rcond=1.e-12)[0]
    return np.linalg.norm(target.flatten()-columns@coefs)**2/np.trace(bob).real


p = Fraction(1, 5)
u, v = 1-p, p/3
a, b = u*u+3*v*v, 2*u*v+2*v*v
c0 = (u**4+3*v**4)/a + 3*(2*u*u*v*v+2*v**4)/b
theta = 1-(float(a)**1.5+3*float(b)**1.5)**2/float(a*a+3*b*b)
print("p=1/5", "beta", 2*np.sqrt(float(u*v))+2*float(v),
      "a,b", a, b, "singlet r", 1-c0, float(1-c0), "theta", theta)
sing = np.array([[0.], [1.], [-1.], [0.]])/np.sqrt(2.)
for pairs in [1, 2]:
    code = reduce(np.kron, [sing]*pairs)
    words, _, ops, poly, bob, *_ = direct(code, float(p))
    expected_poly = np.polynomial.polynomial.polypow([float(c0), 0, float(1-c0)], pairs)
    assert max(abs(poly-expected_poly)) < 2.e-12
    for degree in range(2*pairs+1):
        actual = low_degree_error(bob, 2*pairs, degree, ops, words)
        expected = sum(comb(pairs, j)*theta**j*(1-theta)**(pairs-j)
                       for j in range(degree//2+1, pairs+1))
        assert abs(actual-expected) < 1.e-10
    print("pairs", pairs, "coefficient error", max(abs(poly-expected_poly)))
rand = np.random.default_rng(54)
mat = rand.normal(size=(4, 2)) + 1j*rand.normal(size=(4, 2))
code, _ = np.linalg.qr(mat)
print("n=2 random", check_leak(code, float(p), [[0,h] for h in range(1,16)]))
rep = np.eye(8)[:,[0,7]]
space_list = [subgroup(48), subgroup(48,12), subgroup(48,12,3), list(range(64))]
print("n=3 repetition", check_leak(rep, float(p), space_list))
base = np.eye(2); padded = np.kron(base, sing)
data0, data1 = direct(base, float(p)), direct(padded, float(p))
assert np.allclose(data1[3], np.convolve(data0[3], [float(c0), 0, float(1-c0)]))
print("padding coset")
res0 = check_leak(base, float(p), [subgroup(3)])
res1 = check_leak(padded, float(p), [subgroup(48)])
assert res0 == res1
print(res0, res1)

# Exhaust all subspaces of the two-qubit binary Pauli label space.
def symplectic_rank(gens):
    sx = np.ones((4, 4), dtype=int)-np.eye(4, dtype=int)
    sx[0, :] = 0
    sx[:, 0] = 0
    form = np.array([[(sx[h//4, t//4] + sx[h%4, t%4]) % 2
                      for t in gens] for h in gens], dtype=int)
    row = 0
    for j in range(len(gens)):
        choices = np.where(form[row:, j])[0]
        if len(choices) == 0:
            continue
        idx = row + choices[0]
        form[[row,idx]] = form[[idx,row]]
        for t in range(row+1, len(gens)):
            if form[t,j]:
                form[t] ^= form[row]
        row += 1
    return row


words, q, _ = labels(2, float(p))
spaces = {frozenset([0]): []}
for h in range(1, len(q)):
    for sp, basis in list(spaces.items()):
        new = sp | {e ^ h for e in sp}
        if new not in spaces:
            spaces[new] = basis + [h]
one_s = -sum(x*np.log2(x) for x in [float(2*p/3), float(1-2*p/3)])
best = float("inf")
for sp, basis in spaces.items():
    values = {}
    for i, value in enumerate(q):
        key = min(i ^ h for h in sp)
        values[key] = values.get(key, 0) + value
    hc = -sum(x*np.log2(x) for x in values.values())
    symp = symplectic_rank(basis)
    assert hc + symp/2 >= 2*one_s - 1.e-11
    if symp == 0:
        best = min(hc, best)
assert abs(best/2-one_s) < 1.e-10
print("two-qubit Pauli subspaces", len(spaces), "min H(c)/2 for commuting", best/2)
