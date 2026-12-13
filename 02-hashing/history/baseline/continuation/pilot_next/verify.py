"""Verify the 48-dimensional flagged extension, including its actual recovery."""
import importlib.util
import json
from pathlib import Path
from fractions import Fraction

HERE=Path(__file__).resolve().parent
source=HERE.parent/'precision26'/'verify.py'
spec=importlib.util.spec_from_file_location('pauli_flag_verifier',source)
verifier=importlib.util.module_from_spec(spec)
spec.loader.exec_module(verifier)


def main():
    data=json.loads((HERE/'witness.json').read_text())
    row=verifier.check(data['witness'],data['grid'])
    assert Fraction(row['p'])==Fraction(1,10) and row['dimension']==48
    assert Fraction(row['capacity_upper'])<Fraction('0.410917910')
    return row


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
