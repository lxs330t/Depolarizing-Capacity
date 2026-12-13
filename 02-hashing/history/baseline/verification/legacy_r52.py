"""Finite matrix checks for the proofs in Round 52. Run with NumPy on Python 3."""
import itertools
import json
import math

import numpy as np

RNG = np.random.default_rng(521811)
PAULIS = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]],
                   [[1, 0], [0, -1]]], dtype=complex)


def adj(x):
    return x.conj().T


def eig_entropy(probabilities):
    p = np.asarray(probabilities)
    p = p[p > 1e-14]
    return float(-p @ np.log2(p))


def entropy(rho):
    return eig_entropy(np.linalg.eigvalsh((rho + adj(rho)) / 2))


def log_on_support(rho):
    w, v = np.linalg.eigh((rho + adj(rho)) / 2)
    mask = w > 1e-12
    return (v[:, mask] * np.log2(w[mask])) @ adj(v[:, mask])


def rel(rho, ref):
    return -entropy(rho) - float(np.trace(rho @ log_on_support(ref)).real)


def isometry(out_dim, in_dim):
    x = RNG.normal(size=(out_dim, in_dim)) + 1j * RNG.normal(size=(out_dim, in_dim))
    return np.linalg.qr(x)[0]


def random_state(d):
    x = RNG.normal(size=(d, d)) + 1j * RNG.normal(size=(d, d))
    rho = x @ adj(x)
    return rho / np.trace(rho)


def outputs(v, rho):
    return (np.einsum("bea,ac,fec->bf", v, rho, v.conj(), optimize=True),
            np.einsum("bea,ac,bfc->ef", v, rho, v.conj(), optimize=True))


def ell(v, rho):
    bob, eve = outputs(v, rho)
    return entropy(rho) + entropy(eve) - entropy(bob)


def score(v, rho):
    return entropy(rho) - 2 * ell(v, rho)


def density_entropies(vector):
    def S(indices):
        order = list(indices) + [i for i in range(vector.ndim) if i not in indices]
        rows = math.prod(vector.shape[i] for i in indices)
        x = vector.transpose(order).reshape(rows, -1)
        return eig_entropy(np.linalg.svd(x, compute_uv=False) ** 2)

    def I(a, b):
        return S(a) + S(b) - S(a + b)

    def CMI(a, b, c):
        return S(a + c) + S(b + c) - S(c) - S(a + b + c)

    return S, I, CMI


def check_log_operator(samples=36):
    err, minimum = 0.0, float("inf")
    for rep in range(samples):
        s = 2 + rep % 3
        embed = isometry(5, s)
        v = isometry(12, 5).reshape(3, 4, 5)
        tau = embed @ adj(embed) / s
        xi = embed @ random_state(s) @ adj(embed)
        bob, eve = outputs(v, tau)
        bxi, exi = outputs(v, xi)
        lb, le = log_on_support(bob), log_on_support(eve)
        nb = np.einsum("bea,bf,fec->ac", v.conj(), lb, v)
        ne = np.einsum("bea,ef,bfc->ac", v.conj(), le, v)
        log_operator = -log_on_support(tau) + nb - ne
        price = rel(xi, tau) - rel(bxi, bob) + rel(exi, eve)
        observed = np.trace(xi @ log_operator).real
        err = max(err, abs(observed - ell(v, xi) - price),
                  abs(np.trace(tau @ log_operator).real - ell(v, tau)))
        minimum = min(minimum, price)
    assert minimum > -1e-10 and err < 1e-10
    return dict(cases=samples, max_identity_residual=err, smallest_price=minimum)


def check_physical_deletion(samples=36):
    err = 0.0
    for _ in range(samples):
        vec = RNG.normal(size=(4, 2, 3)) + 1j * RNG.normal(size=(4, 2, 3))
        vec /= np.linalg.norm(vec)
        vg = isometry(6, 2).reshape(3, 2, 2)
        vh = isometry(6, 3).reshape(2, 3, 3)
        final = np.einsum("rgh,beg,cfh->rbecf", vec, vg, vh)
        S, I, CMI = density_entropies(final)
        R, G, H = [0], [1, 2], [3, 4]
        t_full = S(R) - 2 * I(R, [2, 4])
        t_h = S(H) - 2 * I(R + G, [4])
        rhs = S(G) + I(G, H) - 2 * I(G, [3]) - 2 * CMI(R, [2], [4])
        err = max(err, abs(t_full - t_h - rhs))
    assert err < 1e-10
    return dict(cases=samples, max_identity_residual=err)


def bell_bases():
    bell = np.array([m.reshape(-1) / math.sqrt(2) for m in PAULIS]).T
    return {"bell": bell, "product": np.eye(4)}


def check_measurement_ledger():
    # K discards the first qubit and transmits the second. In common B,E order
    # K on either half-dimensional factor A_i is the very same channel.
    v = np.zeros((2, 2, 4))
    for g, l in itertools.product(range(2), repeat=2):
        v[l, g, 2*g+l] = 1
    vv = np.einsum("bea,cfh->bcefah", v, v).reshape(4, 4, 16)
    w = np.zeros((4, 4, 4))
    for g, l1, l2 in itertools.product(range(2), repeat=3):
        w[2*g+l1, 2*g+l2, 2*l1+l2] = 1 / math.sqrt(2)
    embedding = w.reshape(16, 4)
    tau = embedding @ adj(embedding) / 4
    expected = {"bell": [0, 2, 2, 0, 2, 0, 3], "product": [1, 0, 0, 0, 0, 0, 0]}
    report = {}
    for name, basis in bell_bases().items():
        local_leak, virtual_leak, mean_s, mean_t = 0.0, 0.0, 0.0, 0.0
        for x in basis.T:
            f = np.einsum("ijk,j->ik", w, x.conj())
            M = adj(f) @ f
            trM = np.trace(M).real
            p, eta = trM / 4, M / trM
            physical = f @ adj(f) / trM
            virt = embedding @ eta @ adj(embedding)
            mean_s += p * entropy(eta)
            local_leak += p * ell(v, physical)
            virtual_leak += p * ell(vv, virt)
            mean_t += p * score(v, physical)
        leak = ell(vv, tau)
        h = 2 - mean_s
        area, transfer, price, credit = 2-2*h, local_leak-virtual_leak, leak-virtual_leak, 1-mean_t
        actual = [h, area, local_leak, virtual_leak, transfer, price, credit]
        err = max(abs(np.array(actual) - np.array(expected[name])))
        ledger = 2*leak+4*transfer-4*price-area-2*credit
        assert err < 1e-10 and abs(ledger - (score(vv, tau)-2)) < 1e-10
        report[name] = dict(zip(["h", "area", "physical_leak", "virtual_leak",
                                 "transfer", "price", "credit"], actual))
    return report


def singlet_basis():
    s = np.array([0, 1, -1, 0]) / math.sqrt(2)
    t = np.array([0, 1, 1, 0]) / math.sqrt(2)
    up, down = np.eye(4)[0], np.eye(4)[3]
    return np.array([np.kron(s, s), (np.kron(up, down) + np.kron(down, up)
                                     - np.kron(t, t)) / math.sqrt(3)])


def pauli_operators(p, copies):
    weights = np.array([1-p, p/3, p/3, p/3])
    matrices = []
    for word in itertools.product(range(4), repeat=copies):
        op = np.eye(1, dtype=complex)
        for letter in word:
            op = np.kron(op, math.sqrt(weights[letter]) * PAULIS[letter])
        matrices.append(op)
    return np.stack(matrices)


def check_clicks(p):
    K = pauli_operators(p, 2)
    click = np.zeros((16, 16))
    for alpha in (1, 2, 3):
        f = (np.eye(16)[4*alpha] + np.eye(16)[alpha]) / math.sqrt(2)
        click += np.outer(f, f)
    rates = []
    for word in singlet_basis():
        x = word.reshape(4, 4)
        rho = x @ adj(x)
        eve = np.einsum("eba,ac,fbc->ef", K, rho, K.conj(), optimize=True)
        rates.append(float(np.trace(eve @ click).real))
    assert np.allclose(rates, [0, 4*p*(1-p)/3], atol=1e-12)
    return rates


def small_physical_channels(p=0.01):
    # Distinct singlet encodings pass through identical physical Pauli noise.
    # Calculate R,B rather than storing a full 4^8-dimensional environment.
    words = singlet_basis()
    K = pauli_operators(p, 4)
    transformed = np.einsum("eij,zj->zei", K, words, optimize=True)
    four = [[transformed[i].T @ transformed[j].conj() for j in range(2)] for i in range(2)]
    result = []
    for copies in (1, 2):
        blocks = [[four[i][j] if copies == 1 else np.kron(four[i][j], four[i][j])
                   for j in range(2)] for i in range(2)]
        rb = np.block(blocks) / 2
        bob = (blocks[0][0] + blocks[1][1]) / 2
        leak = 1 + entropy(rb) - entropy(bob)
        assert abs(np.trace(rb)-1) < 1e-12 and -1e-12 <= leak <= 2+1e-12
        result.append(float(leak))
    return dict(p=p, ell_four_spin_logical=result[0], ell_eight_spin_repetition=result[1])


def h2(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x*math.log2(x) - (1-x)*math.log1p(-x)/math.log(2)


def H4(x):
    return h2(x) + x*math.log2(3)


def finite_constants(k=500):
    p, b, m = 0.01, 256, 4*k
    gamma = 4*p*(1-p)/3
    f = math.exp(-2*m*(0.1-p)**2) + (m+1)*2**(-m*(1-H4(0.1)-0.25)/2)
    data_leak = h2(f) + f*2*k
    gauge_leak = k*(1-h2((1-gamma)**b/2))
    n = m + 4*b*k
    assert f < 0.5 and data_leak < 1e-9 and gauge_leak > 0.75*k
    return dict(k=k, n=n, code_infidelity_upper=f, logical_leak_upper=data_leak,
                gauge_leak_lower=gauge_leak, uncompensated_lower=4*(gauge_leak-data_leak)-2*k,
                certified_single_block_credit_lower=2*gauge_leak-k,
                flat_optimality_deficit_lower=2*b*k*(1-8*H4(p)),
                rank_independent_addition=1/(2*math.log(2)))


def low_noise_check(p=1e-5):
    # Form the restricted Bob channel on all four input matrix units.
    # Its output on a purification gives the entropy of the full environment.
    words = singlet_basis()
    K = pauli_operators(p, 4)
    vectors = np.einsum("eij,zj->zei", K, words)
    atoms = {(i, j): vectors[i].T @ vectors[j].conj() for i in range(2) for j in range(2)}
    report = {}
    values = []
    for copies in (1, 2):
        labels = list(itertools.product(range(2), repeat=copies))
        d, M = 2**copies, 4*copies
        outputs_by_unit = {}
        for i, x in enumerate(labels):
            for j, y in enumerate(labels):
                out = atoms[x[0], y[0]]
                if copies == 2:
                    out = np.kron(out, atoms[x[1], y[1]])
                outputs_by_unit[i, j] = out

        def tested_score(rho):
            eigenvalues, eigenvectors = np.linalg.eigh(rho)
            root = (eigenvectors * np.sqrt(np.maximum(0, eigenvalues))) @ adj(eigenvectors)
            bob = sum(rho[i, j]*o for (i, j), o in outputs_by_unit.items())
            # Canonical purification has vector matrix equal to root-transpose.
            re_bob = sum(np.kron(np.outer(root[i], root[j].conj()), o)
                         for (i, j), o in outputs_by_unit.items())
            return 2*(entropy(bob)-entropy(re_bob))-entropy(rho)

        pi = np.eye(d)/d
        root_score = tested_score(pi)
        values.append(root_score)
        random = random_state(d)
        gaps = [root_score-tested_score((1-mix)*pi+mix*random) for mix in (0.015, 0.72)]
        eps = -math.expm1(M*math.log1p(-p))
        q0 = d*math.sqrt(math.log(2)*M*H4(p))
        c = 2*math.sqrt(eps) + eps + eps*eps/(1-eps)
        gamma = 1/(1-q0)-2*(1-2*eps)**2/(1+q0)+4*d*c
        assert gamma < -0.26 and min(gaps)>0
        report[str(copies)] = dict(d=d, physical_uses=M, q0=q0, epsilon=eps,
                                    gamma=gamma, uniform_score=root_score, sampled_gaps=gaps)
    assert abs(values[1]-2*values[0]) < 1e-9
    report["product_identity_residual"] = abs(values[1] - 2*values[0])
    return report



def physical_reference_checks():
    errs = []
    for p in (0.01, 0.2):
        v = pauli_operators(p, 2).transpose(1, 0, 2)
        pi = np.eye(4)/4
        b0, e0 = outputs(v, pi)
        for _ in range(8):
            rho = random_state(4)
            b, e = outputs(v, rho)
            da, db, de = rel(rho, pi), rel(b, b0), rel(e, e0)
            errs.append(abs(score(v, rho)-(2*(1-2*H4(p))+da-2*db+2*de)))
            errs.append(abs(ell(v, rho)-(2*H4(p)-da-de+db)))
            assert max(db, de) <= da+1e-11
    assert max(errs)<1e-11
    return dict(states=len(errs)//2, max_residual=max(errs))



if __name__ == "__main__":
    checks = dict(log_operator=check_log_operator(), deletion=check_physical_deletion(),
                  full_measurement_ledger=check_measurement_ledger(),
                  four_spin_clicks={str(p): check_clicks(p) for p in (0.01, 0.08, 0.2)},
                  small_physical_channels=small_physical_channels(), bounds=finite_constants(),
                  low_noise_optimum=low_noise_check(),
                  physical_reference=physical_reference_checks())
    print(json.dumps(checks, ensure_ascii=False, indent=2))

