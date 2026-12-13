"""Exact four-spin channel dictionary and finite entropy certificates.

Run with Python 3 and NumPy. Matrix arithmetic in the proof uses Python
integers or Fraction. Only decimal logarithms use rounding, enclosed below.
"""
import json
import math
from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import lru_cache

import numpy as np


@lru_cache(maxsize=16384)
def log_int(x):
    assert x >= 1
    if x == 1:
        return F(0), F(0)
    with localcontext() as ctx:
        ctx.prec = 55
        # Decimal.ln is correctly rounded to nearest. The adjacent values
        # enclose the true logarithm, including when x is an exact power.
        v = Decimal(x).ln()
        return F(v.next_minus()), F(v.next_plus())


def log2_positive(x):
    x = F(x)
    a, b = log_int(x.numerator)
    c, d = log_int(x.denominator)
    e, f = log_int(2)
    ends = [(y / z) for y in (a - d, b - c) for z in (e, f)]
    return min(ends), max(ends)


def entropy_term(x):
    x = F(x)
    if x == 0:
        return F(0), F(0)
    assert 0 < x <= 1
    lo, hi = log2_positive(x)
    return -x * hi, -x * lo


def entropy_dist(weights):
    pairs = [entropy_term(x) for x in weights]
    return sum(a for a, _ in pairs), sum(b for _, b in pairs)


@lru_cache(maxsize=16384)
def H(radius):
    return entropy_dist([(1 + radius) / 2, (1 - radius) / 2])


def sqrt_bounds(x, bits=56):
    scale = 1 << bits
    v = math.isqrt(x.numerator * scale**2 // x.denominator)
    return F(v, scale), min(F(v + 1, scale), F(1))


def outward(pair, places=12):
    scale = 10**places
    def fmt(k):
        sign = "-" if k < 0 else ""
        return f"{sign}{abs(k)//scale}.{abs(k)%scale:0{places}d}"
    return [fmt(math.floor(pair[0] * scale)), fmt(math.ceil(pair[1] * scale))]


def four_spin_dictionary(p):
    """Recover the exact multiplicity instrument from four physical sites."""
    aa, bb = p.numerator, p.denominator
    v = np.zeros((2, 16), dtype=object)
    v[0, [5, 6, 9, 10]] = [1, -1, -1, 1]
    v[1, [3, 12]] = 2
    v[1, [5, 6, 9, 10]] = -1
    signs = np.array([[1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]], dtype=object)
    one_down = [1, 2, 4, 8]
    den = (3 * bb)**4
    logical = {}
    trines = {}
    top = {}
    for a, b in np.ndindex(2, 2):
        state = np.outer(v[a], v[b])
        for i in range(4):
            left, right = 2**i, 2**(3-i)
            tensor = state.reshape(left, 2, right, left, 2, right)
            traced = np.trace(tensor, axis1=1, axis2=4)
            tensor *= 3*bb - 4*aa
            for bit in range(2):
                tensor[:, bit, :, :, bit, :] += 2*aa*traced
        # sqrt normalization is 2 per code vector and another sqrt(3)
        # for each logical 1. Odd remaining powers are kept symbolic.
        for c, d in np.ndindex(2, 2):
            numerator = v[c] @ state @ v[d]
            parity = a+b+c+d
            if parity % 2:
                assert numerator == 0
            logical[a,b,c,d] = F(numerator, 16 * den * 3**(parity//2))
        block = signs @ state[np.ix_(one_down, one_down)] @ signs.T
        assert all(block[i,j] == 0 for i,j in np.ndindex(3,3) if i != j)
        # The physical matrix element below still has /sqrt(3) if a+b is odd.
        norm = 4 * den * 3**((a+b)//2)
        trines[a,b] = [F(3 * block[i,i], 4*norm) for i in range(3)]
        top[a,b] = F(5*state[0,0], norm)

    vI = (logical[0,0,0,0]+logical[0,1,0,1])/2
    vZ = logical[0,0,0,0]-vI
    vX = (logical[0,0,1,1]+logical[0,1,1,0])/2
    vY = logical[0,0,1,1]-vX
    weights = (vI, vX, vY, vZ)
    for a,b,c,d in np.ndindex(2,2,2,2):
        expected = ((a,b) == (c,d))*(vI+(-1)**(a+b)*vZ)
        expected += ((1-a,1-b) == (c,d))*(vX+(-1)**(a+b)*vY)
        assert logical[a,b,c,d] == expected
    alpha = (trines[0,0][0]+trines[1,1][0])/2
    beta = (trines[1,1][0]-trines[0,0][0])/2
    for a in range(2):
        sign = (-1)**a
        assert trines[a,a] == [alpha-sign*beta, alpha+sign*beta/2, alpha+sign*beta/2]
        assert trines[a,1-a] == [0, -3*beta/2, 3*beta/2]
    assert top[0,0] == top[1,1] and top[0,1] == top[1,0] == 0
    assert sum(weights)+3*alpha+top[0,0] == 1 and min(weights) > 0 and 0 < beta < alpha
    return weights, alpha, beta, top[0,0]


def radial_certificate(model, penalty=F(0), end_bits=10):
    weights, alpha, beta, p2 = model
    p0, p1 = sum(weights), 3*alpha
    w = [x/p0 for x in weights]
    t = max(abs(2*(w[0]+x)-1) for x in w[1:])
    s = beta/alpha
    hw, ht = entropy_dist(w)[0], H(t)[0]
    assert t < F(99,100) and 2*p0 < F(4,3)
    entropy_factor = 1 + 2*p2 - penalty
    assert entropy_factor*(end_bits+1)/2 > F(16,3)
    stop = 1-F(1,2**end_bits)
    intervals = [(F(0), stop)]
    accepted = []
    while intervals:
        left, right = intervals.pop()
        radial = sqrt_bounds(s*s + (1-s*s)*right*right, max(56,end_bits+24))[1]
        upper = 2*p0*(H(left*t)[1]-left*ht-(1-right)*hw)
        upper -= 2*p1*H(radial)[0]+entropy_factor*H(right)[0]
        if upper < 0:
            accepted.append((left, right, upper))
        else:
            assert right-left > F(1, 2**(end_bits+26)), "radial certificate did not close"
            mid = (left+right)/2
            intervals.extend([(left,mid), (mid,right)])
    assert sum(b-a for a,b,_ in accepted) == stop
    upper = max(x for _,_,x in accepted)
    return {"intervals": len(accepted), "covered": str(stop), "entropy_penalty": str(penalty),
            "largest_cell_upper_enclosure": outward((upper,upper),26),
            "pure_endpoint": "last interval by tangent and binary entropy, pure score zero"}


def low_noise_certificate():
    p = F(17,1000)
    g = ((1+3*(1-4*p/3)**4)/4)**2
    eps = 1-(1-p)**8/g
    assert g > F(872,1000) and eps < F(1205,10**6)
    e = F(1205,10**6)
    d, q = 4, F(21,25)
    ln2 = log_int(2)[1]
    ln_inv = log2_positive(1/e)[1]*ln2
    de = d*d*(2*e*ln_inv+e)/(2*(1-e))
    db = max(e*d*d/(1-q), d*d*ln2*(entropy_dist([e,1-e])[1]
             +e*log2_positive(F(d-1))[1])/(2*q*q))
    assert db < F(121,1000) and de < F(140,1000)
    bound = 3-F(872,1000)*(4-2*(F(121,1000)+F(140,1000)))
    assert bound < -F(3,100)
    return {"p_max": str(p), "P_good_lower": "0.872", "conditional_error_upper": str(e),
            "bob_loss_upper": outward((db,db)), "eve_ratio_upper": outward((de,de)),
            "signed_coefficient_upper": str(bound)}


def matrix_entropy(matrix, bits=54):
    """Enclose entropy of a subnormalized rational PSD matrix with real spectrum."""
    dim = len(matrix)
    denom = math.lcm(*(F(x).denominator for x in matrix.flat))
    a = np.array([[int(F(x)*denom) for x in row] for row in matrix], dtype=object)
    assert np.array_equal(a,a.T)
    # Faddeev-LeVerrier on integers. The jth characteristic coefficient
    # of the original matrix is c[j]/denom**j.
    ident = np.eye(dim, dtype=object)
    trace_poly = ident.copy()
    coeff = [1]
    for j in range(1,dim+1):
        trace_poly = a @ trace_poly
        tr = sum(trace_poly.diagonal())
        assert tr % j == 0
        coeff.append(-tr//j)
        trace_poly += coeff[-1]*ident
    assert not trace_poly.any()
    assert all((-1)**j*c >= 0 for j,c in enumerate(coeff))
    @lru_cache(maxsize=None)
    def num_above(x):
        # Shift the characteristic polynomial of a by x*denom.
        y = x*denom
        offset, denominator = y.numerator, y.denominator
        power = 1
        vals = [1]
        for c in coeff[1:]:
            # Coefficients of q^j P_j((z+offset)/q), with q positive.
            # The shift and the change of scale preserve positive-root counts.
            power *= denominator
            shifted = [0]*(len(vals)+1)
            for i,v in enumerate(vals):
                shifted[i] += v
                shifted[i+1] += offset*v
            shifted[-1] += c*power
            vals = shifted
        signs = [v > 0 for v in vals if v]
        # Descartes is exact for a real-rooted polynomial.
        return sum(u != v for u,v in zip(signs, signs[1:]))
    assert num_above(F(1)) == 0
    lo = hi = F(0)
    for j in range(num_above(F(0))):
        x, y = F(0), F(1)
        for _ in range(bits):
            mid = (x+y)/2
            if num_above(mid) > j:
                x = mid
            else:
                y = mid
        l, u = entropy_term(x)
        # Variation of -v log2(v) on an interval of length delta is at
        # most delta*(log2(1/delta)+2/ln(2)).
        margin = F(bits+4, 2**bits)
        lo += max(F(0), l-margin)
        hi += u+margin
    return lo, hi


def maps_from_model(model):
    weights, alpha, beta, p2 = model
    mats = []
    for dim in (2,1,1):
        mats.append(np.zeros((2,2,dim,dim), dtype=object))
    for a,b in np.ndindex(2,2):
        mats[0][a,b,a,b] = weights[0]+(-1)**(a+b)*weights[3]
        mats[0][a,b,1-a,1-b] = weights[1]+(-1)**(a+b)*weights[2]
        if a == b:
            mats[1][a,b,0,0] = alpha-(-1)**a*beta
            mats[2][a,b,0,0] = p2
    return mats


def projected_score(model, double):
    # Tensor order is physical logical input followed by a reference bit.
    if double:
        # A purification of (I + Y tensor Y)/4, with rational amplitudes.
        amps = np.zeros((4,2), dtype=object)
        amps[0,0], amps[3,0], amps[1,1], amps[2,1] = F(1,2), -F(1,2), F(1,2), F(1,2)
        source = np.outer(amps.ravel(), amps.ravel()).reshape(4,2,4,2)
    else:
        ident = np.eye(2,dtype=object).ravel()
        source = (np.outer(ident,ident)*F(1,2)).reshape(2,2,2,2)
    maps = maps_from_model(model)
    mult = [1,3,1]
    cases = [(i,j) for i in range(3) for j in range(3)] if double else [(i,) for i in range(3)]
    lower = upper = F(-1)  # Both projectors have input entropy one bit.
    trace = F(0)
    for case in cases:
        size = math.prod(maps[i].shape[-1] for i in case)
        rb = np.zeros((2*size,2*size), dtype=object)
        for a,b in np.ndindex(source.shape[0],source.shape[0]):
            if double:
                m = np.kron(maps[case[0]][a//2,b//2],maps[case[1]][a%2,b%2])
            else:
                m = maps[case[0]][a,b]
            rb += np.kron(m,source[a,:,b,:])
        bob = np.trace(rb.reshape(size,2,size,2),axis1=1,axis2=3)
        count = math.prod(mult[i] for i in case)
        trace += count*sum(bob.diagonal())
        bl,bu = matrix_entropy(bob)
        el,eu = matrix_entropy(rb)
        lower += 2*count*(bl-eu)
        upper += 2*count*(bu-el)
    assert trace == 1
    return lower,upper


def main():
    low = low_noise_certificate()
    tenth = four_spin_dictionary(F(1,10))
    radial = radial_certificate(tenth)
    high = four_spin_dictionary(F(7,40))
    high_radial = radial_certificate(high, F(13,16),64)
    ident_weight = 2*high[0][0]-sum(high[0])
    double_coeff = ident_weight-(1-ident_weight)*F(13,16)
    assert 0 < ident_weight < 1 and double_coeff < 0
    tenth_id = 2*tenth[0][0]-sum(tenth[0])
    assert F(1,2) < tenth_id < 1
    log3_lo, log3_hi = log2_positive(3)
    flat_upper = ((1+2*tenth_id-log3_hi)/2,(1+2*tenth_id-log3_lo)/2)
    assert tenth_id/2 < flat_upper[0] < flat_upper[1] < F(357949,10**6)
    a_low = projected_score(four_spin_dictionary(F(1,100)), False)
    yy = projected_score(tenth, True)
    yy_right = projected_score(four_spin_dictionary(F(29,250)), True)
    pi = projected_score(tenth, False)
    assert yy[0] > F(212530150318,10**12) and pi[1] < 0
    assert yy_right[0] > F(2318592359,10**12)
    p = F(1,5)
    u,v = 1-p,p/3
    collision = (u**4+3*v**4)/(u*u+3*v*v)+3*(2*u*u*v*v+2*v**4)/(2*u*v+2*v*v)
    click = 4*(1-collision)/3
    err = (1-click)**15/2
    h_lo,h_hi = entropy_dist([err,1-err])
    gain = (1-2*h_hi,1-2*h_lo)
    assert gain[0] > F(95087,100000)
    print(json.dumps({
        "rigorous": True, "low_noise": low, "radial_at_one_tenth": radial,
        "spin_dictionary_at_one_tenth": [[str(x) for x in tenth[0]], *map(str,tenth[1:])],
        "G4_upper_at_one_tenth": str(2*tenth_id-F(1,2)),
        "flat_half_score_upper_constant": outward(flat_upper),
        "radial_at_seven_fortieths": high_radial,
        "high_noise_id_weight": str(ident_weight), "high_noise_double_coefficient": str(double_coeff),
        "a4_at_one_hundredth": outward(a_low),
        "single_pi_at_one_tenth": outward(pi), "a4_at_one_tenth": ["0","0"],
        "YY_flat_double_at_one_tenth": outward(yy),
        "YY_flat_double_at_29_over_250": outward(yy_right),
        "half_YY_at_one_tenth": outward(tuple(x/2 for x in yy)),
        "four_by_four_readout_p_one_fifth_b15":
            {"click_on_one":str(click), "error":outward((err,err)), "Fano_credit":outward(gain)},
    },indent=2))


if __name__ == "__main__":
    main()
