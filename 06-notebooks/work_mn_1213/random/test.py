import math
p=.1838417503149804
q=p/3
eta=1-4*q
w=1-p
def logratio(t,a):
    def g(x):
        return ((1+x)**a+(1-x)**a)/2
    def h(x):
        return x**(1/a)
    b=g(eta*t)
    e=2*q*g(t) + ((h(w)+h(q))**a)*2**(1-a)*g(math.sqrt(1-4*(1-t*t)*h(w)*h(q)/(h(w)+h(q))**2))
    return math.log(b/e)
for i in range(1,21):
    t=i/20
    print(t, [logratio(t,a) for a in (1.0001,1.25,1.5,1.9,1.9999,2.0)])
