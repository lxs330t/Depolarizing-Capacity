"""Real future-environment Pauli predictions for the four-spin singlet."""
from functools import lru_cache
from itertools import product
from pathlib import Path
import json
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from check_local_gain import PAULIS, entropy, kron_all, singlet_encoder


@lru_cache(None)
def errors(n):
    words = list(product(range(4), repeat=n))
    weights = np.array([np.prod([.9 if x == 0 else 1 / 30 for x in word]) for word in words])
    matrices = np.array([kron_all([PAULIS[x] for x in word]) for word in words])
    return np.sqrt(weights)[:, None, None] * matrices


def outputs(x, n):
    ops = errors(n)
    y = ops @ x
    environment = y.reshape(len(ops), -1) @ ops.reshape(len(ops), -1).conj().T
    bob = (y @ ops.conj().transpose(0, 2, 1)).sum(axis=0)
    return bob, environment


def information(n, x):
    b, e = outputs(x, n)
    return entropy(b) - entropy(e)


def calculate():
    w = singlet_encoder()
    state = w @ w.conj().T / 2
    h_error = entropy(np.diag([.9, 1 / 30, 1 / 30, 1 / 30]))
    _, e0 = outputs(state, 4)
    d_environment = 4 * h_error - entropy(e0)
    chain_sum = 0.
    rows = []
    for n in range(4, 0, -1):
        size = 2 ** (n - 1)
        blocks = state.reshape(2, size, 2, size)
        future = np.trace(blocks, axis1=0, axis2=2)
        b, e = outputs(state, n)
        b_h, e_h = outputs(future, n-1)
        d_e = h_error + entropy(e_h) - entropy(e)
        d_b = 1 + entropy(b_h) - entropy(b)
        chain_sum += d_e
        stats = []
        for axis in PAULIS[1:]:
            moment = np.einsum("ab,biaj->ij", axis, blocks)
            _, env_signed = outputs(moment, n-1)
            bias = np.abs(np.linalg.eigvalsh(env_signed)).sum()
            conditional = [(future + sign * moment) / 2 for sign in (1, -1)]
            masses = [float(np.trace(x).real) for x in conditional]
            mean_ic = sum(p * information(n-1, x / p) for p, x in zip(masses, conditional) if p > 1e-15)
            credit = mean_ic - entropy(b_h) + entropy(e_h)
            err = min(.5, max(0., (1 - bias) / 2))
            b_retention = 13/15 + 2/15 * np.log(2/15)
            bound = 1 - entropy(np.diag([err, 1-err])) - d_b / b_retention
            assert credit >= bound - 1e-10
            stats.append([float(bias), float(credit), float(bound)])
        np.testing.assert_allclose(stats, [stats[0]] * 3, atol=1e-10)
        rows.append(dict(future_sites=n-1, pauli_prediction_bias=stats[0][0],
                         true_replacement_credit=stats[0][1], certified_formula_rhs=stats[0][2],
                         environment_chain_increment_bits=d_e, bob_chain_increment_bits=d_b))
        state = future
    np.testing.assert_allclose(chain_sum, d_environment, atol=1e-10)
    return dict(input="uniform original four-spin singlet", p=.1, axes_tested=["X","Y","Z"],
                D_environment_bits=d_environment, rows=rows)


if __name__ == "__main__":
    print(json.dumps(calculate(), indent=2))
