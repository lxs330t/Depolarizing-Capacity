from prototype import *
def classes2(a,b,c,d):
 assert d%2==0
 return [(1,2)]*d+[(1,0)]*((a+c-b-d)//2)+[(2,0)]*((b+c-a-d)//2)+[(3,0)]*((a+b-c-d)//2)
def EL(vv,r=2):
 n=1<<r; distribution={(0,)*(n-1):1.}
 for a,b in vv:
  nxt={}
  col=[(bin(y&a).count('1')%2)+2*(bin(y&b).count('1')%2) for y in range(1,n)]
  for i,u in enumerate((1-p,q,q,q)):
   v=tuple((int(i==0)-int(i==j)) for j in col)
   for t,w0 in distribution.items():
    t2=tuple(x+y for x,y in zip(t,v));nxt[t2]=nxt.get(t2,0.)+u*w0
  distribution=nxt
 return sum(w0*m.log1p(sum(m.exp(-ell*u) for u in k)) for k,w0 in distribution.items())
global_cache={}
def E2(a,b,c):
 a,b,c=sorted((a,b,c))
 if (a,b,c) not in global_cache:
  U=E[a]+E[b]+E[c]
  if U-DB([0,a,b,c])>-.009 and c<=7:
   U=max(EL(classes2(a,b,c,d)) for d in range(0,a+b-c+1,2))
  global_cache[(a,b,c)]=U
 return global_cache[(a,b,c)]
if __name__=='__main__':
 for a in range(2,6):
  z=[]
  for b in range(a,11):
   for c in range(b+(a%2),a+b+1,2):
    db=DB([0,a,b,c]);de=E2(a,b,c);z.append((db-de,a,b,c))
  print('rank2',sorted(z)[:7])
trips=[(i,j,i^j) for i in range(1,8) for j in range(i+1,8) if i^j>j]
perms=[(0,i,j,i^j,k,i^k,j^k,i^j^k) for i in range(1,8) for j in range(1,8) if j!=i for k in range(1,8) if k!=i and k!=j and k!=i^j]
def grid3():
 seen=set()
 for a in range(2,6):
  for b in range(a,10):
   for c in range(b+a%2,a+b+1,2):
    for d in range(b,10):
     for e in range(d+a%2,a+d+1,2):
      for f in range(d+b%2,b+d+1,2):
       if abs(e-f)>c:continue
       for g in range(d+c%2,min(d+c,e+b,f+a)+1,2):
        if abs(g-e)>b or abs(g-f)>a:continue
        W=(0,a,b,c,d,e,f,g)
        if W in seen:continue
        M=tuple(-sum((-1)**bin(x&i).count('1')*W[i] for i in range(8))//2 for x in range(1,8))
        if min(M)<0:continue
        for pi in perms:seen.add(tuple(W[i] for i in pi))
        yield W,M
def u3(W):
 gamma=[E[x] for x in W]; g=sum(gamma)
 gains=[sum(gamma[j] for j in t)-E2(*(W[j] for j in t)) for t in trips]
 return g-max(gains)
if __name__=='__main__':
 bad=[];s=0
 for W,M in grid3():
  s+=1;gap=DB(W)-u3(W)
  if gap<0:bad.append((sum(M)/2,W,M,gap))
 print(s,len(bad))
 print(*sorted(bad,reverse=True)[:30],sep='\n')
def cl3(m,k=0):
 if k==7:
  if all(x%2==0 for x in m):yield [(i+1,0) for i,t in enumerate(m) for _ in range(t//2)]
  return
 t=trips[k]
 for j in range(1+min(m[h-1] for h in t)):
  m2=tuple(x-j*(i+1 in t) for i,x in enumerate(m))
  for cls in cl3(m2,k+1):yield [t[:2]]*j+cls
if __name__=='__main__':
 from collections import Counter
 c=Counter();t=0
 for _,W,M,gap in bad:
  for v in cl3(M):
   c[len(v)]+=1;t+=4**len(v)
 print(c,t)
