import json,numpy as np,scipy.linalg as la
from pathlib import Path
def init():
 raw=json.loads(Path('../Tight_mn_Codex/continuation/sector_pilot/witness.json').read_text()); w=raw["witness"]
 M=np.array(w["amplitude"],float); M=M/la.norm(M)
 O=np.array(w["readout"],float)/raw["grid"]
 return M,O
def params(n):
 x=np.arange(n)//(n//4); same=x[:,None]==x[None,:]
 twist=1-2*((~same)&(x[:,None]>0)&(x[None,:]>0))
 return x,same,twist
M,O=init(); n=len(M)
x,same,twist=params(n)
def mlog(A):
 s,V=la.eigh(A); return (V*np.log2(np.maximum(s,1e-30)))@V.T
if __name__=='__main__':
 print("e",1-np.sum((M@O*same)**2))
 print("s",la.svdvals(M))
 print("sf",la.svdvals(M@M.T*same))
 print("block",np.linalg.norm(M.reshape(4,24,4,24),axis=(1,3)))
 print("O",np.linalg.norm(O.reshape(4,24,4,24),axis=(1,3)))
 D=M@M.T; Dc=D*same; L=mlog(Dc)-mlog(D)
 P=(M@O*same)@O.T
 proj=lambda Q:(Q+twist*Q.T)/2-M*np.sum(Q*M)
 mu=np.sum(proj(L@M)*proj(P))/np.sum(proj(P)**2)
 print("mu",mu, "norm",la.norm(proj(L@M-mu*P)))
 print("purity",np.trace(L@D))
 R=la.solve(M.T,P.T).T
 print("R",la.norm(R-R.T), la.eigvalsh((R+R.T)/2))
