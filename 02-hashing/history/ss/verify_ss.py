"""Independent rational interval verification, Python >=3.9, no third-party packages."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod
import json

p, t, r = Q(1, 10), Q("0.00583625"), Q("0.00003616")
eta, w = 1-4*p/3, [1-p, p/3, p/3, p/3]
q = Q("0.000102654")
SCALE = 10**35
ROOT_BITS = 122

def grid(s):
    return Q((s * SCALE).__floor__(), SCALE)

def nat(u):
    """Outward bounds on ln(u), ten-base grid; only called on [1,2]."""
    assert 1 <= u <= 2
    z = (u-1)/(u+1)
    a, b = z.numerator, z.denominator
    v = 0
    N = 36
    for j in range(N):
        h = 2*j+1
        v += (2*SCALE*a**h)//(h*b**h)
    # Each floor loses <1 unit; geometric bound for the unused tail.
    rem = 2*z**(2*N+1)/((2*N+1)*(1-z*z))
    return Q(v, SCALE), Q(v+N, SCALE)+grid(rem)+Q(1, SCALE)

L2, U2 = nat(Q(2))

def logloss(x):
    """Outward bounds on -log2(x)."""
    assert 0 < x <= 1
    m = x.denominator.bit_length() - x.numerator.bit_length()
    if x*2**m < 1:
        m += 1
    b, c = nat(x*2**m)
    return max(Q(0), m-c/L2), m-b/U2

def entropy(intervals):
    assert sum(a for a,b in intervals) <= 1 <= sum(b for a,b in intervals)
    low = high = Q(0)
    for a,b in intervals:
        assert 0 < a <= b <= 1
        low += a*logloss(b)[0]
        high += b*logloss(a)[1]
    return low, high

def det_at(A, x):
    """det(A-xI) on the permutation-invariant quotient (size 2 or 3)."""
    n = len(A)
    def parity(P):
        return (-1)**sum(P[i] > P[j] for j in range(n) for i in range(j))
    return sum(parity(P)*prod(A[i][P[i]]-(x if i==P[i] else 0)
                                for i in range(n))
               for P in permutations(range(n)))

def isolate(A, a, b):
    s = det_at(A, a)
    assert a < b and s*det_at(A,b) < 0
    for _ in range(ROOT_BITS):
        m = (a+b)/2
        y = det_at(A,m)
        if not y:
            return (m,m)
        if s*y < 0:
            b = m
        else:
            a, s = m, y
    return a,b

def split(A, cells, cuts):
    """Exact constant-on-cell eigenspace and repeated zero-sum eigenvalues."""
    assert sorted(i for cell in cells for i in cell) == list(range(4))
    assert len(cuts)==len(cells)+1 and all(a<b for a,b in zip(cuts,cuts[1:]))
    assert cuts[0]==0 and cuts[-1]==1
    def row(i):
        return [sum(A[i][j] for j in cell) for cell in cells]
    H = [row(cell[0]) for cell in cells]
    for h,cell in enumerate(cells):
        assert all(row(i)==H[h] for i in cell)
    out = [isolate(H,a,b) for a,b in zip(cuts,cuts[1:])]
    for cell in cells:
        i = cell[0]
        for j in cell[1:]:
            v = A[i][i]-A[i][j]
            for l in range(4):
                assert A[l][i]-A[l][j] == v*((l==i)-(l==j))
            out.append((v,v))
    assert len(out)==4
    return out

def diag(v):
    return [(z,z) for z in v]

def gap(A,B):
    return A[0]-B[1], A[1]-B[0]

def score(B,E):
    a,b = gap(entropy(B),entropy(E))
    return 1+a,1+b

def flagged(G, weak=False):
    """G positive, trace one. E uses spectra of G diag(w_{l xor i})."""
    B = [[G[i][j]*(1 if i==j else eta) for j in range(4)] for i in range(4)]
    Bspec = split(B,[[0],[1,2,3]],[Q(0),Q(1,2),Q(1)])
    Espec = []
    for l in range(4):
        dl = [w[i^l] for i in range(4)]
        A = [[G[i][j]*dl[j] for j in range(4)] for i in range(4)]
        if weak:  # exactly rank one
            assert all(A[i][j]*A[0][0]==A[i][0]*A[0][j]
                       for i in range(4) for j in range(4))
            z = sum(A[i][i] for i in range(4))
            Espec.append((z,z))
        elif l==0:
            Espec += split(A,[[0],[1,2,3]],[Q(0),Q(1,2),Q(1)])
        else:
            cells = [[0],[l],[i for i in (1,2,3) if i!=l]]
            Espec += split(A,cells,[Q(0),Q("1e-9"),Q("1e-5"),Q(1)])
    return score(Bspec,Espec)

def fmt(I,n=21):
    def render(t):
        return ("-" if t<0 else "")+str(abs(t)//10**n)+"."+str(abs(t)%10**n).zfill(n)
    return [render((I[0]*10**n).__floor__()),render((I[1]*10**n).__ceil__())]

def main():
    M = [[1,t,t,t],[t,r,0,0],[t,0,r,0],[t,0,0,r]]
    assert all(M[i][j]==M[j][i] and (not (i*j) or i==j or M[i][j]==0)
               for i in range(4) for j in range(4))
    D = 1+6*t*t+3*r*r
    G = [[sum(x*y for x,y in zip(a,b))/D for b in M] for a in M]
    ss = flagged(G)
    # Equivalent rational matrix for the nonsymmetric weak Pauli score:
    # G=|sqrt(w_q)><sqrt(w_q)| -> D^-1 G D = 1 w_q^T.
    qrow = [1-q,q/3,q/3,q/3]
    cc = flagged([qrow]*4,True)
    rh = score(diag([Q(1)]),diag(w))
    ssgap = gap(ss,rh)
    assert ss[0] > Q("0.37254487825473")
    assert ssgap[0] > Q("0.00003672191613")
    assert cc[0] > Q("0.37254497183430")
    assert gap(cc,ss)[1] < Q("0.0000000936")
    vals = {"p":str(p),"t":str(t),"r":str(r),"q":str(q),"root_bisections":ROOT_BITS,
            "entropy_unit":"bit","hashing":fmt(rh),"symmetric_score":fmt(ss),
            "symmetric_minus_hashing":fmt(ssgap),"weak_Pauli_Icc_score":fmt(cc),
            "weak_Pauli_minus_symmetric_scores":fmt(gap(cc,ss))}
    print(json.dumps(vals,indent=2))

if __name__=="__main__":
    main()
