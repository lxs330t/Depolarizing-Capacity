import numpy as np
import scipy.optimize as so
P=np.array([np.eye(2), [[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
for p in [.005,.025,.05,.1,.125,.25]:
 m=P*np.sqrt(np.array([1-p,p/3,p/3,p/3])[:,None,None])
 v=m.transpose(2,0,1)
 A=np.einsum("rab,scb,ij->rais cj",v,v.conj(),np.eye(4))
 B=(A+A.transpose(0,2,1,3,5,4)).reshape(32,32)/2
 h=np.kron(np.eye(2),np.kron(np.eye(4),np.diag([1,0,0,0]))+np.kron(np.diag([1,0,0,0]),np.eye(4)))/2
 f=lambda l: np.linalg.eigvalsh(B+l*((1-p)*np.eye(32)-h))[-1]
 res=so.minimize_scalar(f,tol=1e-12)
 print(p,res.x,res.fun,-np.log2(res.fun), f(0),-np.log2(f(0)))
