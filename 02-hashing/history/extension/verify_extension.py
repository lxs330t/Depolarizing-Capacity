"""Numerical cross-checks only, using Python 3 and NumPy."""
import numpy as np
rng = np.random.default_rng(12122026)

def state(shape):
    z = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    return z / np.linalg.norm(z)

def marginal(psi, *keep):
    dim = int(np.prod([psi.shape[j] for j in keep]))
    m = np.moveaxis(psi, keep, range(len(keep))).reshape(dim, -1)
    return np.einsum("ij,kj->ik", m, m.conj())

def entropy(rho):
    v = np.linalg.eigvalsh(rho)
    v = v[v > 1e-14]
    return -(v @ np.log2(v))

def assert_close(a, b):
    err = np.max(np.abs(a-b))
    assert err < 2e-12, err
    return float(err)

def test_split():
    # Joint extension of two completely dephasing qubit channels.
    # |i> -> |i>_B |w_i>_TE with orthonormal, entangled |w_i>.
    # Degrader measures i, discards T and prepares Tr_T w_i.
    w = np.linalg.qr(state((6, 4)))[0].T.reshape(4, 2, 3)
    refs = [state((2, 2)), state((2, 2))]
    raw = np.einsum("ri,sj->rsij", *refs).reshape(2, 2, 4)
    psi = np.einsum("rsi,ite->rsite", raw, w)
    error = assert_close(marginal(psi, 2), np.diag(np.sum(abs(raw)**2, axis=(0, 1))))
    total = entropy(marginal(psi, 2, 3)) - entropy(marginal(psi, 4))
    erase = np.zeros((2, 3, 3))
    for j in range(2):
        erase[j, j, 2] = erase[j, 2, j] = 1/np.sqrt(2)
    sum_ic = 0.
    for keep in [0, 1]:
        s = np.einsum("rsite,suv->riteuv", np.swapaxes(psi, keep, 0), erase)
        b, e = marginal(s, 1, 2, 4), marginal(s, 3, 5)
        sum_ic += entropy(b) - entropy(e)
        q = b.reshape(4, 2, 3, 4, 2, 3)
        degraded = np.einsum("iauiax,ite,itf->eufx", q, w, w.conj()).reshape(9, 9)
        error = max(error, assert_close(e, degraded))
        # Same check on the purification, retaining the other reference.
        joint = marginal(s, 0, 1, 2, 4).reshape(2, 4, 2, 3, 2, 4, 2, 3)
        deg_joint = np.einsum("riausiax,ite,itf->reusfx", joint, w, w.conj()).reshape(18, 18)
        error = max(error, assert_close(deg_joint, marginal(s, 0, 3, 5)))
    return max(error, assert_close(sum_ic, total))

def test_pauli():
    P = np.array([np.eye(2), [[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
    chi = 2*np.eye(4)-np.ones((4,4))
    chi[0,:] = chi[:,0] = 1
    p = np.array([.90, 1/30, 1/30, 1/30])
    # Random Stinespring representation of the physical channel after discarding T,E.
    w = np.linalg.qr(state((6, 4)))[0].T.reshape(4, 3, 2) * np.sqrt(p[:,None,None])
    V = np.einsum("xij,xka->ikaj", P, w)
    W = np.einsum("bg,ug,gil,lkah,ghj->bikuaj", chi/2, chi/2, P, V, P) / 2
    W = np.einsum("bil,blkuaj->bikuaj", P, W)
    v = np.zeros((4, 2, 4, 3), complex)
    for u in range(4):
        for t in range(4):
            alpha = np.einsum("ij,jk,ki->", P[u], P[t], P[t^u]) / 2
            v[u,:,t,:] = alpha * w[t^u].T / 2
    err = assert_close(W, np.einsum("uabk,uij->bikuaj", v, P))
    probabilities = np.zeros(4)
    for u in range(4):
        for t in range(4):
            probabilities[t^u] += np.sum(abs(v[u,:,t,:])**2)
    return max(err, assert_close(probabilities,p))

if __name__ == "__main__":
    print("Largest absolute residuals (floating point only)")
    print("Erasure split and degradation:", max(test_split() for _ in range(10)))
    print("Fourier flags and exact recovery:", max(test_pauli() for _ in range(10)))
