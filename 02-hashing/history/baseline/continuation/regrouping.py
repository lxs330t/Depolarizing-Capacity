"""Certified physical regrouping checks. Run with Python 3 and NumPy.

Intervals use rational endpoints and the enclosed logarithms in certify.py.
The optional dense check independently uses the original eight physical sites.
"""
import argparse
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path

from certify import entropy_dist, entropy_term, four_spin_dictionary, log2_positive, outward, sqrt_bounds


def exact(x):
    return F(x), F(x)


def add(*intervals):
    return sum(a for a, _ in intervals), sum(b for _, b in intervals)


def scale(x, interval):
    a, b = interval
    return (x * a, x * b) if x >= 0 else (x * b, x * a)


def flag_weights(model):
    weights, alpha, trine, constant = model
    vi, vx, vy, vz = weights
    assert vx == vz and vi >= vy and vi >= vx + vy + vz
    ideal = 2 * vi - sum(weights)
    phase = vi - vy + 3 * trine
    assert ideal + 2 * (vx + vy + vz) + 3 * alpha + constant == 1
    assert phase + 2 * (vy + vx) + 3 * (alpha - trine) + constant == 1
    assert 0 < ideal < phase < 1
    return ideal, phase


def repeated_y(model, copies):
    """B and RB spectra (spin multiplicities dropped reversibly on Bob).

    One bit is shared by all copies. A branch has g spin-zero qubits,
    t trine outcomes and u constant outcomes. Only one pair of RB basis
    vectors has nonzero off-diagonal coupling in each reduced block.
    """
    weights, alpha, trine, constant = model
    vi, vx, vy, vz = weights
    assert vx == vz
    a, b, c = vi + vy, vx + vz, vi - vy
    sb, se = exact(0), exact(0)
    bob_mass, joint_mass = F(0), F(0)
    for g in range(copies + 1):
        for t in range(copies - g + 1):
            u = copies - g - t
            multiplicity = math.comb(copies, g) * math.comb(copies - g, t) * 3**t
            weight = alpha**t * constant**u / 2
            for h in range(g + 1):
                count = multiplicity * math.comb(g, h)
                direct = weight * a**(g-h) * b**h
                reverse = weight * a**h * b**(g-h)
                prob = direct + reverse
                bob_mass += count * prob
                sb = add(sb, scale(count, entropy_term(prob)))
                joint_mass += 2 * count * direct
                if h == 0:
                    coherence = c**g * trine**t / 2 if u == 0 else F(0)
                    assert direct >= coherence
                    se = add(se, scale(count, entropy_dist([direct-coherence, direct+coherence])))
                else:
                    se = add(se, scale(2 * count, entropy_term(direct)))
    assert bob_mass == joint_mass == 1
    score = add(scale(2, sb), scale(-2, se), exact(-1))
    return sb, se, score


def hash_certificate(p, u, rate, beta):
    length = 65536
    h4 = add(entropy_dist([u, 1-u]), scale(u, log2_positive(3)))
    kl = add(scale(u, log2_positive(u/p)), scale(1-u, log2_positive((1-u)/(1-p))))
    tail_exp = scale(length, kl)
    code_exp = scale(F(length, 2), add(exact(1-rate), scale(-1, h4)))
    assert tail_exp[0] > F(33, 4) and code_exp[0] > 67
    assert F(17, 16)**4 < 2
    f = F(1, 272) + F(length + 1, 2**67)
    assert f < F(1, 256) and (rate * length).denominator == 1
    assert 2**(length - int(rate * length)) > (length + 1)**2
    score_rate = rate - F(2, length) - 4*rate*f
    assert score_rate > beta
    return dict(length=length, p=str(p), cutoff=str(u), rate=str(rate), guaranteed_rate=str(beta),
                chernoff_exponent=outward(tail_exp), haar_exponent=outward(code_exp),
                failure_upper=str(f), certified_score_rate_lower=outward(exact(score_rate)))


def entropy_pauli(p):
    return add(entropy_dist([1-p, p]), scale(p, log2_positive(3)))


def length_dependent_floor(length, p):
    """Hashing lower witness at the requested even singlet length."""
    assert length >= 2 and length % 2 == 0
    h = length.bit_length()  # ceil(log2(length+1))
    j = math.isqrt(2 * length * h - 1) + 1
    cutoff = p + F(j, length)
    k = 0
    if cutoff < F(3, 4):
        k = max(0, math.floor(length*(1-entropy_pauli(cutoff)[1]) - 6*h))
    f = F(1, (length+1)**2) + F(1, (length+1)**4)
    return k, max(F(0), k-2-4*k*f)


def coarse_converse(p):
    low, high = sqrt_bounds(3*p*(1-p))
    flo, fhi = (3-2*p-2*high)/4, (3-2*p-2*low)/4
    assert 0 < flo <= fhi < F(3, 4)
    return scale(F(1, 2), add((entropy_pauli(flo)[0], entropy_pauli(fhi)[1]),
                              scale(-1, entropy_pauli(p))))


def ball_penalty(sites, epsilon):
    g = scale(1 + epsilon, entropy_dist([1/(1+epsilon), epsilon/(1+epsilon)]))
    return add(exact(14*sites*epsilon), scale(5, g))


def dense_check(scores):
    import numpy as np
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
    from check_local_gain import PauliChannel
    from probe_root4 import double_block_score

    channel = PauliChannel(.1)
    plus = np.array([1, 1j]) / math.sqrt(2)
    w = np.column_stack([np.kron(plus, plus), np.kron(plus.conj(), plus.conj())])
    _, measured = double_block_score(channel, w)
    reference = tuple(map(float, scores[2][2]))
    assert reference[0] - 2e-10 <= measured <= reference[1] + 2e-10
    return measured


def coherent_example(model):
    """Three active A4 cells, with a pure fourth cell to fill A8 x A8.

    Evaluate all physical spin flags. In particular the trine directions
    cannot be merged in this example. All values returned here are floating.
    """
    import itertools
    import numpy as np

    weights, alpha, trine, constant = model
    one = np.eye(2, dtype=complex)
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]], dtype=complex)
    z = np.diag([1., -1.])
    spin0 = sum(float(w) * np.einsum("ak,bm->abkm", s, s.conj())
                for s, w in zip([one, x, y, z], weights))
    directions = [-z, (z-math.sqrt(3)*x)/2, (z+math.sqrt(3)*x)/2]
    effects = [float(alpha)*one + float(trine)*s for s in directions]
    effects.append(float(constant)*one)
    maps = [spin0] + [effect.T.reshape(1, 1, 2, 2) for effect in effects]

    def entropy(matrix):
        vals = np.linalg.eigvalsh(matrix)
        assert vals.min() > -5e-13
        positive = vals[vals > 1e-15]
        return -float(positive @ np.log2(positive))

    def entropies(purification):
        rank, dim = purification.shape
        sites = dim.bit_length() - 1
        initial = np.outer(purification.ravel(), purification.ravel().conj())
        sb, se, mass = 0., 0., 0.
        for flags in itertools.product(maps, repeat=sites):
            state, left = initial, rank
            for i, block in enumerate(flags):
                right = 2**(sites-i-1)
                tensor = state.reshape(left, 2, right, left, 2, right)
                state = np.einsum("ikjlmn,abkm->iajlbn", tensor, block)
                left *= block.shape[0]
                state = state.reshape(left*right, left*right)
            bob = np.trace(state.reshape(rank, left//rank, rank, left//rank), axis1=0, axis2=2)
            sb += entropy(bob)
            se += entropy(state)
            mass += float(np.trace(bob).real)
        assert abs(mass - 1.) < 2e-12
        sa = entropy(purification @ purification.conj().T)
        return sa, sb, se, 2*sb-2*se-sa

    plus = np.array([1, 1j]) / math.sqrt(2)
    minus = plus.conj()
    gp, gm = np.kron(plus, plus), np.kron(minus, minus)
    bell = (np.kron(gp, plus) + np.kron(gm, minus)) / math.sqrt(2)
    product = np.kron(gp, minus)
    root = entropies(np.array([bell, product]) / math.sqrt(2))
    group = entropies(np.array([math.sqrt(.75)*gp, .5*gm]))
    outside = entropies(np.array([.5*plus, math.sqrt(.75)*minus]))
    conditional = entropies(np.array([plus/math.sqrt(3), math.sqrt(2/3)*minus]))
    pure = entropies(minus.reshape(1, 2))
    average = .75*conditional[3] + .25*pure[3]
    h = 1 - .75*conditional[0]
    d = float(flag_weights(model)[1])
    cut = [a+b-c for a, b, c in zip(group[:3], outside[:3], root[:3])]
    signed = cut[0]-2*cut[1]+2*cut[2]
    assert abs(signed - (root[3]-group[3]-outside[3])) < 2e-12
    cap = 2*d**2*group[0]-h
    assert root[3]-average <= cap + 2e-12 and abs(pure[3]) < 2e-12
    return dict(root_score=root[3], group_score=group[3], outside_score=outside[3],
                prob_plus=.75, plus_conditional_score=conditional[3], minus_conditional_score=pure[3],
                conditional_average=average, I_R_Z=h, C_Y=root[3]-average, C_Y_upper=cap,
                I_A=cut[0], I_B=cut[1], I_E=cut[2], signed_cut=signed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dense-check", action="store_true")
    args = parser.parse_args()
    p = F(1, 10)
    model = four_spin_dictionary(p)
    beta = F(11, 32)
    weights = {}
    for noise in [F(9, 100), p]:
        v, d = flag_weights(four_spin_dictionary(noise))
        assert v / 2 < beta and d**2 / 4 < beta
        weights[str(noise)] = dict(v=str(v), d=str(d), four_site_margin=str(beta-v/2),
                                   paired_y_margin=str(beta-d**2/4))
    v, d = flag_weights(model)
    four_penalty = ball_penalty(4, F(1, 2048))
    pair_penalty = ball_penalty(8, F(1, 256))
    assert four_penalty[1] < 4*beta - 2*v
    assert pair_penalty[1] < 8*beta - 2

    scores = {r: repeated_y(model, r) for r in [1, 2, 4, 8]}
    cuts = {}
    for r in [2, 4, 8]:
        sb, se, score = scores[r]
        hb, he, half = scores[r//2]
        ib = add(scale(2, hb), scale(-1, sb))
        ie = add(scale(2, he), scale(-1, se))
        signed = add(exact(1), scale(-2, ib), scale(2, ie))
        residual = add(score, scale(-2, half))
        assert max(signed[0], residual[0]) <= min(signed[1], residual[1])
        assert 0 <= ib[0] <= ib[1] <= 1 and 0 <= ie[0] <= ie[1] <= 1
        if r == 2:
            assert signed[0] > 0 and half[1] < 0
        if r == 4:
            assert signed[1] < 0 and score[0] > 0
        cuts[str(r)] = dict(I_A=1, I_B=outward(ib), I_E=outward(ie),
                            signed_cut=outward(signed), two_bin_score=outward(scale(2, half)))
    rate_grid = [(F(3, 50), F(8, 125), F(35, 64), F(17, 32)),
                 (F(9, 100), F(47, 500), F(51, 128), F(25, 64)),
                 (p, F(13, 125), F(45, 128), beta)]
    baselines = [hash_certificate(*params) for params in rate_grid]
    left_ideal = F(1)
    for record, (right, _, _, floor) in zip(baselines, rate_grid):
        margin = floor - left_ideal/2
        assert margin > F(1, 1000)
        record["four_site_margin_from_previous_endpoint"] = str(margin)
        left_ideal, _ = flag_weights(four_spin_dictionary(right))
    converse = coarse_converse(p)
    running = {}
    for m in [2**16, 2**22, 2**30]:
        k, lower = length_dependent_floor(m, p)
        lower = max(lower, beta*65536*(m//65536))
        running[str(m)] = dict(scalable_log_rank=k, lower_rate=outward(exact(lower/m)),
                               core_upper=outward(add(converse, exact(-lower/m))))
    limiting_gap = add(converse, entropy_pauli(p), exact(-1))
    result = dict(p=str(p), flat_common_y_scores={r: outward(s[2]) for r, s in scores.items()},
                  balanced_cuts=cuts, physical_replacement=baselines,
                  flagged_charged_weights=weights,
                  length_dependent_bounds=running, limiting_coarse_gap=outward(limiting_gap),
                  four_site_mean_defect_limit="1/8388608",
                  four_site_continuity_cost=outward(four_penalty),
                  eight_site_mean_defect_limit="1/131072",
                  eight_site_continuity_cost=outward(pair_penalty))
    if args.dense_check:
        result["floating_eight_physical_site_score"] = dense_check(scores)
        result["floating_coherent_exterior"] = coherent_example(model)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
