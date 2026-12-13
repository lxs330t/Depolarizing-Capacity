"""Rational enclosure certificate for ARIMOTO_CN.md. Requires certify_{four,ab}.py."""
from certify_four import I,iv,F,fmt

def root(n,d):
    a,b=0,1
    while b**d<=n: b*=2
    while b-a>1:
        c=(a+b)//2
        if c**d<=n:a=c
        else:b=c
    return a

D=10**25
def powr(x,n,d):
    x=iv(x); assert x.lo>=0 and n>=0
    return I(F(root(int(x.lo**n * D**d),d),D),
             F(root(int(x.hi**n * D**d),d)+1,D))

def get(p):
    q=p/3; a=1-2*q;b=2*q
    x=(1-p)/a;y=q/a
    alpha=powr(x,4,7)*powr(y,3,7)+powr(x,3,7)*powr(y,4,7)
    c=powr(2,3,4)
    k=(1-alpha)/(alpha*c)
    L=(1+alpha*(c-1)).log()*F(4,3)
    gap=a*(2*a).log()+b*b.log()-a*L
    return k,L,gap

def lam(e):
    return ((1+e)*(1+e).log()+(1-e)*(1-e).log())/2

def polynomial(u,k,e):
    v=powr(1+u*u*u*u,1,4)
    v1=u*u*u/(v*v*v)
    A=1+k*v*v*v;B=u*u*u+k*v*v*v;C=1+k*(1+u)/v
    A1=3*k*u*u*u/v; B1=3*u*u+A1; C1=k*(1/v-(1+u)*v1/(v*v))
    R=A*B;R1=A1*B+A*B1
    H=A-u*u*u*u*B;H1=A1-4*u*u*u*B-u*u*u*u*B1
    D=7*(1-e*e)*H*H+(28-12*e*e)*u*u*u*u*R
    D1=14*(1-e*e)*H*H1+(28-12*e*e)*(4*u*u*u*R+u*u*u*u*R1)
    return C*D-16*e*e*u*R*R, C1*D+C*D1-16*e*e*R*(R+2*u*R1)

def main():
    p=I('0.13777856457022','0.13777856457023')
    for x in [p.lo,p.hi]:
        g=get(I(x))[2]
        print('p',fmt(x),'gap',g)
        assert g.lo>0 if x==p.lo else g.hi<0
    k,L,_=get(p)
    e=I('0.78822151824','0.78822151825')
    assert (L-lam(I(e.lo))).lo>0 and (L-lam(I(e.hi))).hi<0
    print('k',k,'lambda(e)',L,'e',e)
    for l,r,mode in [(0,F(77,100),1),(F(77,100),F(80,100),0),(F(80,100),1,-1)]:
        stack=[(l,r)]
        n=0;g=10**10
        while stack:
            x,y=stack.pop()
            a,b=polynomial(I(x,y),k,e)
            margin=(a.lo if mode==1 else (-b.hi if mode==0 else -a.hi))
            if margin>F(1,100):
                n+=1;g=min(g,margin)
            else:
                assert y-x>F(1,10**5),(x,y,mode,a,b)
                m=(x+y)/2
                stack.extend([(x,m),(m,y)])
        print(l,r,'mode',mode,'boxes',n,'lower margin',fmt(g))
    print('ARIMOTO: OK')
if __name__=='__main__':main()
