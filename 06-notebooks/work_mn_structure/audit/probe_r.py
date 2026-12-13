import numpy as np
from scipy.special import spence
def g(p,x,r0=1):
 v=4*p/3; eta=1-v; q=v/4; c=eta/q; b=eta+v*np.log(v)
 a=x<1; d=x>1
 r=c/(1+c-x[a]); s=(1+c-x[d])/c
 t=np.empty_like(x)
 t[a]=np.log((1+c-x[a])/(1-x[a]))*np.log(x[a])-spence(1-r*x[a])+spence(1-r)
 t[d]=np.log(c/(x[d]-1))*np.log(x[d])+np.log(x[d])**2/2+spence(1-s/x[d])-spence(1-s)
 J=-spence(1+c)-x*t/(x-1)
 ph=(x*np.log(x)-x+1)/(x-1)**2
 def K(t):return (t*np.log1p(1/t)-r0*np.log1p(1/r0))/(t-r0)
 a=v/eta
 G=q*J-(eta**2-v)*ph + eta*v*(1+r0)**2/4*(K(a)-K(x*r0))/(x*r0-a)
 return G
if __name__=='__main__':
 x=np.exp(np.linspace(-40,25,50000)+.00001)
 for p in [.02,.03,.04,.05,.06,.07,.08,.09,.10,.11,.12,.125]:
    y=g(p,x)
    print(p,max(y)*3/np.log(2),np.log(x[y.argmax()]), 'true exp', (1-4*p/3)*np.log(3/p-3)/(1-(1-4*p/3)**2))
