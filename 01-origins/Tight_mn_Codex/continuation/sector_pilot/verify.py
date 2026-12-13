"""Verify the flagged extension, its physical recovery and its entropy endpoints."""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction
import numpy as np

from sharp import entropy_of_gram
from certify import outward, entropy_dist

HERE=Path(__file__).resolve().parent
source=HERE.parent/'precision26'/'verify.py'
spec=importlib.util.spec_from_file_location('pauli_flag_verifier',source)
verifier=importlib.util.module_from_spec(spec)
spec.loader.exec_module(verifier)


def main():
    data=json.loads((HERE/'witness.json').read_text())
    row=verifier.check(data['witness'],data['grid'])
    assert Fraction(row['p'])==Fraction(1,10)
    amplitude=np.array(data['witness']['amplitude'],dtype=object)
    count=len(amplitude)
    labels=np.arange(count)//(count//4)
    gram=amplitude@amplitude.T
    full,fd=entropy_of_gram(gram)
    pinched,pd=entropy_of_gram(gram*(labels[:,None]==labels[None,:]))
    row['extension_capacity']=outward((1+full[0]-pinched[1],1+full[1]-pinched[0]),15)
    row['capacity_upper']=row['extension_capacity'][1]
    row['spectral_half_trace_distance_upper']=[outward((d,d),18)[1] for d in (fd,pd)]
    weights=[Fraction(9,10)]+[Fraction(1,30)]*3
    lo,hi=entropy_dist(weights)
    row['hashing_rate']=outward((1-hi,1-lo),18)
    gap=Fraction(row['capacity_upper'])-(1-hi)
    row['excess_over_hashing_upper']=outward((gap,gap),18)[1]
    assert Fraction(row['capacity_upper'])<Fraction('0.410917908000')
    return row


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
