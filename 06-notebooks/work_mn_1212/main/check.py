import numpy as np
from scipy.integrate import quad
def phi(x):return 1 if x==0 else .5 if x==1 else (x*np.log(x)-x+1)/(x-1)**2
h=26; b=1/30; eta=13/15; v=1-eta; bl=eta+v*np.log(v)
def env(x):
 def f(t):return (1-t)*np.log1p(h*t)/(t*(1+(x-1)*t))
 return v*phi(x)+b*quad(f,0,1,epsabs=1.e-12)[0]
def test(x):
 A=env(x)
 B=bl*phi(x)
 print(x,A,B, A-B,3*(A-B)/np.log(2))
if __name__=='__main__':
 for x in [0,.1,.5,1,2,3,4,5,7,10,16,25,32,45,65,100,150,210,300,500,1e3,1e4]:test(x)
