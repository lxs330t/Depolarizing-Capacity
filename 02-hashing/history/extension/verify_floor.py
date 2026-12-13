"""Exact rational certificate for the unavoidable excess of degradable extensions.
Only Python standard library is needed. Do not use python -O."""
from fractions import Fraction as F
from itertools import product
from math import isqrt

p, t = F(1,10), F('0.1933712994')
w, lam, beta = F('0.000481673'), F('0.100996763'), F('0.99318774039861')
U = (((1,0),(0,1)), ((0,1),(1,0)), ((0,1),(-1,0)), ((1,0),(0,-1)))

def proj(a):
    # P(a) = V(a)V(a)^T, V_rb,a proportional to [U_b]_{a,r}*(1,a,a,a)_b.
    basis = list(product(range(2), range(4)))
    x = [(1 if b==0 else a) for r,b in basis]
    v = [[x[i]*U[b][q][r] for q in range(2)] for i,(r,b) in enumerate(basis)]
    return [[sum(u*v for u,v in zip(row,col))/(1+3*a*a) for col in v] for row in v]

def mult(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def matrix():
    A,C = proj(t), proj(-1/(3*t))
    assert mult(A,A)==A and mult(C,C)==C and not any(map(any,mult(A,C)))
    W = [[a+w*c for a,c in zip(row,col)] for row,col in zip(A,C)]
    idx = list(product(range(2), range(4), range(4)))
    def entry(i,j):
        r,a,b=i
        s,c,d=j
        g = ((b==d)*W[4*r+a][4*s+c]+(a==c)*W[4*r+b][4*s+d])/2
        return g + (i==j)*lam*(1-p-F((a==0)+(b==0),2))
    return [[entry(i,j) for j in idx] for i in idx]

def cert(B, bound):
    # Schur-complement test for bound*I-B strictly positive definite.
    n = len(B)
    A = [[bound*(i==j)-B[i][j] for j in range(n)] for i in range(n)]
    for k in range(n):
        a=A[k][k]
        if a<=0: return False
        for i in range(k+1,n):
            if A[i][k]:
                x=A[i][k]/a
                for j in range(k+1,n):
                    A[i][j]-=x*A[k][j]
    return True

def sqrt_lower(x):
    scale=10**45
    return F(isqrt(x.numerator*scale**2//x.denominator),scale)

def lnsmall(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    n=42
    s=sum(2*z**(2*k+1)/(2*k+1) for k in range(n))
    return s,s+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def neglog2_lower(x):
    assert 0<x<=1
    y=1/x
    k=0
    while y>2:
        y/=2
        k+=1
    return k+lnsmall(y)[0]/lnsmall(F(2))[1]

def main():
    B=matrix()
    assert cert(B,beta)
    r=(p+3*(1-p)*t*t-2*t*sqrt_lower(3*p*(1-p)))/(1+3*t*t)
    assert r>0
    # Upper bound on -log_2 w via a dyadic complement.
    k=0
    while 2**k*w<1: k+=1
    log_w_lower=lnsmall(2**k*w)[0]/lnsmall(F(2))[1]-k
    d=neglog2_lower(beta)+r*log_w_lower
    assert d>F('0.009838938883816')
    print("P(pilot secondary outcome) upper:", float(r))
    print("dual beta:", beta)
    print("extension minus hashing lower, rounded down:", d*10**15//1, "x 10^-15")
    print("extension lower using hashing floor:", (d+F('0.372508156338603160'))*10**15//1, "x 10^-15")

if __name__=="__main__": main()
