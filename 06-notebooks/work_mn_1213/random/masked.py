import math
p=.1838417503149804
q=p/3; w=1-p;eta=1-4*q;nu=eta**2
for k in range(2,20,2):
 h=nu**k;P0=(1+eta**k)/2
 b=(1+h)/2
 cost=math.log(P0/b)
 target=-math.log(eta**k/P0)
 print(k,cost,target,cost-target)
