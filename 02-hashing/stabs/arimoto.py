"""Interval verification of the Arimoto bounds. Requires bounds.py."""
from bounds import I,R,S,L,h
def rootfloor(a,n):
 lo=0;hi=1
 while hi**n<=a:hi*=2
 while hi-lo>1:
  k=(hi+lo)//2
  if k**n<=a:lo=k
  else:hi=k
 return lo
def pw(x,t):
 if t<0:return 1/pw(x,-t)
 x=I(0)+x; assert x.x>0
 n=t.denominator;m=t.numerator;N=10**25
 def rf(z):return rootfloor(int(z**m*N**n),n)
 return I(R(rf(x.x),N),R(1+rf(x.y),N))
def check(p,t,checks=False):
 s=t-1; q=p/3;eta=1-4*q
 a=pw(1-p,1/t);b=pw(q,1/t);d=a-b;c=d*(pw(a,s)-pw(b,s));alpha=1-c
 u=pw(2,s)
 B=L(1+alpha*(u-1))/s;A=L(1+alpha*(u*u-1))/s
 residual2=1-h(2*q)-B;residual4=2-h(p)-p*L(3)-A
 if checks:
  assert c>0 and c<1
  def G1(x):
   return d*d*pw(b+d*x,s-1)-c*pw(x,s-1)
  def G2(x):
   return (1-s)*(c*pw(x,s-2)-d*d*d*pw(b+d*x,s-2))
  assert G2(R(1,2))>0
  if t==R(8,5):
   assert G1(R(1,4))>'.065' and G1(R(1,6))>'-.004'
   assert G2(R(1,2))<'.071' and G2(R(1,6))>'1.27'
   a0=3*B-A;b0=A-2*B
   assert a0>'.462' and a0<'.463' and b0>'.098' and b0<'.099'
   assert residual2>'.005' and 2*q/eta>'.108'
   r=I('.108');assert a0*r*(2+r)>4*b0/(3*S(3)*(1+r))
   z=eta/3+q
   assert 3*z*L(4*z)+q*L(4*q)-a0*L(R(4,3))-3*b0*(1-h(I(1)/3))>'.006'
 return residual4 if t==R(8,5) else residual2
for t,p in [(R(8,5),'.133771911029'),(R(7,4),'.136409621151')]:
 p0=R(p);p1=p0+R(1,10**12)
 assert check(I(p0),t)>0 and check(I(p1),t)<0
 check(I(p0,p1),t,True)
 print('Arimoto t =',t,'root',p,'to +1e-12 certified')
