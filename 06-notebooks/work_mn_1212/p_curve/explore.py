import numpy as np
from scipy.special import spence
from scipy.optimize import differential_evolution
def point(p):
 v=4*p/3; eta=1-v; q=v/4; c=eta/q; b=eta+v*np.log(v)
 x=np.exp(np.linspace(-36,35,6000)); a=x<1; d=x>1
 r=c/(1+c-x[a]); s=(1+c-x[d])/c
 t=np.empty_like(x)
 t[a]=np.log((1+c-x[a])/(1-x[a]))*np.log(x[a])-spence(1-r*x[a])+spence(1-r)
 t[d]=np.log(c/(x[d]-1))*np.log(x[d])+np.log(x[d])**2/2+spence(1-s/x[d])-spence(1-s)
 J=-spence(1+c)-x*t/(x-1)
 ph=(x*np.log(x)-x+1)/(x-1)**2
 g=q*J-(b-v)*ph
 e=q*J-(eta-v)*ph
 z1=1-1/np.cosh(np.log(x)/3); z2=(x-1)**-2; z3=np.sqrt(x)
 R=1+(1-p)*np.log2(1-p)+p*np.log2(p/3)
 def val(param,disp=False):
    w,gamma,t=param
    h=1-w*z1
    L=(1-h*h)*z2
    P=(z3-h)**2*z2
    A0=max(g+t*L); f=min(.999999,3*A0/t)
    # coarse upper
    beta=min(-v*np.log(v)+v*eta*f/(2*(1-f)), -v*np.log(v)-eta*np.log(eta))
    A1=max(e+beta*L+gamma*P)
    gain=(3*A1+np.log1p(np.exp(-gamma/(v*eta))))/np.log(2)
    if disp: print('p',p,'R',round(R,6),'gain',round(gain,10),'slope', round((R+gain)/(.25-p),5),'wt, gamma, t, A0, f, beta, A1',*(float('%.6g'%a) for a in (w,gamma,t,A0,f,beta,A1)),flush=True)
    return gain
 r=differential_evolution(val,[(.001,.99),(.001,1.3),(.005,2)],seed=45,tol=1e-5,popsize=7,maxiter=90)
 val(r.x,True)
if __name__=='__main__':
 for p in [.04,.05,.06,.07,.08,.09,.10,.11,.12,.13,.14,.15,.16,.17,.18,.19,.20]:point(p)
