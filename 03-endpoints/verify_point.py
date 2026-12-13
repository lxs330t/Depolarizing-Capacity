"""No floating-point test is used for the witness. Python >= 3.9."""
from fractions import Fraction as F
from math import factorial

def ln(x):
    assert x>0
    k=0
    while x>=2:
        x/=2
        k+=1
    while x<1:
        x*=2
        k-=1
    a,b=small(x)
    c,d=small(F(2))
    return a+min(k*c,k*d),b+max(k*c,k*d)

def small(x):
    assert 1<=x<=2
    z=(x-1)/(x+1)
    v=2*sum(z**(2*j+1)/(2*j+1) for j in range(32))
    return v,v+2*z**65/(65*(1-z*z))

def H(p):
    # all arguments in the log terms are below 1
    l2,u2=ln(F(2))
    a,b=ln(1-p)
    c,d=ln(p/3)
    return 1+((1-p)*a+p*c)/l2,1+((1-p)*b+p*d)/u2

def e_neg(x):
    assert 0<=x<=100
    v=1+x*0
    t=F(1)
    for k in range(1,401):
        t*=x/k
        v+=t
    return 1/(v+t*x/401/(1-x/402)),1/v

def check():
    L,U=F(754877666246692,10**15),F(754877666246693,10**15)
    assert L**3+L**2<1<U**3+U**2
    a0=H(3*(1-L)/4)[0]
    a1=H(3*(1-U)/4)[1]
    b0,b1=(-z for z in reversed(H(F(1,4))))
    r0,r1=a0/b1,a1/b0
    assert F(".020")<a0<a1<F(".021")
    assert F(".207")<b0<b1<F(".208")
    assert F(".096")<r0<r1<F(".102")
    eps=F(1,10**10)
    p=F(1,4)-eps
    assert p==F(2499999999,10**10) and eps<=F(1,512**2)
    hlo,hhi=H(p)
    # x=1-(b+H)/L
    x0=1-(b1+hhi)/(a0+b0)
    x1=1-(b0+hlo)/(a1+b1)
    assert F(".999")<x0<x1<1
    assert 1-x1>F("13.7")*eps
    assert ln(F(9))[0]/ln(F(2))[1]/(a1+b1)>F("13.7")
    assert 1-2*r1*(1/x0-1)>F(".999") # exp(-u)>=1-u
    assert F(".207")*F(".999")*(F(".048")+F(".096")**2)>F(".0118")
    assert F(".0118")/2*F("13.7")**2>1
    u=F(10**5,1024)
    q0,q1=(48000*eps*e for e in e_neg(u))
    assert q1<F(2,10**48)
    assert F(4,135)>F(1,40)
    assert F(512**2,640)>2*200
    assert 12*(2*ln(F(2))[1]+1)<30
    print("Rational inequalities verified. Display values only:")
    print("a, b, r =",float(a0),float(b0),float(r0))
    print("p =",p,"  x =",float(x0))
    print("R_star > 1e-20, bound in (U) =",float(q1),"< 2e-48")
    print("No analytical lemma is certified by this scalar check.")
if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    check()

