import numpy as np
P=np.array([np.eye(2), [[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]])
for p in [.005,.025,.05,.1,.125,.25]:
 m=P*np.sqrt(np.array([1-p,p/3,p/3,p/3])[:,None,None])
 # v[r,a,b]
 v=m.transpose(2,0,1)
 x=np.einsum("rab,rcd->bcad",v.conj(),v).reshape(8,8)
 s=np.linalg.svd(x,compute_uv=False); print(p,s,-np.log2((1+s[0])/2))
