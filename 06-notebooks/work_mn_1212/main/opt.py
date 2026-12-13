from check import *
from scipy.optimize import differential_evolution
x=np.exp(np.linspace(-45,15,5700)); ph=np.array([phi(t) for t in x]); E=np.array([env(t) for t in x]); diff=(E-bl*ph)
def val(par,cb=1-bl,fun=0,disp=False):
 s,a,w,C,t=par
 if fun==0:hh=1-w+w/np.cosh(np.log(x)*s)**a
 if fun==1:hh=(1-w+w*np.cos(np.log(x)*s))*np.exp(-a*np.log(x)**2)
 if fun==2:hh=(1-w+w*np.cos(np.log(x)*s))*1/np.cosh(a*np.log(x))
 if fun==3:hh=(1-w+w*np.cos(np.log(x)*s))/(1+a*np.log(x)**2)
 mm=(np.sqrt(x)-hh)**2/(x-1)**2
 M=E-eta*ph+cb*(1-hh**2)/(x-1)**2+C*mm
 ep=np.log1p(np.exp(-C/(v*eta)))
 yy=diff*(1-t)+t*M
 if disp:print(x[(yy[1:-1]>yy[0:-2])&(yy[1:-1]>yy[2:])] if False else [(x[i],yy[i]) for i in np.where((yy[1:-1]>yy[0:-2])&(yy[1:-1]>yy[2:])&(yy[1:-1]>-0.0001))[0]+1],max(yy),t*ep/np.log(2))
 return (max(yy)*3+t*ep)/np.log(2)
if __name__=='__main__':
 for cb in [.402,.28]:
  for fun in [1,0,2]:
   r=differential_evolution(lambda z:val(z,cb,fun),[(0,1.2),(0,2 if fun==0 else (.04 if fun==1 else .25)),(0,1),(.68,.91),(.5,1)],tol=1.e-5,popsize=9,maxiter=160)
   print(fun,cb,r.fun,r.x);val(r.x,cb,fun,True)
