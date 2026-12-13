import math
def ca(z,s,c):
 # c squared cos of HALF angle, radial var s 
 t=1-z;N=1/z+1;C=math.sqrt(N*N-1)
 a=z*s+t*N;b=z/s+t*N
 k=(1-1/a/b)**.5
 def V(s): return (s*t+z*N,math.sqrt(z)*C,N)
 def inv(v):
  x,y,u=v;d=x*u-y*y;return (u/d,-y/d,x/d)
 def root(v,w): return tuple(x+(x-y)/k for x,y in zip(v,inv(w)))
 u=V(s);v=V(1/s);v=(v[0],-v[1],v[2])
 ux=root(u,v)
 uy=root(v,u)
 xe=(1-c)*ux[0]+c*uy[0]
 ye=-(1-c)*ux[1]+c*uy[1]
 ze=(1-c)*ux[2]+c*uy[2]
 db=z/((1-c)*a+c*b)/(1+k)
 de=t/(xe-ye**2/ze)
 return db/de, db, de
def th(s,c):
 l,h=.1,.25
 for _ in range(48):
  p=(l+h)/2
  if ca(1-4*p/3,s,c)[0]>1:l=p
  else: h=p
 return l
if __name__=='__main__':
 for c in [0,.01,.1,.2,.25,.4,.5,.75,.9,.99,.999]:
  print(c,max((th(2**(i/20),c),2**(i/20))for i in range(-200,201)),th(1,c))

