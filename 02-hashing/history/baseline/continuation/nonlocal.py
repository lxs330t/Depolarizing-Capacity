"""Integer checks for the 36-site projection and typical-error estimates."""

import argparse
import json
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from math import factorial
from pathlib import Path


# Binary neighbourhoods, vertex 0 in the low bit; these specify the graph.
NEIGHBOURS = (
    6580524822, 16909237281, 51527424137, 40312170692, 1159686657,
    47559983106, 49030176264, 15095367180, 57056559617, 16049279441,
    61444536515, 8680862814, 1006571079, 30249176090, 3346901051,
    41350357545, 26052164848, 17377794367, 38972158806, 38958201467,
    24650543891, 53360262209, 93814254, 53240902570, 52794906774,
    8473441518, 63769169430, 14616246087, 13524341284, 9037713998,
    34621900126, 21576598151, 2585568239, 18186579686, 10833044736,
    1168934252,
)


def weight(word):
    x, z = word
    return bin(x | z).count("1")


def plus(left, right):
    return left[0] ^ right[0], left[1] ^ right[1]


def anticommutes(left, right):
    cross = (left[0] & right[1]) ^ (left[1] & right[0])
    return bin(cross).count("1") % 2


def log2_sum_bounds(terms):
    """Enclose a rationally weighted sum of logarithms, including negative terms."""
    def ln_int(value):
        if value == 1:
            return Fraction(0), Fraction(0)
        with localcontext() as context:
            context.prec = 48
            mid = Decimal(value).ln()
            return Fraction(mid.next_minus()), Fraction(mid.next_plus())
    bottom, top = ln_int(2)
    low = high = Fraction(0)
    for weight_, argument in terms:
        a, b = ln_int(argument.numerator)
        c, d = ln_int(argument.denominator)
        candidates = [weight_ * u / v for u in (a-d, b-c) for v in (bottom, top)]
        low += min(candidates)
        high += max(candidates)
    return low, high


def masked_obstruction():
    a, z, p = Fraction(4, 75), Fraction(7, 25), Fraction(1, 10)
    zero_sum, nonzero_sum = 1 + 3*a*z, a + (1 + 2*a)*z
    # Each difference word has nonnegative characteristic coefficients.
    assert 1 >= 3*a*z and z >= a*(1 + 2*z)
    mean = (1-p)*(3*a*z)/zero_sum + p*(1+2*a)*z/nonzero_sum
    assert Fraction(123, 1000) < mean < Fraction(1, 8)
    row_terms = [(1-p, zero_sum), (p, nonzero_sum), (-Fraction(123, 1000), z)]
    eig = Fraction(101, 150)
    bob_terms = [(eig, 2*eig), (1-eig, 2*(1-eig))]
    row_low, _ = log2_sum_bounds(row_terms)
    _, bob_high = log2_sum_bounds(bob_terms)
    assert row_low-bob_high > Fraction(4816179, 10**8)
    assert 10**2000 > 2**937 * 9**1800
    assert 2*(Fraction(1, 3) + Fraction(1, 81)) > Fraction(69, 100)
    hamming_floor = Fraction(937, 2000) - 1/(30*Fraction(69, 100))
    assert hamming_floor/10 > Fraction(42, 1000)
    # A second seed uses the ball shrinking to pM rather than M/8.
    radius = Fraction(6, 25)
    a2, z2 = radius**2/3, Fraction(903, 5000)
    l0, l1 = 1 + 3*a2*z2, a2 + (1+2*a2)*z2
    assert 1 >= 3*a2*z2 and z2 >= a2*(1+2*z2)
    mean2 = (1-p)*3*a2*z2/l0 + p*(1+2*a2)*z2/l1
    assert Fraction(999, 10000) < mean2 < p
    eig2 = (1+Fraction(13, 15)*radius)/2
    terms2 = [(1-p,l0), (p,l1), (-Fraction(999,10000),z2),
              (-eig2,2*eig2), (eig2-1,2*(1-eig2))]
    narrow_low, _ = log2_sum_bounds(terms2)
    assert narrow_low > Fraction(125137, 10**8)
    return dict(tilted_mean=str(mean), row_lower=decimal_out(row_low, False),
                bob_upper=decimal_out(bob_high, True),
                signed_row_lower=decimal_out(row_low-bob_high, False),
                narrow_tilted_mean=str(mean2),
                narrow_signed_row_lower=decimal_out(narrow_low, False),
                signed_low_weight_lower=decimal_out(hamming_floor/10, False))


def certify():
    size = len(NEIGHBOURS)
    rows = [(1 << i, z) for i, z in enumerate(NEIGHBOURS)]
    assert all(not anticommutes(g, h) for g in rows for h in rows)
    assert all(not (x & z) for x, z in rows)
    rank = 17
    first_axis = rows[rank]
    second_axis = plus((0, 1 << rank), rows[rank + 1])
    assert anticommutes(first_axis, second_axis)
    assert all(not anticommutes(axis, g) for g in rows[:rank]
               for axis in (first_axis, second_axis))
    subgroup = [(0, 0)]
    for g in rows[:rank]:
        subgroup += [plus(u, g) for u in subgroup]
    translates = ((0, 0), first_axis, second_axis)
    counts = [Counter(weight(plus(u, v)) for u in subgroup) for v in translates]
    identity_count = counts[0].pop(0)
    assert identity_count == 1
    assert all(0 not in count for count in counts)
    assert not any(plus(first_axis, second_axis) == u for u in subgroup)
    witness = next(word for word in subgroup if weight(word) == min(counts[0]))
    witness_support = [j for j in range(size)
                       if (witness[0] | witness[1]) & (1 << j)]

    # nu = 2 sqrt(3/100) + 1/15 < 83/200 by squaring.
    nu_upper = Fraction(83, 200)
    assert (nu_upper - Fraction(1, 15)) ** 2 > Fraction(12, 100)
    amplitudes = [1, Fraction(3, 5), Fraction(4, 5)]
    moment_upper = sum(amplitude ** 2 * multiplicity * nu_upper ** deg
                       for amplitude, count in zip(amplitudes, counts)
                       for deg, multiplicity in count.items())
    bob_lower = Fraction(13, 15) ** (2 * min(counts[0])) / 2
    # ln 2 < 7/10 from the positive Taylor series for exp(7/10)>2.
    assert sum(Fraction(7, 10) ** j / factorial(j) for j in range(5)) > 2
    gain_penalty = (bob_lower - moment_upper) / Fraction(7, 10)
    # q = 1/8 has h2(q)+q log2(3) < 3/4, after taking the 8th power.
    assert 3 * 8 ** 8 < 64 * 7 ** 7
    assert gain_penalty > Fraction(19, 1000)
    eta = Fraction(13, 15)
    eve_square = eta ** 4 + Fraction(3, 25)
    assert ((Fraction(89381109, 10 ** 8) - Fraction(1, 15)) ** 2
            < eve_square
            < (Fraction(89381110, 10 ** 8) - Fraction(1, 15)) ** 2)
    # h2(1/15)<0.36 by exponentiating 15*25 bits and comparing integers.
    assert 15 ** 375 < 2 ** 135 * 14 ** 350
    return {
        "sites": size, "central_generators": rank, "flat_rank": 2 ** (size-rank-1),
        "moment_coset_minimum_weights": [min(c) for c in counts],
        "witness_symplectic_xz": list(witness),
        "witness_physical_sites_zero_based": witness_support,
        "moment_coset_enumerators": [dict(sorted(c.items())) for c in counts],
        "environment_relative_entropy_upper_nats": decimal_out(moment_upper, True),
        "bob_relative_entropy_lower_nats": decimal_out(bob_lower, False),
        "strict_hashing_penalty_lower_bits": decimal_out(gain_penalty, False),
        "per_use_penalty_lower_bits": decimal_out(gain_penalty / size, False),
        "typical_ball_inequality": [3 * 8 ** 8, 64 * 7 ** 7],
        "two_site_E_trace_norm_interval": ["0.89381109", "0.89381110"],
        "masked_counterexamples_per_physical_site": masked_obstruction(),
    }


def decimal_out(value, upwards):
    places = 12
    product = value * 10 ** places
    integer = (-(-product.numerator // product.denominator) if upwards else
               product.numerator // product.denominator)
    return f"{integer // 10 ** places}.{integer % 10 ** places:0{places}d}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    encoded = json.dumps(certify(), indent=2, ensure_ascii=False) + "\n"
    if args.save:
        Path(__file__).with_suffix(".json").write_text(encoded, encoding="utf-8")
    print(encoded, end="")
