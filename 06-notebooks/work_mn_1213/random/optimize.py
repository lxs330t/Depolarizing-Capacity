import math
def compute(p,k,t):
    q=p/3; w=1-p; eta=1-4*q;nu=2*math.sqrt(w*q)+2*q; h=nu**k
    ell=math.log(w/q); sigma2=2*math.sqrt(w*q)/nu
    y=[1.]
    for i in range(k):
        f=[0.]* (i+2)
        for j in range(i+1):
            f[j]+=y[j]*(1-sigma2)
            f[j+1]+=y[j]*sigma2*.5
            f[abs(j-1)]+=y[j]*sigma2*.5
        y=f
    t2=t
    def val(x):
        return math.expm1((1+t2)*math.log1p(math.exp(x)))*math.exp(-x)
    E=sum(y[j]*(val(j*ell/2)+val(-j*ell/2))/2 for j in range(k+1))
    log_M=math.log1p(h*(E-1)/(1+h))
    g=math.log(nu/(eta*eta))
    gamma=math.log1p(h*(-math.expm1(-g*k))/(1+h*math.exp(-g*k)))
    return log_M,gamma,h
def opt(p,k,t,c=.1):
    lm,gamma,h=compute(p,k,t)
    best=(-1.e30,0,0)
    for z in [x/100 for x in range(450,1500,2)]:
        n=math.ceil(z/gamma)
        L=c/math.sqrt(n*k*h)
        margin=L-math.exp(-n*gamma)
        if margin<=0:continue
        r=math.ceil((n*lm-math.log(margin/(1+t)))/(t*math.log(2.)))
        gain=(n*math.log1p(h)-r*math.log(2.)+math.log(margin*t/(1+t))-math.log(n*k*math.log(2.)))/math.log(10.)
        if gain>best[0]: best=(gain,n,r,margin,n*gamma,math.log(n*k,10))
    return best
if __name__=='__main__':
 for k in [8,12,16,20,24,32,40,48,56,64,72,82,96,120,144,176,220]:
    print(k,max((opt(.184,k,t/256),t) for t in range(1,45)))
