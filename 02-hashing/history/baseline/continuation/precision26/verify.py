"""Certify unrestricted Pauli flag amplitudes and physical error correction, in bits."""
import json
from fractions import Fraction
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from certify import outward
from interior_flags import entropy_interval, row_norm


def check(witness, grid):
    p = Fraction(witness["p"])
    amplitude = np.array(witness["amplitude"], dtype=object)
    dim = len(amplitude)
    assert dim % 4 == 0 and amplitude.shape == (dim,dim)
    x = np.arange(dim)//(dim//4)
    same = x[:,None] == x[None,:]
    twist = 1-2*((~same)&(x[:,None]>0)&(x[None,:]>0))
    assert np.array_equal(amplitude, twist*amplitude.T)
    denominator = sum((amplitude**2).flat)
    gram = (amplitude@amplitude.T)*Fraction(1,denominator)
    full, bits1 = entropy_interval(gram)
    pinched, bits2 = entropy_interval(gram*same)
    raw = (1+full[0]-pinched[1], 1+full[1]-pinched[0])

    o = np.array(witness["readout"], dtype=object) * Fraction(1,grid)
    h = 1+row_norm(o@o.T - np.eye(dim,dtype=object))
    labelled = (amplitude@o)**2 / (denominator*h)
    failed = gram.diagonal() - np.sum(labelled,axis=1)
    assert min(failed) >= 0
    # The POVM remainder gives the identity guess.
    outcomes = [sum(labelled[(x[:,None]^x[None,:])==j])+sum(failed[x==j])
                for j in range(4)]
    assert sum(outcomes)==1 and min(outcomes)>=0
    error = 1-outcomes[0]
    assert 0 < error < p
    added = (p-error)/(1-4*error/3)
    assert 0 < added < Fraction(1,4) and error+added-4*error*added/3==p
    return dict(p=str(p),dimension=dim,capacity_upper=outward(raw,12)[1],
                extension_capacity=outward(raw,12),
                per_label_error= [outward((v,v),15) for v in outcomes],
                isotropic_error=outward((error,error),15),
                appended_error=outward((added,added),15),
                POVM_remainder=outward((sum(failed),sum(failed)),15),
                validated_eigenvalue_bits=[bits1,bits2])


def main():
    src=json.loads((HERE/'witnesses.json').read_text())
    reports=[check(w,src["grid"]) for w in src["rows"]]
    pilot=next(r for r in reports if r['p']=='1/10')
    assert Fraction(pilot['capacity_upper']) < Fraction('0.410920')
    return reports


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
