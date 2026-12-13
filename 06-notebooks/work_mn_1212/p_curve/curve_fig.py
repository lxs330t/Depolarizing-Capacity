from math import log2,log10
import html
from pathlib import Path
def H(p):return 1+(1-p)*log2(1-p)+p*log2(p/3) if p else 1
def D(p):return (10*p)**11/480
def U(p):return (H(p)+D(p)) if p<=.125 else 2*(H(.125)+D(.125))*(1-4*p)
O=['<svg width="1190" height="520" xmlns="http://www.w3.org/2000/svg">','<rect width="1190" height="520" fill="white"/>']
ink='#172847';grey='#51647E';grid='#DBE2E9';c1='#13796E';c2='#843876';c3='#C45613'
def text(x,y,msg,size=18,color=ink,align='start',wt=400):
 O.append(f'<text x="{x}" y="{y}" font-family="PingFang SC, Helvetica Neue, sans-serif" font-size="{size}" font-weight="{wt}" text-anchor="{align}" fill="{color}">{html.escape(msg)}</text>')
def path(pts,col,w=2,fill="none",dash=''):
 a=' L '.join(f'{x:.3f} {y:.3f}' for x,y in pts)
 O.append(f'<path d="M {a}" stroke="{col}" stroke-width="{w}" fill="{fill}" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="{dash or "none"}"/>')
def dot(x,y,col,r=4):
 O.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="white" stroke-width="1.3"/>')
def v(x,y,t,c,dash=''):
 path([(x,y-6),(x+28,y-6)],c,3,dash=dash)
 text(x+37,y,t,17,grey)
x1=lambda p:78+478*p/.25
y1=lambda r:426-310*r
x2=lambda p:676+474*(p-.06)/.065
y2=lambda h:426-310*(log10(h)+6)/5
text(48,36,'单向蒸馏率的上下界',23,ink,wt=600)
text(631,36,'低噪声区的误差上界',23,ink,wt=600)
v(48,73,'Hashing 下界',c1)
v(245,73,'连续上界',c2,'7 5')
text(373,73,'阴影为两界之差',17,grey)
v(631,73,'十一阶统一上界',c2)
dot(866,67,c3,5)
text(882,73,'逐点计算的上界',17,grey)
text(78,103,'R(p)   (ebit / 对)',16,grey)
text(676,103,'超过 hashing 的部分   (ebit / 对，对数刻度)',16,grey)
for i in range(6):
 y=y1(i/5)
 text(65,y+6,f'{i/5:.1f}',16,grey,'end')
 path([(78,y),(556,y)],grid,1)
 x=x1(i*.05)
 text(x,452,f'{i*.05:.2f}',16,grey,'middle')
 for xx in ([x] if i in (0,5) else []):path([(xx,116),(xx,426)],grid,1)
 yy=y2(10**(i-6))
 text(663,yy+6,'10⁻'+'⁶⁵⁴³²¹'[i],16,grey,'end')
 path([(676,yy),(1150,yy)],grid,1)
for p in [.06,.075,.09,.1,.11,.125]:
 x=x2(p)
 text(x,452,str(p),16,grey,'middle')
for x in [676,1150]:path([(x,116),(x,426)],grid,1)
for x in [317,913]:text(x,492,'非恒等 Pauli 总概率 p',18,grey,'middle')
samp=[i/4000 for i in range(1001)]+[.1892896249152]
samp.sort()
lo=[(x1(p),y1(max(0,H(p)))) for p in samp]
hi=[(x1(p),y1(U(p))) for p in samp]
path(hi+lo[::-1],'none',0,'#E7D7E6')
path(lo,c1,3.6)
path(hi,c2,2.6,dash='7 5')
path([(x1(.1),y1(H(.1))),(x1(.1),426)],grey,1.2,dash='3 6')
dot(x1(.1),y1(H(.1)),ink,5)
text(x1(.1)+13,y1(H(.1))-10,'p = 0.10',17,ink,wt=500)
path([(x1(.189289625),426),(x1(.189289625)-32,393),(x1(.189289625)-98,393)],c1,1.3)
text(x1(.189289625)-106,399,'0.18929',16,c1,'end')
path([(x2(p/10000),y2(D(p/10000))) for p in range(600,1251)],c2,3)
path([(x2(.1),y2(D(.10))),(x2(.1),426)],grey,1.2,dash='3 6')
for line in Path('supplement/certified.txt').read_text().splitlines()[1:-1]:
 p,d=map(float,line.split()[:2])
 if p>=.06:dot(x2(p),y2(d),c3,4.6)
path([(x2(.1)-5,y2(D(.1))-6),(x2(.1)-37,y2(D(.1))-39),(x2(.1)-88,y2(D(.1))-39)],grey,1.2)
text(x2(.1)-96,y2(D(.1))-33,'p = 0.10',17,ink,'end',500)
O.append('</svg>')
Path('supplement/curve.svg').write_text('\n'.join(O))
