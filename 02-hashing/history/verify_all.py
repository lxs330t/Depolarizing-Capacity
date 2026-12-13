"""Verify the new certificates from a clean extraction (Python 3.9+)."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--numpy', action='store_true',
                        help='also run the two optional floating-point diagnostics')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit('Enable assertions. Do not run Python in optimized mode.')
    manifest = root / 'SHA256SUMS'
    if manifest.is_file():
        for line in manifest.read_text(encoding='utf8').splitlines():
            digest, path = line.split('  ', 1)
            assert hashlib.sha256((root/path).read_bytes()).hexdigest() == digest, path
        print('SHA-256 checks passed')
    tasks = ['main/filter_bound.py','logdet/bound.py','examples/cmi_tail.py',
             'examples/low_noise.py','icc/icc_check.py','ss/verify_ss.py',
             'extension/verify_floor.py']
    if args.numpy:
        tasks += ['examples/real_cut.py','extension/verify_extension.py']
    for task in tasks:
        print('\n###',task,flush=True)
        res = subprocess.run([sys.executable,'-B',task],cwd=root,check=True,
                             stdout=subprocess.PIPE,encoding='utf8')
        if task == 'ss/verify_ss.py':
            assert json.loads(res.stdout)==json.loads((root/'ss/certificate.json').read_text())
        if task == 'examples/cmi_tail.py':
            t = json.loads(res.stdout)['bounds'][-1]
            assert t['total_tail_upper'] == '0.002051380145638'
        print(res.stdout.rstrip())
    print('\nAll requested checks passed.')
if __name__=='__main__':
    main()
