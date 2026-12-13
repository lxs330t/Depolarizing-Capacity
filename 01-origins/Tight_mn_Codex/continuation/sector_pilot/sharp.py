"""Enclose the entropy of a normalized integer Gram by a trace-distance witness."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from certify import entropy_dist, log2_positive


def entropy_of_gram(s):
    n = len(s)
    z = sum(s.diagonal())
    assert np.array_equal(s, s.T) and z > 0
    eig, basis = np.linalg.eigh(np.asarray(s * F(1, z), dtype=float))
    grid = 2**52
    v = np.rint(basis * grid).astype(np.int64).astype(object)
    eye = np.eye(n, dtype=int).astype(object)
    # One rational Newton step toward the polar orthogonal factor.
    c = v @ (3 * grid**2 * eye - v.T @ v)
    d = 2 * grid**3
    eps = F(max(np.sum(np.abs(c.T @ c - d*d*eye), axis=1)), d*d)
    assert eps < F(1, 10**22)
    level_counts = np.array([max(0, round(float(x)*2**75)) for x in eig], dtype=object)
    total = sum(level_counts)
    target = np.diag(level_counts)
    residual = total * (c.T @ s @ c) - z * d*d * target
    # Schatten one-norm is at most sqrt(n) times Frobenius norm.
    fro = F(1 + isqrt(n * sum((residual**2).flat)), z*d*d*total)
    delta = (fro + (2+eps)*eps)/2
    assert 0 <= delta < F(1, 10**11)
    margin = delta*log2_positive(n-1)[1] + entropy_dist([delta,1-delta])[1]
    lo, hi = entropy_dist([F(x,total) for x in level_counts])
    return (lo-margin, hi+margin), delta
