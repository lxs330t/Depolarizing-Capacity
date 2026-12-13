"""Outward rational certificates for FOUR_CN.md. Run alongside certify_ab.py."""
from fractions import Fraction as F
from certify_ab import root, ln, fmt

class I:
    def __init__(self,a,b=None):
        self.lo,self.hi=F(a),F(a if b is None else b)
        assert self.lo<=self.hi
    def __add__(self,y):
        y=iv(y)
        return I(self.lo+y.lo,self.hi+y.hi)
    __radd__=__add__
    def __neg__(self):
        return I(-self.hi,-self.lo)
    def __sub__(self,y):
        return self+(-iv(y))
    def __rsub__(self,y):
        return iv(y)+(-self)
    def __mul__(self,y):
        y=iv(y)
        a=[i*j for i in (self.lo,self.hi) for j in (y.lo,y.hi)]
        return I(min(a),max(a))
    __rmul__=__mul__
    def inv(self):
        assert self.hi*self.lo>0
        return I(1/self.hi,1/self.lo)
    def __truediv__(self,y):
        return self*iv(y).inv()
    def __rtruediv__(self,y):
        return iv(y)*self.inv()
    def log(self):
        return I(ln(self.lo)[0],ln(self.hi)[1])
    def sqrt(self):
        return I(root(self.lo,2)[0],root(self.hi,2)[1])
    def __str__(self):
        return '['+fmt(self.lo)+','+fmt(self.hi)+']'

def iv(x):
    return x if isinstance(x,I) else I(x)

def pars(p):
    q=p/3
    return q,1-4*q,2*q+2*((1-p)*q).sqrt()

def gap(p,k):
    q,eta,s=pars(p)
    a=q+eta/k
    return k*a*(4*a).log()+(4-k)*q*(4*q).log()-(1+s*F(4-k,k)).log()

def coeffs(p,j,l,r):
    q,e,s=pars(p)
    h=8*s/(1-s)
    coeff=[I(0)]*5
    for n in range(5):
        t=l+(r-l)*F(n,4)
        u=1+h*t
        v=1+h*(1-t)/j
        V=q*(u*u+j*v*v-1-j)
        A=e*(u*u-1)+V
        B=e*(v*v-1)+V
        Ap=2*e*u+2*q*(u-v)
        Bp=-2*e*v/j+2*q*(u-v)
        P=e*(Ap*B-Bp*A)*(u+1)*(v+1)-2*((v+1)+(u+1)/j)*A*B
        # Lagrange interpolation at n/4, followed by x=y/(1+y).
        poly=[P]
        for m in range(5):
            if m==n: continue
            poly=[(x*(4-m)-y*m)/(n-m) for x,y in zip([0]+poly,poly+[0])]
        coeff=[x+y for x,y in zip(coeff,poly)]
    return coeff

def main():
    p=I("0.12473663331","0.12473663332")
    for x in (p.lo,p.hi):
        g=gap(I(x),1)
        print('p',fmt(x),'gap at k=1',g)
        assert g.lo>0 if x==p.lo else g.hi<0
    for k in [2,3]:
        g=gap(p,k)
        print('p in bracket, gap at k='+str(k),g)
        assert g.lo>F(1,100)
    expected=[('-----','-----'),('-++++','++---'),('+++++','++---')]
    for j in range(1,4):
        c=F(1,j+1)
        for l,r,sig in [(0,c,expected[j-1][0]),(c,1,expected[j-1][1])]:
            coeff=coeffs(p,j,l,r)
            for x,sign in zip(coeff,sig):
                assert (x.lo>F(9,10) if sign=='+' else x.hi<-F(9,10))
            print('j',j,'t in',l,r,sig,
                  'outward integer enclosures',
                  [(x.lo//1,-((-x.hi)//1)) for x in coeff])
    print('FOUR: OK')
if __name__=='__main__':
    main()
