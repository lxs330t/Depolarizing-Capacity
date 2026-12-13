import math as m,itertools as it
p=.1838417503149804
q=p/3
ell=m.log((1-p)/q)
d=1/(1+m.sqrt(q/(1-p))); eta=1-4*q
def K(j):
 x=abs(j)*ell/2
 return m.cosh(x)*m.log1p(m.exp(-2*x))+x*m.exp(-x)
v={0:1}; E=[0];B=[0]
for k in range(1,41):
 v={j:(1-d)*v.get(j,0)+d/2*(v.get(j-1,0)+v.get(j+1,0)) for j in range(-k,k+1)}
 t=eta**k
 E.append(sum(v[j]*K(j) for j in v)*t*t)
 B.append(((1+t)*m.log(1+t)+(1-t)*m.log(1-t))/2)
def DB(weights):
 z=[eta**j for j in weights]; ev=[sum(zv*(-1)**(bin(x&i).count('1')) for i,zv in enumerate(z)) for x in range(len(z))]
 return sum(z*m.log(z) for z in ev)/len(z)
