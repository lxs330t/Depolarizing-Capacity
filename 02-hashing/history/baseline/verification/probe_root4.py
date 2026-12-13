"""Score an actual-domain double-singlet flat input and construct single-block competitors.

A user may supply the four-by-s complex encoding isometry as a NumPy .npy
file. A random point is only a search point. No rank or optimizer is inferred
from a floating score. The noise always acts on the eight physical qubits.
"""
import argparse
import json
import math
from pathlib import Path

import numpy as np

from check_local_gain import (I2, PauliChannel, adj, entropy, nested_pauli_blocks,
                              pinched_env_entropy, refinements, swap_matrix)


def double_block_score(single, w):
    rank = w.shape[1]
    encoded = (np.kron(single.encoder, single.encoder) @ w / math.sqrt(rank)).ravel()
    state = np.outer(encoded, encoded.conj())
    eta = 1 - 4 * single.p / 3
    for i in range(8):
        left, right = 2**i, rank * 2**(7-i)
        a = state.reshape(left, 2, right, left, 2, right)
        marginal = np.trace(a, axis1=1, axis2=4)
        a *= eta
        for bit in range(2):
            a[:,bit,:,:,bit,:] += (1-eta)/2 * marginal
    bob = np.trace(state.reshape(256, rank, 256, rank), axis1=1, axis2=3)
    ell = math.log2(rank) + entropy(state) - entropy(bob)
    return ell, math.log2(rank) - 2*ell


def single_ledger(c, state, groups):
    base = c.entropies(state)
    # Because the same reduction is used at each node, the endpoint
    # difference computes the total compressed gain without revisiting parents.
    reduced = 2*base["b"] - 2*pinched_env_entropy(c, state, groups) - base["a"]
    return base["t"], reduced


def two_level_forest(channel, state, groups):
    t0, reduced0 = single_ledger(channel, state, groups)
    nodes = [(1., state)]
    for pair, eta in [((0,1), .55), ((1,2), .70)]:
        swap = adj(channel.encoder) @ swap_matrix(*pair) @ channel.encoder
        following = []
        for q, parent in nodes:
            following.extend((q*r, child) for r, child in refinements(parent, swap, eta)
                             if q*r > 1e-13)
        nodes = following
    tv = reducedv = 0.
    for q, leaf in nodes:
        true, red = single_ledger(channel, leaf, groups)
        tv += q * true
        reducedv += q * red
    gamma, compressed = tv - t0, reducedv - reduced0
    assert compressed <= gamma + 5e-9
    return t0, gamma, compressed


def examine(channel, w, level=4):
    np.testing.assert_allclose(adj(w) @ w, np.eye(w.shape[1]), atol=1.e-11, rtol=0)
    rank = w.shape[1]
    ell, root_score = double_block_score(channel, w)
    encoded = w.reshape(2, 2, rank)
    groups = nested_pauli_blocks()[level]
    external = max(0., channel.entropies(I2/2)["t"])  # pure state or pi_2
    target = root_score / 2
    rows = []
    for measured in (1, 0):
        v = encoded if measured == 1 else encoded.transpose(1,0,2)
        marginal = np.einsum("ijs,iks->jk", v, v.conj()) / rank
        eigenvalues, eigenvectors = np.linalg.eigh(marginal)
        eigbasis = eigenvectors[:, eigenvalues > 1e-12]
        d = eigbasis.shape[1]
        fourier = np.exp(2j*np.pi*np.outer(np.arange(d), np.arange(d))/d) / math.sqrt(d)
        for name, basis in [("eigenbasis", eigbasis),("fourier", eigbasis@fourier)]:
            base = h_cond = exact_gain = reduced_gain = total = 0.
            for vec in basis.T:
                f = np.einsum("j,ijs->is", vec.conj(), v)
                unnormalized = f @ adj(f)
                trace = np.trace(unnormalized).real
                if trace == 0:
                    continue
                weight = trace/rank
                state = unnormalized/trace
                t0, g, gr = two_level_forest(channel, state, groups)
                total += weight
                h_cond += weight * entropy(state)
                base += weight*t0
                exact_gain += weight*g
                reduced_gain += weight*gr
            assert abs(total - 1) < 1e-10
            lower = max(base, base+reduced_gain, external)
            rows.append(dict(measured_half=measured+1, basis=name,
                             h_X=math.log2(rank)-h_cond, start_score=base,
                             exact_gain=exact_gain, reduced_gain=reduced_gain,
                             m_X=target-base, external_score=external,
                             feasible_lower=lower, positive_residual=max(0.,target-lower)))
    assert min(row["h_X"] for row in rows) <= math.log2(rank)/2 + 1e-9
    return dict(p=channel.p, rank=rank, block_dimension=2**level, ell_root=ell,
                true_root_score=root_score, half_target=target, cuts=rows,
                smallest_tested_residual=min(row["positive_residual"] for row in rows))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--p", type=float, default=1e-5)
    cli.add_argument("--rank", type=int, choices=(1,2,3,4), default=4,
                     help="rank of test input if no isometry is supplied")
    cli.add_argument("--seed", type=int, default=5519)
    cli.add_argument("--isometry", type=Path,
                     help="NumPy file of 4 x s complex entries, columns orthonormal")
    cli.add_argument("--level", type=int, choices=range(7), default=4,
                     help="k=0,...,6 gives blocks of dimension 2^k")
    opt = cli.parse_args()
    if not 0 < opt.p < 1/4:
        cli.error("this probe treats 0 < p < 1/4")
    if opt.isometry:
        w = np.load(opt.isometry, allow_pickle=False)
        if w.ndim != 2 or w.shape[0] != 4 or not 1 <= w.shape[1] <= 4:
            cli.error("isometry must be a 4 x s matrix, 1 <= s <= 4")
    elif opt.rank == 4:
        w = np.eye(4)
    else:
        rng = np.random.default_rng(opt.seed)
        w, _ = np.linalg.qr(rng.normal(size=(4,opt.rank))+1j*rng.normal(size=(4,opt.rank)))
    c = PauliChannel(opt.p)
    out = examine(c, w, opt.level)
    if w.shape[1] == 4:
        np.testing.assert_allclose(out["true_root_score"],2*c.entropies(I2/2)["t"],atol=3e-9)
    if w.shape[1] == 4 and opt.p <= 1e-5:
        out["status"] = "R52 theorem certifies the maximally mixed global optimizer at this p"
        assert out["smallest_tested_residual"] < 2e-9
    else:
        out["status"] = "given feasible point; global optimality not certified"
    print(json.dumps(out, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
