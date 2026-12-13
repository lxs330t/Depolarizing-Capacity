"""Continuum proof with the improved p=1/10 witness and physical interpolation."""
import importlib.util
import json
from fractions import Fraction as F
from pathlib import Path

HERE=Path(__file__).resolve().parent
OLD=HERE.parent/'precision26'


def main():
    spec=importlib.util.spec_from_file_location('interval_tangents',OLD/'uniform_curve.py')
    proof=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(proof)
    previous=proof.main()
    proof.C=F(11562488,10000000)
    assert F(previous['small_noise_max_ratio'])<proof.C
    assert F(previous['weak_noise_max_ratio'])<proof.C
    endpoints=json.loads((OLD/'results.json').read_text())
    new=json.loads((HERE/'results.json').read_text())
    points={F(r['p']):F(r['capacity_upper']) for r in endpoints}
    points[F(new['p'])]=F(new['capacity_upper'])
    xs=sorted(x for x in points if x>=F(3,200))
    assert xs[0]==F(3,200) and xs[-1]==F(1,10)
    margins={f'{l} to {u}':proof.outward(proof.check_secant(l,u,points[l],points[u]),14)[0]
             for l,u in zip(xs,xs[1:])}
    return dict(coefficient=str(proof.C),small_noise=previous['small_noise_max_ratio'],
                low_noise=previous['weak_noise_max_ratio'],interval_surplus_nats=margins)


if __name__=='__main__':
    print(json.dumps(main(),indent=2))
