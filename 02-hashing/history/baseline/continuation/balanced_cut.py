"""q=0 balanced-cut calculations at total Pauli probability 1/10.

The root score, comparison score and rate interval use rational enclosures.
The detailed 35-cut entropy table is an independent floating calculation
on the physical eight-spin state. Run with Python 3 and NumPy.
"""
import itertools
import json
import math
import sys
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path

import numpy as np

from certify import (entropy_dist, entropy_term, four_spin_dictionary, log2_positive,
                     maps_from_model, matrix_entropy, outward, sqrt_bounds)
from regrouping import add, entropy_pauli, exact, repeated_y, scale, length_dependent_floor

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "verification"))
from check_local_gain import entropy, singlet_encoder


P_NOISE = F(1, 10)
A, B = F(79, 65), F(47, 65)


def conditional_g(epsilon):
    return scale(1+epsilon, entropy_dist([1/(1+epsilon), epsilon/(1+epsilon)]))


def rational_instrument(model, trine_bits):
    """Contract the two irrational trine entries inward on the same dyadic grid."""
    _, alpha, beta, _ = model
    eps = F(1, 2**trine_bits)
    r = math.isqrt(3 * 2**(2*trine_bits)) * eps
    assert r*r <= 3 < (r+eps)**2
    zero, first_trine, constant = maps_from_model(model)
    maps = [zero, first_trine]
    for sign in [-1, 1]:
        effect = np.array([[alpha+beta/2, sign*r*beta/2],
                           [sign*r*beta/2, alpha-beta/2]], dtype=object)
        maps.append(effect.reshape(2, 2, 1, 1))
    maps.append(constant)
    return maps


def score_certificate(model, odd_first=A, odd_second=B, trine_bits=52, eigen_bits=44):
    """Use a rational trine contraction, then pay the exact channel-distance bound."""
    maps = rational_instrument(model, trine_bits)
    eps = F(1, 2**trine_bits)
    amplitude = np.array([[1, 0], [0, odd_first], [0, odd_second], [-1, 0]], dtype=object) * F(1, 2)
    assert np.array_equal(amplitude.T @ amplitude, np.eye(2, dtype=object)*F(1, 2))
    source = np.outer(amplitude.ravel(), amplitude.ravel()).reshape(4, 2, 4, 2)

    @lru_cache(maxsize=None)
    def block_entropy(entries, dim):
        return matrix_entropy(np.array(entries, dtype=object).reshape(dim, dim), bits=eigen_bits)

    total, mass = exact(-1), F(0)
    for first, second in itertools.product(maps, repeat=2):
        size = first.shape[-1] * second.shape[-1]
        rb = np.zeros((2*size, 2*size), dtype=object)
        for i, j in np.ndindex(4, 4):
            local = np.kron(first[i//2, j//2], second[i%2, j%2])
            rb += np.kron(local, source[i, :, j, :])
        bob = np.trace(rb.reshape(size, 2, size, 2), axis1=1, axis2=3)
        mass += np.trace(bob)
        total = add(total, scale(2, block_entropy(tuple(bob.flat), size)),
                    scale(-2, block_entropy(tuple(rb.flat), 2*size)))
    assert mass == 1
    error = 4*eps + 2*conditional_g(eps)[1]
    return total[0]-error, total[1]+error


def rank_two_rotation(model):
    """Certify a nonzero first derivative in the full rank-two physical Grassmannian."""
    z = F(1, 2**55)
    c, s = (1-z*z)/(1+z*z), 2*z/(1+z*z)
    score0 = score_certificate(model, trine_bits=102, eigen_bits=98)
    score1 = score_certificate(model, A*c-B*s, B*c+A*s, trine_bits=102, eigen_bits=98)
    diff = add(score1, scale(-1, score0))
    assert diff[0] > 0
    # At all angles, RB and B have minimum eigenvalue at least gamma.
    # In the entropy Hessian bound use 1/ln(2)<2, log2(1/gamma)<34.
    gamma = (4*P_NOISE/3)**8/512
    assert gamma > F(1, 2**34) and 16*34 + 32/gamma < 2**38
    theta_lower, theta_upper = 2*(z-z**3/3), 2*z
    error = 2**38*theta_upper/2
    derivative = diff[0]/theta_upper-error, diff[1]/theta_lower+error
    assert derivative[0] > 0
    return dict(tan_half_angle=str(z), score_gain=outward(diff, 25),
                derivative_at_root_bits_per_radian=outward(derivative, 6))


def capacity_interval(p):
    """One feasible Kianvash-Fanizza-Giovannetti flag, no optimized infimum used."""
    x = F(8241, 10**7)
    a2, b2 = 1-2*p+3*x, p/3-x
    assert a2+3*b2 == 1-p and b2+x == p/3
    aglo, aghi = sqrt_bounds(a2*x, bits=90)
    dlo, dhi = aglo-3*b2, aghi-3*b2
    assert dhi < 0
    tr = 1-2*x
    low = sqrt_bounds(tr*tr-4*dlo*dlo, bits=90)[0]
    high = sqrt_bounds(tr*tr-4*dhi*dhi, bits=90)[1]
    sm, lg = ((tr-high)/2, (tr-low)/2), ((tr+low)/2, (tr+high)/2)
    assert 0 < sm[0] <= sm[1] < F(1, 4) and F(1, 2) < lg[0] <= lg[1] < 1
    flag_entropy = add(scale(2, entropy_term(x)),
                       (entropy_term(sm[0])[0], entropy_term(sm[1])[1]),
                       (entropy_term(lg[1])[0], entropy_term(lg[0])[1]))
    hashing = add(exact(1), scale(-1, entropy_pauli(p)))
    return hashing, add(hashing, flag_entropy), flag_entropy


def multiply(a, b):
    ends = [x*y for x in a for y in b]
    return min(ends), max(ends)


def square_root(a):
    assert 0 <= a[0] <= a[1] <= 1
    return sqrt_bounds(a[0], bits=90)[0], sqrt_bounds(a[1], bits=90)[1]


def two_angle_certificate(p):
    """Certify an exact R01 degrading-map witness by a sign-changing root bracket."""
    b, w, eta = p/3, 1-2*p/3, 1-4*p/3
    y = F(976816, 10**6)
    bracket = F(825616804450, 10**12), F(825616804451, 10**12)
    ab, sy = square_root(exact((1-p)*b)), square_root(exact(1-y*y))

    def coordinates(x):
        sx = square_root(add(exact(1), scale(-1, multiply(x, x))))
        d = add(scale(w/2, add(exact(1), scale(-y, x))), scale(-1, multiply(multiply(ab, sx), sy)))
        n = add(scale(w/2, multiply(x, sy)), scale(-y, multiply(ab, sx)))
        delta = scale(eta/2, add(exact(y), scale(-1, x)))
        return sx, d, delta, add(multiply(d, multiply(n, n)),
                                 multiply(add(exact(2*b), scale(-1, d)), multiply(delta, delta)))

    left, right = (coordinates(exact(x))[3] for x in bracket)
    assert (left[1] < 0 < right[0]) or (right[1] < 0 < left[0])
    sx, d, delta, _ = coordinates(bracket)
    assert d[0] > 0 and delta[0] > 0
    big_x = add(scale(2, multiply(ab, sy)), scale(2*b, sx))
    big_z = add(exact(w*y), scale(2*b, bracket))
    bloch = square_root(add(multiply(big_x, big_x), multiply(big_z, big_z)))
    t = scale(F(1, 2), add(exact(1), bloch))
    assert F(1, 2) <= t[0] <= t[1] < 1
    hs = (entropy_dist([t[1], 1-t[1]])[0], entropy_dist([t[0], 1-t[0]])[1])
    he = entropy_dist([(w+eta*y)/2, b, b, (w-eta*y)/2])
    residuals = extension_check(float(p), float(sum(bracket)/2), float(y))
    return add(exact(1), hs, scale(-1, he)), dict(y=str(y), x_bracket=list(map(str, bracket)),
                                                   left_sign=outward(left, 22), right_sign=outward(right, 22),
                                                   floating_matrix_checks=residuals)


def extension_check(p, x, y):
    """Independent floating check of the two-angle frame and CZ recovery on a basis."""
    a, b = math.sqrt(1-p), math.sqrt(p/3)
    cp, sp = math.sqrt((1+x)/2), math.sqrt((1-x)/2)
    ce, se = math.sqrt((1+y)/2), math.sqrt((1-y)/2)
    e, ep = np.array([cp, sp]), np.array([-sp, cp])
    r = np.array([[a*ce, b*se], b*e, b*e, [b*ce, a*se]])
    h0, hz = r[0] @ e, r[3] @ e
    l0, lz = r[0] @ ep, r[3] @ ep
    d, n, delta = l0*l0+lz*lz, hz*l0+h0*lz, l0*l0-lz*lz
    t, v = b/math.sqrt(d), n/math.sqrt(d)
    frame = np.array([t*l0/b*e + v*lz/delta*ep, t*ep, t*ep,
                      -t*lz/b*e + v*l0/delta*ep])
    sign = np.ones((4, 4))
    for i, j in itertools.permutations(range(1, 4), 2):
        sign[i, j] = -1
    gram = r @ frame.T
    paulis = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
    cz = np.diag([1, 1, 1, -1])
    recovery = 0.
    for op in paulis:
        flagged = sum(np.kron(u @ op @ u, np.outer(f, f)) for u, f in zip(paulis, r))
        out = np.trace((cz @ flagged @ cz).reshape(2, 2, 2, 2), axis1=1, axis2=3)
        expected = (1-p)*op+(p/3)*sum(u @ op @ u for u in paulis[1:])
        recovery = max(recovery, float(np.linalg.norm(out-expected)))
    errs = dict(frame=float(np.linalg.norm(frame.T @ frame-np.eye(2))),
                twisted_symmetry=float(np.linalg.norm(gram-sign*gram.T)), recovery=recovery)
    assert max(errs.values()) < 2e-10
    return errs


def local_noise(rho, sites):
    """Apply the physical depolarizer on the leading qubits, preserving the reference."""
    state = np.array(rho, copy=True)
    dim = len(state)
    shrink = 1 - 4*float(P_NOISE)/3
    for site in range(sites):
        left = 2**site
        right = dim//(2*left)
        t = state.reshape(left, 2, right, left, 2, right)
        traced = np.trace(t, axis1=1, axis2=4)
        t *= shrink
        for bit in (0, 1):
            t[:, bit, :, :, bit, :] += (1-shrink)/2 * traced
    return state


def physical_entropies(amplitude, sites):
    dim, ref = amplitude.shape
    rb = local_noise(np.outer(amplitude.ravel(), amplitude.ravel().conj()), sites)
    bob = np.trace(rb.reshape(dim, ref, dim, ref), axis1=1, axis2=3)
    sa, sb, se = entropy(amplitude.conj().T @ amplitude), entropy(bob), entropy(rb)
    return dict(a=sa, b=sb, e=se, t=2*(sb-se)-sa, ell=sa+se-sb)


def cut_support_certificate():
    """Exact integer contractions of the two codewords and both signs of YY."""
    g0, g1 = np.zeros((2, 16), dtype=object)
    g0[[5, 6, 9, 10]] = [1, -1, -1, 1]
    g1[[3, 12]] = 2
    g1[[5, 6, 9, 10]] = -1
    gg, gh, hg, hh = (np.kron(i, j) for i, j in itertools.product((g0, g1), repeat=2))
    words = [(3*gg-hh, 24**2), (79*gh+47*hg, 3*(8*65)**2)]
    assert sum(F(v @ v, d) for v, d in words) == 1
    best, purity = F(0), F(0)
    for u in itertools.combinations(range(8), 4):
        v = tuple(i for i in range(8) if i not in u)
        reordered = [(z.reshape((2,)*8).transpose(u+v).reshape(16, 16), d) for z, d in words]
        for sign in (1, -1):
            target = [(3*gg-sign*hh, 2*12**2), (gh+sign*hg, 96)]
            prob = sum(F((s.ravel() @ t)**2, ds*dt) for s, ds in reordered for t, dt in target)
            best = max(best, prob)
        rho = sum((F(1, d)*(z @ z.T) for z, d in reordered), np.zeros((16, 16), dtype=object))
        purity += 16*sum((rho*rho).flat)
    assert best < F(97, 100)
    return best, purity/70


def paired_gram_check(amplitude, mean_purity):
    """Weight-zero/one physical errors give a nontrivial exact cut support test at n=4."""
    paulis = (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))
    def apply_one(state, site, pauli):
        tensor = state.reshape((2,)*8+(2,))
        acted = np.tensordot(pauli, tensor, axes=(1, site))
        return np.moveaxis(acted, 0, site).reshape(256, 2)

    single = {(i, a): apply_one(amplitude, i, op) for i in range(8) for a, op in enumerate(paulis)}
    mass = (1-P_NOISE)**8+8*P_NOISE*(1-P_NOISE)**7
    weights = np.array([float((1-P_NOISE)**8/mass)]+[float(P_NOISE/3*(1-P_NOISE)**7/mass)]*24)
    vectors = np.array([amplitude.ravel()]+[s.ravel() for s in single.values()])
    v = vectors*np.sqrt(weights[:, None])
    gram = v @ v.conj().T
    np.testing.assert_allclose(np.diag(gram), weights, atol=2e-14, rtol=0)
    nu = float(2*math.sqrt(float((1-P_NOISE)*P_NOISE/3))+2*P_NOISE/3)
    second = sum(abs(np.vdot(amplitude, apply_one(single[i, a], j, op)))**2
                 for i, j in itertools.combinations(range(8), 2)
                 for a in range(3) for op in paulis)
    first = sum(abs(np.vdot(amplitude, s))**2 for s in single.values())
    moment = 1+nu*first+nu*nu*second
    raw = float(np.sum(abs(gram)**2/np.sqrt(weights[:, None]*weights[None, :])))
    c = float(-weights @ np.log2(weights)-entropy(gram))
    assert c <= math.log2(raw)+1e-12
    assert raw*float(mass) <= moment+1e-12 and moment <= mean_purity+1e-12
    return dict(kept_mass=str(mass), dimension=len(weights), coherence=c,
                sandwiched_renyi_2=math.log2(raw), low_weight_moment=float(moment))


def all_cuts(certified):
    enc = singlet_encoder()
    logical = np.array([[1., 0.], [0., float(A)], [0., float(B)], [-1., 0.]])/2
    amplitude = np.kron(enc, enc) @ logical
    root = physical_entropies(amplitude, 8)
    assert float(certified[0]) <= root["t"] <= float(certified[1])
    rows, purity_sum = [], 0.
    for u in itertools.combinations(range(8), 4):
        if 0 not in u:
            continue
        v = tuple(i for i in range(8) if i not in u)
        block = amplitude.reshape((2,)*9).transpose(u+v+(8,)).reshape(16, 16, 2)
        sides = []
        for b in (block, block.transpose(1, 0, 2)):
            b = b.reshape(16, 32)
            vals, vecs = np.linalg.eigh(b @ b.conj().T)
            keep = vals > 1e-13
            side = physical_entropies(vecs[:, keep]*np.sqrt(vals[keep]), 4)
            purity_sum += 16*float(vals @ vals)
            sides.append(side)
        s, t = sides
        ia, ib, ie = (s[k]+t[k]-root[k] for k in ("a", "b", "e"))
        signed = ia-2*ib+2*ie
        assert abs(signed-(root["t"]-s["t"]-t["t"])) < 2e-9
        rows.append(dict(U="".join(str(i+1) for i in u), V="".join(str(i+1) for i in v),
                         t_U=s["t"], t_V=t["t"], ell_U=s["ell"], ell_V=t["ell"],
                         I_A=ia, I_B=ib, I_E=ie, signed=signed,
                         after_better_physical_side=signed-abs(s["t"]-t["t"])))
    assert len(rows) == 35
    conditional = []
    for probs in ([F(1, 4), B*B/4], [A*A/4, F(1, 4)]):
        weight = sum(probs)
        c = enc @ np.diag(np.sqrt([float(x/weight) for x in probs]))
        conditional.append(dict(prob=str(weight), score=physical_entropies(c, 4)["t"]))
    starting = sum(float(F(item["prob"]))*item["score"] for item in conditional)
    original = rows[0]
    pre = np.kron(enc, np.eye(2)) @ logical
    bu_v = entropy(local_noise(pre @ pre.T, 4))
    rho_u = logical.reshape(2, 2, 2)
    diag = np.sum(rho_u*rho_u, axis=(1, 2))
    eu = physical_entropies(enc @ np.diag(np.sqrt(diag)), 4)["e"]
    i_reu = root["a"] + eu - bu_v
    assert 0 <= i_reu <= root["ell"] and i_reu <= original["ell_U"]
    return dict(root=root, mean_normalized_half_purity=purity_sum/70,
                typical_error_gram=paired_gram_check(amplitude, purity_sum/70),
                best_physical_side=max(max(x["t_U"], x["t_V"]) for x in rows),
                min_after_better_side=min(x["after_better_physical_side"] for x in rows),
                original_cut_z=dict(branches=conditional, start=starting, full_refinement_gain=-starting,
                                    external_score=0, I_R_E_U=i_reu,
                                    I_V_E_U_given_R=original["ell_U"]-i_reu),
                cuts=rows)


def haar_example(hashing, flag_upper):
    """Finite scalars in the existence proof, without constructing a huge code."""
    n, m, cutoff = 65536, 131072, F(3, 25)
    k = n//2
    exp2 = scale(F(m, 2), add(exact(F(3, 4)), scale(-1, entropy_pauli(cutoff))))
    assert exp2[0] > 1900
    # exp(-m/1250) < 2^-149, checked with ln 2 < 0.70.
    assert F(m, 1250) > F(7, 10)*149
    assert (n+1)**2 < 2**33
    f = F(1, 2**146)  # includes the Markov factor 4 for the full channel
    leak = add(entropy_dist([f, 1-f]), exact(2*k*f))[1]
    assert leak < F(1, 2**129)
    local_amp = F(n//2+1, n//2-3)*F(n, n-3)**4
    assert local_amp**2/8 < F(1, 6)
    log_deficit = add(exact(4), scale(4, log2_positive(n+1)))[1]
    half = n*(2*hashing[1]-1) + 3*log_deficit
    joint_lower = k-1
    assert half < 0 and n*flag_upper[1]+half < joint_lower
    return dict(n=n, joint_score_lower=joint_lower, joint_score_upper=k,
                log_rank_parent=k, full_parent_leak_upper="2^-129",
                all_in_code_leak_upper="2^-64", all_half_scores_upper=outward(exact(half), 6)[1],
                all_after_better_side_lower=outward(exact(joint_lower-2*half), 6)[0],
                best_balanced_physical_replacement_upper=outward(exact(n*flag_upper[1]+half), 6)[1],
                certified_single_competitor_score=11*n//32,
                certified_double_flat_competitor_score=2*11*n//32)


def main():
    model = four_spin_dictionary(P_NOISE)
    score = score_certificate(model)
    competitor = repeated_y(model, 2)[2]
    assert score[0] > F(187, 1000) and competitor[0] > score[1]
    assert A*A+B*B == 2 and (A*B)**2 < 1
    hashing, upper, width = capacity_interval(P_NOISE)
    root = all_cuts(score)
    best_y, purity = cut_support_certificate()
    assert abs(float(purity)-root["mean_normalized_half_purity"]) < 2e-12
    u = F(3, 25)
    nu_hi = 2*sqrt_bounds((1-P_NOISE)*P_NOISE/3)[1]+2*P_NOISE/3
    inclusion_coefficient = (F(1, 2)-2*u)/(2*(1-2*u))
    assert nu_hi**2 < inclusion_coefficient == F(13, 76)
    lower = length_dependent_floor(2**30, P_NOISE)[1]/2**30
    refined, angle_witness = two_angle_certificate(P_NOISE)
    assert refined[1] < upper[0]
    assert hashing[0] > F("0.372508156338") and refined[1] < F("0.429457658059")
    assert refined[1]-hashing[0] < F("0.056949501720")
    result = dict(p=str(P_NOISE), finite_score_interval=outward(score, 8),
                  competitor_interval=outward(competitor), eig_minor_PT=str(((A*B)**2-1)/16),
                  fixed_rank_rotation=rank_two_rotation(model),
                  max_common_y_mass_over_70_oriented_cuts=str(best_y),
                  exact_mean_normalized_purity=str(purity),
                  finite_optimality_gap_lower=outward(exact(competitor[0]-score[1]), 8)[0],
                  inclusion_coefficient_squared=str(inclusion_coefficient),
                  rate_hashing=outward(hashing), kfg_flag_upper=outward(upper), kfg_width=outward(width),
                  two_angle_witness=angle_witness, two_angle_upper=outward(refined),
                  certified_rate_width=outward(add(refined, scale(-1, hashing))),
                  core_upper_at_2_pow_30=outward(add(refined, exact(-lower)))[1],
                  haar_finite=haar_example(hashing, refined), floating_physical_cuts=root)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
