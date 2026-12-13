const S=10n**50n, Z=1n<<30n, D=Z*Z, c=26n, a=2n, b=13n
const min=(a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b
const ck=(v,s='assertion failed')=>{if(!v)throw Error(s)}
function fl(a,b){ck(b>0n);return a>=0n?a/b:-((-a+b-1n)/b)}
function ce(a,b){return -fl(-a,b)}
const frac=(a,b=1n)=>[fl(S*a,b),ce(S*a,b)]
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]]
const sub=(x,y)=>[x[0]-y[1],x[1]-y[0]]
function mul(x,y){
 let p=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]]
 return [fl(p.reduce(min),S),ce(p.reduce(max),S)]
}
function scale(x,a,b=1n){
 if(b<0n)return scale(x,-a,-b)
 if(a<0n)return scale([-x[1],-x[0]],-a,b)
 return [fl(x[0]*a,b),ce(x[1]*a,b)]
}
function lnsmall(a,b){
 ck(a>=b&&a<=2n*b)
 let r=a-b,d=a+b,s=r*S/d,x=0n
 for(let i=1n;i<129n;i+=2n){x+=2n*s/i;s=s*r*r/(d*d)}
 return [x,x+512n]
}
const ln2=lnsmall(2n,1n)
function ln(a,b=1n){
 ck(a>0n&&b>0n)
 if(a<b)return scale(ln(b,a),-1n)
 let k=0n
 while(a>2n*b){k++;b*=2n}
 return add(lnsmall(a,b),scale(ln2,k))
}
function smallLi(a,b){
 ck(0n<=a&&2n*a<=b)
 let s=S,x=0n
 for(let i=1n;i<=192n;i++){s=s*a/b;x+=s/(i*i)}
 return [x,x+600n]
}
const li1=add(scale(smallLi(1n,2n),2n),mul(ln2,ln2))
function Li(a,b=1n){
 ck(b>0n&&a<=b)
 if(a===b)return li1
 if(a<0n){
  let l=ln(b-a,b)
  return sub(scale(Li(-a,b-a),-1n),scale(mul(l,l),1n,2n))
 }
 if(2n*a>b)return sub(sub(li1,Li(b-a,b)),mul(ln(a,b),ln(b-a,b)))
 return smallLi(a,b)
}
const J0=scale(Li(-c),-1n)
function J(n,d){
 if(n===0n)return J0
 if(n===d)return sub(add(J0,frac(1n)),scale(ln(c+1n),c+1n,c))
 let l=ln(n,d),t=(1n+c)*d-n,T
 if(n<d)T=add(sub(mul(ln(t,d-n),l),Li(c*n,t)),Li(c*d,t))
 else T=add(add(mul(ln(c*d,n-d),l),scale(mul(l,l),1n,2n)),sub(Li(t,c*n),Li(t,c*d)))
 return sub(J0,scale(T,n,n-d))
}
function phi(n,d){
 if(n===0n)return frac(1n)
 if(n===d)return frac(1n,2n)
 return scale(add(scale(ln(n,d),n),frac(d-n)),d,(n-d)**2n)
}
function K(n,d){
 if(n===0n)return ln2
 if(n===d)return sub(ln2,frac(1n,2n))
 return scale(sub(scale(ln(n+d,n),n),scale(ln2,d)),1n,n-d)
}
const Ka=K(a,b)
function C(n,d){return scale(sub(Ka,K(n,d)),26n*b*d,225n*(b*n-a*d))}
function val(z){
 let n=z*z,positive=add(scale(J(n,D),1n,30n),C(n,D))
 let negative=scale(phi(n,D),139n,225n)
 let sig=sub(frac(1n,2n),frac(n,n+4n*D))
 return {z,pos:positive[1],neg:negative[0],sig:sig[1]}
}
function verify(short=false,n=487n,d=10000000n){
 ck(J0[0]-ln(27n)[1]-ce(2n*(26n*S-ln(27n)[0])*ln(2601n)[1],2600n*S)>frac(348n,100n)[1])
 const A=short?0n:frac(n,d)[0],Lo=val(0n),Hi=val(short?Z*155n/4n:Z*512n)
 if(!short)ck(Hi.pos<A&&Hi.sig<0n)
 let count=0,worst=-5n*S
 let todo=[[Lo,Hi]]
 while(todo.length){
  let [l,h]=todo.pop()
  let z=l.sig>0n?l.z:h.z
  let U=l.pos-h.neg+ce(827n*l.sig*D,2000n*(z+Z)**2n)
  if(l.z>=51n*Z)U-=fl(29n*S*D,1000n*h.z*h.z)
  if(U<A){count++;worst=max(worst,U)}
  else {
    ck(h.z-l.z>1n,'failed near '+String(l.z)+' for '+String(U))
    let m=val((l.z+h.z)/2n)
    todo.push([l,m],[m,h])
  }
 }
 return [count,String(worst),String(Hi.pos),String(ce(3n*n*S*S,d*ln2[0]))].join(' ')
}
console.log(verify())
console.log(verify(true))
const R=add(ln2,add(scale(ln(9n,10n),9n,10n),scale(ln(1n,30n),1n,10n)))
const U=ce((R[1]+frac(1461n,10000000n)[1])*S,ln2[0])
ck(U<372718934084078n*10n**35n)
ck(fl(R[0]*S,ln2[1])>372508156338603160n*10n**32n)
console.log(String(U))

