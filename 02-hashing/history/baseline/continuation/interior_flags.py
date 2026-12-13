"""Verify cyclic Pauli flagged extensions at rational noise points.

The integer amplitudes determine the channel. NumPy only proposes an eigenbasis.
Its residual, every probability and all accepted interval bounds are verified
with exact rational arithmetic and the outward logarithms from certify.py.
"""
import json
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from certify import entropy_dist, outward


def row_norm(matrix):
    return max(sum(abs(x) for x in row) for row in matrix)


def entropy_interval(matrix):
    dim = len(matrix)
    assert np.array_equal(matrix, matrix.T) and matrix.trace() == 1
    # PSD is structural since callers pass a Gram or its pinching.
    spectrum, vectors = np.linalg.eigh(np.asarray(matrix, dtype=float))
    grid = 1 << 52
    candidate = np.rint(vectors * grid).astype(np.int64).astype(object) * F(1, grid)
    levels = [F(max(0, min(grid, int(round(v * grid)))), grid) for v in spectrum]
    eps = row_norm(candidate.T @ candidate - np.eye(dim, dtype=object))
    assert eps < F(1, 4)
    residual = row_norm(candidate.T @ matrix @ candidate - np.diag(levels))
    radius = residual + (2 + eps)*eps
    bits = 0
    while bits < 100 and 2**(bits+1)*radius <= 1:
        bits += 1
    assert bits >= 38
    # |x ln x-y ln y| <= delta*(2-ln delta) on [0,1].
    margin = F(dim*(bits+3), 2**bits)
    lo, hi = entropy_dist(levels)
    return (lo-margin, hi+margin), bits


def certify(p, data, grid):
    s = data['multiplicity']
    a, b, c, f = (np.array(x, dtype=object) for x in data['amplitude_blocks'])
    assert np.array_equal(a, a.T) and np.array_equal(c, c.T)
    m = np.block([[a,b,b,b], [b.T,c,f,-f.T], [b.T,-f.T,c,f], [b.T,f,-f.T,c]])
    labels = np.arange(4*s)//s
    same = labels[:, None] == labels[None, :]
    sign = 1-2*((~same) & (labels[:, None] != 0) & (labels[None, :] != 0))
    assert np.array_equal(m, sign * m.T)
    denom = sum((m*m).flat)
    gram = (m @ m.T) * F(1, denom)
    global_entropy, gbits = entropy_interval(gram)
    pinched_entropy, pbits = entropy_interval(gram * same)
    raw = (1 + global_entropy[0]-pinched_entropy[1], 1 + global_entropy[1]-pinched_entropy[0])

    o = np.array(data['readout'], dtype=object)*F(1,grid)
    h = 1+row_norm(o @ o.T - np.eye(4*s,dtype=object))
    joint = (m @ o)**2 / (h*denom)
    failure = gram.diagonal()-joint.sum(axis=1)
    assert min(failure) >= 0 and min(joint.flat) >= 0
    prob = [sum(joint[labels[:,None]^labels[None,:] == i]) + sum(failure[labels == i])
            for i in range(4)]
    assert sum(prob) == 1
    err = 1-prob[0]
    assert 0 < err < F(1,4)
    if err <= p:
        append = (p-err)/(1-4*err/3)
        assert 0 <= append < 1 and err+append-4*err*append/3 == p
        weight = F(0)
    else:
        weight = 1-p/err
        assert 0 < weight < 1 and (1-weight)*err == p
        append = F(0)
    cost = tuple(weight+(1-weight)*v for v in raw)
    return (cost, {'capacity': outward(cost,11), 'corrected_error': outward((err,err),13),
                   'failure_probability':outward((sum(failure),)*2,13),
                   'additional_noise':outward((append,)*2,13),
                   'identity_fraction':outward((weight,)*2,13),
                   'eigensystem_certified_bits':[gbits,pbits]})


def hull(points):
    vertices = []
    for point in sorted(points):
        vertices.append(point)
        while len(vertices) >= 3:
            (a, x), (b, y), (c, z) = vertices[-3:]
            if (y-x)*(c-b) < (z-y)*(b-a):
                break
            del vertices[-2]
    return vertices


def main():
    data = json.loads(Path(__file__).with_name('interior_frames.json').read_text())
    points = [(F(0),F(1)),(F(1,4),F(0))]
    details = {}
    for key,row in data['points'].items():
        p = F(key)
        cost, report = certify(p,row,data['grid'])
        points.append((p,F(report['capacity'][1])))
        details[key] = report
    upper = dict(points)
    assert upper[F(1,10)] < F('0.41093872') and upper[F(1,5)] < F('0.09457')
    print(json.dumps({'anchor_certificates':details,
                      'upper_hull':[[str(a),str(b)] for a,b in hull(points)]},indent=2))


if __name__ == '__main__':
    main()
