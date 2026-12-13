"""Spin-sector success weights, uniform entropy costs, and a five-qubit channel check.

Run from any directory. The probability and tail checks use integers or directed
Decimal arithmetic. The explicitly labelled five-qubit diagnostic uses NumPy.
"""
import json
import math
from decimal import Decimal, localcontext, ROUND_CEILING
from fractions import Fraction


def spin_counts(m):
    """Dimensions in the physical Hilbert space, indexed by twice the spin."""
    out = {}
    for j2 in range(m % 2, m + 1, 2):
        k = (m - j2) // 2
        count = math.comb(m, k) - (math.comb(m, k - 1) if k else 0)
        out[j2] = (j2 + 1) * count
    assert sum(out.values()) == 2**m
    return out


def convolve(left, right):
    counts = {}
    for i, x in left.items():
        for j, y in right.items():
            counts[i + j] = counts.get(i + j, 0) + x * y
    return counts


def polygon_success(lengths):
    """The bad event has a unique segment with spin greater than all others' sum."""
    assert sum(lengths) % 2 == 0
    laws = [spin_counts(m) for m in lengths]
    bad = 0
    for i, this in enumerate(laws):
        rest = {0: 1}
        for j, law in enumerate(laws):
            if j != i:
                rest = convolve(rest, law)
        bad += sum(num * sum(c for k, c in rest.items() if k < s)
                   for s, num in this.items())
    return 1 - Fraction(bad, 2**sum(lengths))


def uniform_certificate():
    # E[J] >= (3/sqrt(20)-1/32)*sqrt(m) for m>=256.
    # The two radical estimates below imply mean(sum J)>=5 sqrt(n)/2.
    assert Fraction(67, 100)**2 < Fraction(9, 20)
    assert (Fraction(67, 100) - Fraction(1, 32))**2 * Fraction(256, 257) > Fraction(25, 64)
    small_sum = Fraction(23, 59)
    large_spin = Fraction(8, 7)**4 * Fraction(15, 16) * Fraction(257, 4096)
    assert small_sum + large_spin < Fraction(1, 2)
    return str(1 - small_sum - large_spin)


def upper_lambda(n):
    assert n >= 4096 and n % 2 == 0
    with localcontext() as c:
        c.prec = 55
        # Decimal.ln is correctly rounded to nearest. Widen each log by one ulp.
        upper_ln = Decimal((n + 15) // 16 + 1).ln().next_plus()
        lower_ln2 = Decimal(2).ln().next_minus()
        c.rounding = ROUND_CEILING
        upper = Decimal(672) * (upper_ln / lower_ln2 + 1) / n
        return str(upper.quantize(Decimal('1e-16')))


def six_segment_tail(n):
    assert n >= 6 and n % 2 == 0
    with localcontext() as c:
        c.prec = 55
        ln_num_hi = Decimal(n+6).ln().next_plus()
        ln_den_lo = Decimal(6).ln().next_minus()
        ln2_lo = Decimal(2).ln().next_minus()
        c.rounding = ROUND_CEILING
        log = (ln_num_hi - ln_den_lo) / ln2_lo
        value = 2 * (30 + Decimal(1038) / 13 * (log+1)) / n
        return str(value.quantize(Decimal('1e-17')))


def check_spin_ratios():
    for m in range(3, 80, 2):
        a = (m-1)//2
        q = spin_counts(m)
        for x in range(a):
            ratio = Fraction(q[2*x+3],q[2*x+1])
            assert ratio == Fraction((x+2)**2*(a-x),(x+1)**2*(a+x+3))
    for m in range(1, 16, 2):
        assert polygon_success([m]*6) >= Fraction(13,16)


def model_check():
    import numpy as np

    def unit(length, *terms):
        v = np.zeros(length)
        for idx, weight in terms:
            v[idx] = weight
        return v / np.linalg.norm(v)

    doublets = [
        [unit(8, (2, 1), (4, -1)), unit(8, (1, 2), (2, -1), (4, -1))],
        [unit(8, (3, 1), (5, -1)), unit(8, (3, 1), (5, 1), (6, -2))],
    ]
    basis = np.eye(2)
    W = {}
    for a in range(2):
        for b in range(2):
            W[a, b] = np.column_stack([
                np.kron(np.kron(doublets[a][i], basis[b]), basis[h])
                for i in range(2) for h in range(2)])
    J = (W[0, 1] - W[1, 0]) / math.sqrt(2)
    assert np.max(abs(J.T @ J - np.eye(4))) < 1e-14
    plus = unit(4, (1, 1), (2, 1))
    sigma = (np.diag([1., 0, 0, 0]) + np.outer(plus, plus)) / 2
    averaged = sum(w @ sigma @ w.T for w in W.values()) / 4
    coupled = J @ sigma @ J.T
    # Collective spin generators of the first four physical positions annihilate J.
    identity = np.eye(2)
    for axis in [np.array([[0, 1], [1, 0]]), np.diag([1, -1])]:
        total = np.zeros((32, 32))
        for i in range(4):
            term = np.ones((1, 1))
            for j in range(5):
                term = np.kron(term, axis if j == i else identity)
            total += term
        assert np.max(abs(total @ J)) < 1e-14

    def damp(mat, reflen):
        dims = [reflen] + [2] * 5
        out = mat.reshape(dims * 2)
        num_axes = len(dims)
        for i in range(1, num_axes):
            moved = np.moveaxis(out, (i, i + num_axes), (0, 1))
            marginal = moved[0, 0] + moved[1, 1]
            moved = (13 / 15) * moved
            moved[0, 0] += marginal / 15
            moved[1, 1] += marginal / 15
            out = np.moveaxis(moved, (0, 1), (i, i + num_axes))
        return out.reshape(mat.shape)

    def entropy(eig):
        assert min(eig) > -1e-12
        eig = eig[eig > 1e-14]
        return float(-eig @ np.log2(eig))

    def scores(state):
        p, v = np.linalg.eigh(state)
        mask = p > 1e-14
        purification = (v[:, mask] * np.sqrt(p[mask])).T.flatten()
        rb = damp(np.outer(purification, purification), sum(mask))
        b = damp(state, 1)
        ic = entropy(np.linalg.eigvalsh(b)) - entropy(np.linalg.eigvalsh(rb))
        return dict(rank=int(sum(mask)), Ic=ic, signed=2 * ic - entropy(p))

    return {"p": 0.10, "before": scores(averaged), "singlet": scores(coupled)}


if __name__ == "__main__":
    check_spin_ratios()
    ps = {}
    for n in [4, 6, 8, 12, 16, 32, 64, 128, 256]:
        parts = [(n + i) // 4 for i in range(4)]
        s = polygon_success(parts)
        ps[n] = {"lengths": parts, "success_exact": str(s), "decimal": float(s)}
    assert polygon_success([2] * 4) == Fraction(61, 64)
    print(json.dumps(dict(
        four_segments=ps, uniform_success_lower=uniform_certificate(),
        lambda_upper_bit_per_pair={n: upper_lambda(n) for n in (2**22, 2**30, 2**48)},
        six_segment_lambda_upper={n: six_segment_tail(n) for n in (2**22, 2**30, 2**48)},
        five_qubit_floating_diagnostic=model_check()), indent=2))
