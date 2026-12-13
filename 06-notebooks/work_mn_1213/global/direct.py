from math import sqrt

def tg(p,d=3):
 e=1-4*p/3
 b=sqrt(d*(2*sqrt((1-p)*p/3)+2*p/3))/e
 return e,b

def f(e,b,x):
 u,v=sqrt(1+x*x+2*b*x),sqrt(1+x*x-2*b*x)
 return (1-b*b)*(u+v)*((1+e)/2*v/(u+1+b*x)+(1-e)/2*u/(v+1-b*x))-2*(1-e*e)*b*b

def g(p,d=3):
 e,b=tg(p,d)
 if b>=1:return -1,1
 l,h=0,1
 for _ in range(100):
  a=(2*l+h)/3;r=(2*h+l)/3
  if f(e,b,a)>f(e,b,r):l=a
  else:h=r
 return f(e,b,l),l

if __name__=='__main__':
 for d in [3,2,1]:
  l,h=0,.25
  for _ in range(90):
   m=(l+h)/2
   if g(m,d)[0]<0:h=m
   else:l=m
  print(d,l,g(l,d),tg(l,d))
