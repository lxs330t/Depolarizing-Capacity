exec(open('explore.py').read().split("if __name__")[0].replace("val(r.x,True)","return r.x").replace('popsize=7,maxiter=90','popsize=5,maxiter=58'))
from multiprocessing import Pool
import json
def fixed(p, par):
 v=4*p/3; eta=1-v; q=v/4; c=eta/q; b=eta+v*np.log(v)
 x=np.exp(np.linspace(-50,50,50000)+.000010); a=x<1; d=x>1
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
 w,gamma,t=par
 h=1-w*z1
 L=(1-h*h)*z2
 P=(z3-h)**2*z2
 A0=max(g+t*L)*1.012; f=min(.999999,3*A0/t)
 beta=-v*np.log(v)+v*eta*f/(2*(1-f))+.00003
 A1=max(e+beta*L+gamma*P)*1.008
 gain=(3*A1+np.log1p(np.exp(-gamma/(v*eta))))/np.log(2)
 return [w,gamma,t,A0,f,beta,A1,gain, R+gain]
def make(n):
 p=n/1000
 a=point(p)
 par=np.round(a,5); par[1]-=.00015; par[2]*=.997
 vals=fixed(p,par)
 return (n,[float("%.13g"%v) for v in vals])
if __name__=='__main__':
 with Pool(4) as pool:
  res=dict(pool.map(make,[32,35,36,38,40,42,44,46,48,50,52,54,56,58,60,62,63,64,65,66,67,68,69]+list(range(70,126))))
 json.dump(res,open('params.json','w'))
 for n,val in res.items():
  print(n,'gain',round(val[-2],11),'slack', '%.4g'%((n/100)**11/480-val[-2]),'R',val[-1])
