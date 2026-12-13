import warnings
warnings.filterwarnings("ignore",category=RuntimeWarning)
from explore import *
import scipy.sparse.linalg as sla
def opto(M,O,same,iters=100,eps=1e-11):
 for t in range(iters):
  O0=O; O=la.polar(M.T @ (M@O*same))[0]
  if la.norm(O-O0)<eps: break
 return O
def check(M,O,twist,same):
 n=len(M)
 O=opto(M,O,same)
 G=M@M.T; L=mlog(G*same)-mlog(G)
 P=(M@O*same)@O.T
 proj=lambda Q:(Q+twist*Q.T)/2-M*np.sum(Q*M)
 mu=np.sum(proj(L@M)*proj(P))/np.sum(proj(P)**2)
 R=la.solve(M.T,P.T).T
 print("mu",mu, "norm", la.norm(R-R.T), la.norm(proj(L@M-mu*P)))
 H=L-mu*(R+R.T)/2; H=H-np.eye(n)*np.trace(G@H)
 print("H", la.eigvalsh(H)[:10])
 for sign in (1,-1):
  project=lambda Q:(Q+sign*twist*Q.T)/2
  def op(q):
   r=q.reshape(n,n); return (project(H@project(r))+5*(r-project(r))).ravel()
  F=sla.LinearOperator((n*n,n*n),matvec=op)
  s,v=sla.eigsh(F,k=2,which='SA',tol=1e-8,maxiter=1000)
  print("eig",sign,s)
if __name__=="__main__":
 import pathlib
 for path in sorted(pathlib.Path('../Tight_mn_Codex/continuation').glob('*/witness*.json')):
  data=json.loads(path.read_text()); grid=data['grid']
  if 'rows' in data: w=next(r for r in data['rows'] if r['p']=='1/10')
  else: w=data["witness"]
  M=np.array(w["amplitude"],float); M=M/la.norm(M)
  O=np.array(w["readout"],float)/grid
  print("dim",len(M))
  x,same,twist=params(len(M))
  check(M,O,twist,same)
