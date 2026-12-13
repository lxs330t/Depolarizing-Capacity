import math,itertools
p=.1838417503149804
q=p/3
eta=1-4*q
w=1-p
def group(n,basis):
 def wt(x):return bin((x | (x>>n))&((1<<n)-1)).count("1")
 code=[0]
 for b in basis:
  code.extend([x^b for x in code])
 L=len(code)
 # Fourier transform on code
 b=[eta**wt(x) for x in code];b2=sum(x*x for x in b)/L
 scale=sum(wt(x)*b[i]*b[i] for i,x in enumerate(code))/(L*b2)
 for i in range(len(basis)):
  for j in range(L):
   if (j>>i)&1==0:
    k=j^(1<<i);b[j],b[k]=b[j]+b[k],b[j]-b[k]
 b=[x/L for x in b]
 ub=-sum(x*x*math.log(x) for x in b)/b2
 # aggregate orbit sums
 probs=[math.sqrt(w**(n-i)*q**i) for i in range(n+1)]
 d=[False]*(4**n)
 ue=0
 for i in range(4**n):
  if d[i]:continue
  r=[]
  for c in code:
   z=i^c;d[z]=True;r.append(probs[wt(z)])
  s=sum(r)/L
  ue+=s*sum(x*math.log(x/s) for x in r)
 ue/=b2
 return ub,ue,(ub-ue)/scale,(-math.log(b2)-ue)/scale
for n in range(1,10):
 print('n',n)
 for b in [[(1<<n)-1],[(1<<i)+1 for i in range(1,n)],[(1<<i)+1 for i in range(1,n)]+[((1<<n)-1)<<n], [1<<i | (1<<((i+1)%n) ^ 1<<((i-1)%n))<<n for i in range(n)]]:
  if b:print(group(n,b))
