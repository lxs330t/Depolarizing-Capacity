"""Original depolarizing channel, four physical spins, all computations local.

Run with Python 3 and NumPy. Entropies are in bits. The eigensystem checks
test finite identities, not maximization over encoders or asymptotic rates.
"""
import itertools
import json
import math

import numpy as np

I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1, -1])
PAULIS = [I2, X, Y, Z]
WORDS = list(itertools.product(range(4), repeat=4))
TOL = 4e-10


def adj(a):
    return a.conj().T


def kron_all(mats):
    out = np.ones((1, 1))
    for a in mats:
        out = np.kron(out, a)
    return out


def entropy_from_weights(values):
    values = np.asarray(values)
    assert np.min(values) >= -2e-11
    nz = values[values > 1e-14]
    return float(-np.sum(nz * np.log2(nz)))


def entropy(rho):
    return entropy_from_weights(np.linalg.eigvalsh((rho + adj(rho)) / 2))


def binary_entropy(p):
    return entropy_from_weights([p, 1 - p])


def positive_sqrt(rho):
    vals, vecs = np.linalg.eigh((rho + adj(rho)) / 2)
    assert vals.min() > -2e-12
    return (vecs * np.sqrt(np.maximum(vals, 0))) @ adj(vecs)


def singlet_encoder():
    sing = np.array([0, 1, -1, 0]) / math.sqrt(2)
    t0 = np.array([0, 1, 1, 0]) / math.sqrt(2)
    tp, tm = np.eye(4)[0], np.eye(4)[3]
    w = np.column_stack((np.kron(sing, sing),
                         (np.kron(tp, tm) + np.kron(tm, tp) - np.kron(t0, t0)) / math.sqrt(3)))
    np.testing.assert_allclose(adj(w) @ w, I2, atol=1e-14)
    return w


def swap_matrix(a, b):
    columns = np.arange(16)
    bits_a, bits_b = 3 - a, 3 - b
    diff = ((columns >> bits_a) ^ (columns >> bits_b)) & 1
    rows = columns ^ (diff << bits_a) ^ (diff << bits_b)
    out = np.zeros((16, 16))
    out[rows, columns] = 1
    return out


class PauliChannel:
    def __init__(self, p):
        self.p = p
        self.encoder = singlet_encoder()
        one_prob = [1 - p, p / 3, p / 3, p / 3]
        self.weights = np.array([math.prod(one_prob[z] for z in word) for word in WORDS])
        self.pauli = np.array([kron_all([PAULIS[z] for z in word]) for word in WORDS])
        self.isometries = self.pauli @ self.encoder
        self.amplitudes = np.sqrt(self.weights)[:, None, None] * self.isometries
        self.pair_flag = np.array([sum(a in (1, 2) for a in word[:2]) % 2 for word in WORDS])
        self.full_parities = np.array([
            2 * (sum(a in (2, 3) for a in word) % 2) + (sum(a in (1, 2) for a in word) % 2)
            for word in WORDS])

    def entropies(self, rho, flag=None):
        # For each error, the vector is arranged in Bob x reference order.
        vectors = (self.amplitudes @ positive_sqrt(rho)).reshape(256, 32)
        if flag is None:
            flag = np.zeros(256, dtype=int)
        groups = np.unique(flag)
        masses = [self.weights[flag == value].sum() for value in groups]
        sb = se = entropy_from_weights(masses)
        for value, mass in zip(groups, masses):
            v = vectors[flag == value]
            rb = (v.T @ v.conj()) / mass
            bob = np.trace(rb.reshape(16, 2, 16, 2), axis1=1, axis2=3)
            sb += mass * entropy(bob)
            # In this normalized pure flagged branch, S(E|c)=S(RB|c).
            se += mass * entropy(rb)
        sa = entropy(rho)
        return {"a": sa, "b": sb, "e": se, "t": 2 * (sb - se) - sa, "ell": sa - sb + se}

    def environment(self, rho):
        # Direct formula, linear in Hermitian rho (also for a signed difference).
        return (self.amplitudes @ rho).reshape(256, 32) @ self.amplitudes.reshape(256, 32).conj().T


def refinements(rho, observable, sharpness):
    root = positive_sqrt(rho)
    children = []
    for sign in (1, -1):
        effect = (I2 + sign * sharpness * observable) / 2
        weighted = root @ effect @ root
        prob = float(np.trace(weighted).real)
        children.append((prob, weighted / prob))
    np.testing.assert_allclose(sum(q * child for q, child in children), rho, atol=1e-13)
    return children


def verify_node(channel, rho, children):
    base = channel.entropies(rho)
    flag_base = channel.entropies(rho, channel.pair_flag)
    leaf = [(q, channel.entropies(s)) for q, s in children]
    flag_leaf = [(q, channel.entropies(s, channel.pair_flag)) for q, s in children]
    gap = {k: base[k] - sum(q * u[k] for q, u in leaf) for k in base}
    flag_gap = {k: flag_base[k] - sum(q * u[k] for q, u in flag_leaf) for k in base}
    gamma = -gap["t"]
    r = gap["ell"] - flag_gap["ell"]
    flag_info, env_loss = flag_gap["b"] - gap["b"], gap["e"] - flag_gap["e"]
    residuals = [gamma - (gap["a"] - 2 * gap["b"] + 2 * gap["e"]),
                 r - flag_info - env_loss, gamma - (2 * r - flag_gap["t"])]
    assert min(flag_info, env_loss) >= -TOL
    assert max(abs(d) for d in residuals) <= TOL
    assert gap["a"] - 2 * gap["b"] + 2 * flag_gap["e"] <= gamma + TOL

    q, plus = children[0]
    minus = children[1][1]
    env = channel.environment(q * plus - (1 - q) * minus)
    bias = sum(np.abs(np.linalg.eigvalsh(env[np.ix_(channel.pair_flag == i, channel.pair_flag == i)])).sum()
               for i in (0, 1))
    error = float(np.clip((1 - bias) / 2, 0, .5))
    credit = 2 * (binary_entropy(q) - binary_entropy(error)) - gap["a"]
    assert credit <= gamma + TOL
    return gamma, credit, max(abs(d) for d in residuals)


def benchmark_spin():
    out = {}
    for p in (.01, .1, .2):
        c = PauliChannel(p)
        rho = I2 / 2
        leaves = [(.5, np.diag([1., 0])), (.5, np.diag([0., 1]))]
        base = c.entropies(rho)
        flag = c.entropies(rho, c.pair_flag)
        gamma, credit, res = verify_node(c, rho, leaves)
        np.testing.assert_allclose([c.entropies(s)["t"] for _, s in leaves], [0, 0], atol=TOL)
        assert abs(gamma + base["t"]) < TOL
        out[str(p)] = dict(t=base["t"], t_flagged=flag["t"], delta=(flag["t"] - base["t"]) / 2,
                           true_gain=gamma, fano_lower=credit, identity_residual=res)
    assert abs(out["0.1"]["true_gain"] - .03839173568) < 2e-8
    return out


def test_singlet_sectors_and_readouts(c, rho):
    base, flagged = c.entropies(rho), c.entropies(rho, c.full_parities)
    np.testing.assert_allclose([base[k] for k in ("b","e","t")],
                               [flagged[k] for k in ("b","e","t")], atol=TOL)
    env = c.environment(rho)
    different = c.full_parities[:, None] != c.full_parities[None, :]
    cross = float(np.max(np.abs(env[different])))
    assert cross < 3e-14
    physical = c.encoder @ rho @ adj(c.encoder)
    # Rebuild the clone from the actual 256-dimensional environment.
    columns = c.pauli.reshape(256, 256).T / 4
    both = columns @ env @ adj(columns)
    clone = np.trace(both.reshape(16,16,16,16), axis1=1, axis2=3)
    nu = 2 * math.sqrt((1-c.p)*c.p/3) + 2*c.p/3
    weights = np.array([sum(x != 0 for x in w) for w in WORDS])
    moments = np.einsum("eij,ji->e", c.pauli, physical)
    max_moment_error = float(np.max(np.abs(np.einsum("eij,ji->e", c.pauli, clone) - nu ** weights * moments)))
    assert max_moment_error < 1e-12

    plus = np.array([[.74, .12+.09j], [.12-.09j,.26]])
    minus = np.array([[.32,-.18+.13j], [-.18-.13j,.68]])
    delta = .5 * (plus - minus)
    gram = c.environment(delta)
    delta_phys = c.encoder @ delta @ adj(c.encoder)
    # I=0, X=1, Y=2, Z=3 labels compose up to phase by bitwise xor.
    max_pair_error = 0.
    for h, word in enumerate(WORDS[1:], 1):
        indices = np.arange(256)
        partners = indices ^ h
        pairs = indices[indices < partners]
        two_by_two = np.stack((pairs, partners[pairs]), axis=-1)
        blocks = gram[two_by_two[:,:,None], two_by_two[:,None,:]]
        bias = np.sum(np.abs(np.linalg.eigvalsh(blocks)))
        expected = nu**sum(x != 0 for x in word) * abs(np.trace(c.pauli[h] @ delta_phys))
        max_pair_error = max(max_pair_error, float(abs(bias - expected)))
    assert max_pair_error < 1e-12
    return dict(free_sectors=len(np.unique(c.full_parities)), largest_cross_sector_element=cross,
                clone_all_256_paulis=max_moment_error, matching_all_255_displacements=max_pair_error)



def nested_pauli_blocks():
    # One X_i X_{i+1} and one Z_i Z_{i+1} displacement for each adjacent pair.
    generators = [kind * (4**(3-i) + 4**(2-i)) for i in range(3) for kind in (1, 3)]
    span = {0}
    partitions = []
    for k in range(len(generators) + 1):
        if k:
            h = generators[k-1]
            span |= {v ^ h for v in span}
        groups = {}
        for e in range(256):
            groups.setdefault(min(e ^ h for h in span), []).append(e)
        partitions.append([np.array(group) for group in groups.values()])
    return partitions


def pinched_env_entropy(c, state, groups):
    # Original error Gram, built one block at a time. Including classical masses
    # in each eigenvalue directly gives the entropy of the block diagonal state.
    a = c.amplitudes
    values = []
    for group in groups:
        raw = a[group].reshape(len(group), -1)
        block = (a[group] @ state).reshape(len(group), -1) @ adj(raw)
        values.extend(np.linalg.eigvalsh((block + adj(block)) / 2))
    return entropy_from_weights(values)


def clone_prefix_entropy(c, state, k):
    phys = c.encoder @ state @ adj(c.encoder)
    ds, dt = 2**k, 2**(4-k)
    marginal = np.trace(phys.reshape(ds, dt, ds, dt), axis1=1, axis2=3)
    nu = 2 * math.sqrt((1-c.p)*c.p/3) + 2*c.p/3
    out = np.zeros((ds, ds), dtype=complex)
    for word in itertools.product(range(4), repeat=k):
        pauli = kron_all([PAULIS[a] for a in word])
        out += (nu**sum(a != 0 for a in word) / ds) * np.trace(pauli @ marginal) * pauli
    return entropy(out)


def compare_reduced_tests(c, state, children, partitions):
    base = c.entropies(state)
    outcomes = [(q, c.entropies(s)) for q, s in children]
    chi_a, chi_b = [base[k] - sum(q*t[k] for q, t in outcomes) for k in ("a", "b")]
    first_terms = chi_a - 2*chi_b

    def bound(observe):
        chi_y = observe(state) - sum(q*observe(s) for q, s in children)
        return first_terms + 2*chi_y

    blocks = np.array([bound(lambda s: pinched_env_entropy(c, s, groups)) for groups in partitions])
    clone = np.array([bound(lambda s: clone_prefix_entropy(c, s, k)) for k in range(5)])
    direct = sum(q*t["t"] for q, t in outcomes) - base["t"]
    assert np.min(np.diff(blocks)) >= -TOL and np.min(np.diff(clone)) >= -TOL
    assert abs(blocks[-1] - direct) < TOL and clone[-1] <= direct + TOL
    return blocks, clone




def verify_total_pinching(c, root_state, tree):
    partitions = nested_pauli_blocks()
    # dimension 2^k at index k; free blocks have k=6 on four qubits.
    levels = {
        "fixed_16": {"": 4, "0": 4, "1": 4},
        "nested_smaller_blocks": {"": 5, "0": 4, "1": 3},
        "both_switch_directions": {"": 4, "0": 2, "1": 6},
        "free_sectors": {"": 6, "0": 6, "1": 6},
    }
    out = {}
    for name, index in levels.items():
        def coherence(state, k):
            return pinched_env_entropy(c, state, partitions[k]) - c.entropies(state)["e"]

        diffs = leaf = switching = 0.
        root_cost = coherence(root_state, index[""])
        min_legal = 1.
        for path, prob, state, children in tree:
            k = index[path]
            original = c.entropies(state)
            child_info = [(q, c.entropies(s)) for q, s in children]
            chi_e = original["e"] - sum(q * b["e"] for q, b in child_info)
            pinched = pinched_env_entropy(c, state, partitions[k])
            chi_pinched = pinched - sum(q * pinched_env_entropy(c, s, partitions[k]) for q, s in children)
            over = chi_e - chi_pinched
            min_legal = min(min_legal, over)
            diffs += 2 * prob * over
            if path:
                leaf += prob * sum(q * coherence(s, k) for q, s in children)
                switching += prob * (coherence(state, index[""]) - coherence(state, k))
        endpoint = 2 * (leaf - root_cost + switching)
        assert min_legal >= -TOL and abs(diffs - endpoint) < TOL
        if name != "both_switch_directions":
            assert switching <= TOL and diffs <= 2 * (6-min(index.values())) + TOL
        out[name] = dict(actual_loss=diffs, endpoints_with_switching=endpoint,
                         signed_switch_contribution=2*switching)
    return out



def test_tree():
    c = PauliChannel(.13)
    rho = np.array([[.63,.17+.21j],[.17-.21j,.37]])
    s1, s2 = [adj(c.encoder) @ swap_matrix(a,b) @ c.encoder for a,b in [(0,1),(1,2)]]
    comm = float(np.linalg.norm(s1 @ s2 - s2 @ s1))
    assert comm > 1
    tree = []
    nodes = [(1., rho)]
    gain = certified = max_residual = 0.
    partitions = nested_pauli_blocks()
    total_blocks, total_clone = np.zeros(7), np.zeros(5)
    for obs, sharpness in [(s1,.55), (s2,.70)]:
        next_nodes = []
        for position, (w, state) in enumerate(nodes):
            path = "" if len(nodes) == 1 else str(position)
            children = refinements(state, obs, sharpness)
            tree.append((path, w, state, children))
            g, l, err = verify_node(c, state, children)
            bb, cc = compare_reduced_tests(c, state, children, partitions)
            total_blocks += w * bb
            total_clone += w * cc
            gain += w * g
            certified += w * l
            max_residual = max(max_residual, err)
            next_nodes.extend((w*q, s) for q, s in children)
        nodes = next_nodes
    assert min(np.linalg.eigvalsh(s).min() for _, s in nodes) > .005
    actual = sum(w*c.entropies(s)["t"] for w,s in nodes) - c.entropies(rho)["t"]
    assert abs(gain - actual) < TOL and certified <= actual + TOL
    assert total_blocks[3] < -.01 and .044 < total_blocks[4] < .045 and total_clone[-1] < -.03
    return dict(total_pinching=verify_total_pinching(c, rho, tree),
                credit_by_block_dimension=dict(zip((1,2,4,8,16,32,64), total_blocks.tolist())),
                credit_by_clone_qubits=dict(enumerate(total_clone.tolist())),
                leaves=len(nodes), commutator_frobenius=comm, total_gain=gain,
                signed_certified_lower=certified, telescoping_residual=abs(gain-actual),
                max_node_residual=max_residual), test_singlet_sectors_and_readouts(c, rho)


if __name__ == "__main__":
    spin = benchmark_spin()
    tree, readouts = test_tree()
    click_prob = 4*.2*.8/3
    error = (1 - click_prob)**15/2
    repeated = dict(physical_qubits=60, measurement_error=error, true_gain_lower=1-2*binary_entropy(error))
    print(json.dumps(dict(four_spin=spin, mixed_tree=tree, exact_readouts=readouts,
                          repeated_known_input=repeated), indent=2, allow_nan=False))
