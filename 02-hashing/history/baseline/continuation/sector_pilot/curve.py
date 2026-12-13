"""Update the final physical interpolation anchor for the full interval."""
from fractions import Fraction as F
from pathlib import Path
import json
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'precision26'))
import uniform_curve as proof


def main():
    baseline = proof.main()
    proof.C = F('1.15624872')
    assert max(F(baseline['small_noise_max_ratio']),F(baseline['weak_noise_max_ratio'])) < proof.C
    points = {F(row['p']): F(row['capacity_upper']) for row in
              json.loads((proof.HERE / 'results.json').read_text()) if F(row['p']) >= F('0.015')}
    points[F(1,10)] = F(json.loads((here/'results.json').read_text())['capacity_upper'])
    xis = sorted(points)
    assert xis[0] == F('0.015') and xis[-1] == F('0.10')
    minimum = min(proof.check_secant(l,u,points[l],points[u]) for l,u in zip(xis,xis[1:]))
    return dict(coefficient=str(proof.C),physical_intervals=len(xis)-1,
                minimum_surplus_nats=proof.outward(minimum,15)[0])


if __name__ == '__main__':
    print(json.dumps(main(), indent=2))
