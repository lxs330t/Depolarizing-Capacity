import numpy as np
import scipy.optimize as so
P=np.array([np.eye(2), [[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
h=np.kron(np.eye(2),np.kron(np.eye(4),np.diag([1,0,0,0]))+np.kron(np.diag([1,0,0,0]),np.eye(4)))/2
for p in [.005,.025,.05,.1,.125,.25]:
 def proj(theta):
  m=P*np.array([np.cos(theta)]+[np.sin(theta)/np.sqrt(3)]*3)[:,None,None]
  v=m.transpose(2,0,1)
  A=np.einsum("rab,scb,ij->rais cj",v,v.conj(),np.eye(4))
  return (A+A.transpose(0,2,1,3,5,4)).reshape(32,32)/2
 theta0=np.arcsin(np.sqrt(p)); Id=np.eye(32)
 def f(y):
  a,b,l=y
  W=proj(theta0+a)+np.exp(b)*proj(theta0+a+np.pi/2)
  top=np.linalg.eigvalsh(W+l*((1-p)*Id-h))[-1]
  return (np.log(top)-np.sin(a)**2*b)/np.log(2)
 res=so.minimize(f,[.01,-1,p],method="Nelder-Mead",options={"maxiter":1000,"xatol":1e-11,"fatol":1e-12})
 print(p,res.x,-res.fun)
