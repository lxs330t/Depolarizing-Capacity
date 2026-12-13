// Exact arithmetic for the numerical statements of HANDOFF_CN.md.
// Run with node check_report.js. No packages. All intervals point outwards.
// This checks scalars, never a limit over physical input states.
"use strict";
const S = 10n**55n;
function assert(x, msg) { if(!x) throw new Error(msg); }
function floor(a,b) {
  assert(b>0n,"nonpositive denominator");
  return a<0n ? -((-a+b-1n)/b) : a/b;
}
const ceil = (a,b)=>-floor(-a,b);
const exact = a=>[a,a];
const rat = (a,b=1n)=>[floor(a*S,b),ceil(a*S,b)];
const dec = s=>{
  let [a,b=""]=s.split(".");
  assert(/^\d+$/.test(a+b) && b.length<=55,"decimal format");
  return exact(BigInt(a+b.padEnd(55,"0")));
};
const plus = (x,y)=>[x[0]+y[0],x[1]+y[1]];
const neg = x=>[-x[1],-x[0]];
const minus = (x,y)=>plus(x,neg(y));
const min = (a,b)=>a<b?a:b, max=(a,b)=>a>b?a:b;
function mul(x,y) {
  const p=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];
  return [floor(p.reduce(min),S),ceil(p.reduce(max),S)];
}
function div(x,y) {
  assert(y[0]>0n,"denominator interval");
  return mul(x,[floor(S*S,y[1]),ceil(S*S,y[0])]);
}
const one=rat(1n), two=rat(2n), three=rat(3n);
const sq=x=>mul(x,x), cube=x=>mul(x,sq(x));
function root(x,k){
  assert(0n<=x[0]&&x[1]<=S,"radicand outside [0,1]");
  function lower(n) {
    const v=n*S**(k-1n);
    let a=0n,b=S+1n;
    while(b-a>1n) {
      const c=(a+b)/2n;
      if(c**k<=v) a=c; else b=c;
    }
    return a;
  }
  return [lower(x[0]),lower(x[1])+1n];
}
// -ln(x), 0 < x <= 1. Scale up to x' in [1,2] and use
// ln(x')=2*sum z^(2j+1)/(2j+1), z=(x'-1)/(x'+1) <= 1/3.
function log12(x) {
  assert(x[0]>=S && x[1]<=2n*S,"log range");
  const z=div(minus(x,one),plus(x,one)), z2=sq(z);
  let t=z, s=rat(0n);
  for(let j=1n;j<=159n;j+=2n) {
    s=plus(s,div(t,rat(j)));
    t=mul(t,z2);
  }
  const tail=div(t,mul(rat(161n),minus(one,z2)));
  return mul(two,plus(s,[0n,tail[1]]));
}
const ln2=log12(two);
function mlog(x) {
  let k=0n;
  assert(x[0]>0n && x[1]<=S,"entropy domain");
  while(x[0]<S){x=mul(two,x); k++;}
  return minus(mul(rat(k),ln2),log12(x));
}
function H(p) {
  const w=minus(one,p),q=div(p,three);
  return minus(one,div(plus(mul(w,mlog(w)),mul(p,mlog(q))),ln2));
}
function low(p) {
  const q=div(p,three), b=mul(two,q), a=minus(one,b);
  const nu=plus(mul(two,root(mul(minus(one,p),q),2n)),b);
  return minus(mul(plus(one,mul(three,nu)),cube(plus(root(sq(a),3n),root(sq(b),3n)))),two);
}
function cross(p) {
  const eta=minus(one,mul(rat(4n,3n),p));
  return minus(one,plus(cube(eta),sq(eta)));
}
function plane(p) {
  return minus(plus(mul(rat(32n),cube(p)),mul(rat(144n),minus(p,sq(p)))),rat(27n));
}
function bracket(f,label,l,h) {
  assert(f(dec(l))[1]<0n && f(dec(h))[0]>0n,label);
  console.log(l+" < "+label+" < "+h);
}
bracket(low,"p_L","0.0315832758935583","0.0315832758935585");
bracket(cross,"p_x","0.1838417503149803","0.1838417503149806");
bracket(p=>neg(H(p)),"p_h","0.18928962491","0.18928962492");
bracket(plane,"p_pl","0.24365184707501","0.24365184707502");
const hash=H(dec("0.10"));
const gap=div(rat(1461n,10000000n),ln2);
const upper=plus(hash,gap);
assert(hash[0]>dec("0.372508156338603160")[1],"hashing");
assert(gap[1]<dec("0.000210777745474")[0],"gap");
assert(upper[1]<dec("0.372718934084078")[0],"rate");
assert(minus(dec("0.372718934084078"),dec("0.372508088486227"))[1]===dec("0.000210845597851")[0],"tail");
assert(31n*1568n*216n===27n*1792n*217n,"exponent ratio");
console.log("Verified the p=0.10 conversions, dyadic tail update and exponent ratio.");
console.log("The scalar 1461/10^7 and a_n/n lower bound require their source proofs.");
