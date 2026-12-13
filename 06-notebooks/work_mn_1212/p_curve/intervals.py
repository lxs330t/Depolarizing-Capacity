import json, math
vals={int(k):v for k,v in json.load(open('params.json')).items()}
def e(n):return (n/100)**11/480
def gap(n):return vals[n][-2]
def bound(n,m):
    dg=(e(m)-gap(m)-e(n)+gap(n))
    curvature=(1/(.693*(n/1000)*(1-n/1000))+11000/480*(m/100)**9)*((m-n)/1000)**2/8
    return max(e(n)-gap(m),min(e(n)-gap(n),e(m)-gap(m))-curvature)
n=20
while n<125:
    m=max(j for j in vals if j>n and (e(n)>gap(j)*1.03 or (n in vals and bound(n,j)>1e-6)))
    print(n,m,'mono' if gap(m)<e(n) else 'conv', (e(n)-gap(m)) if n==20 else bound(n,m))
    n=m
