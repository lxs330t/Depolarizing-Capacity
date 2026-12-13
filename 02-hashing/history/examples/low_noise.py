"""Analytic low-noise bound. Decimal values for illustration, not interval tests.
Analytic proof is in main/proof_CN.md. The endpoint inequalities used there
are rigorously tested by main/filter_bound.py.
"""
from decimal import Decimal as D, localcontext
def upper(p):
    assert D(0)<p<=D('.10')
    v=4*p/3
    eta=1-v
    L=v*(1-v.ln())
    c=4*eta/v
    e0=D('.002051312293262')
    e1=D('.01000344')*(p*10)**3*(L/(v*(1-(D(2)/15).ln())))**2
    if p>D('.04'):
        return min(e0,e1)
    A=c.ln()-2-(1+c*c).ln()/(2*c)
    x=eta*A/L
    assert x>2*c.ln()
    e2=3*L*(-x-1).exp()/D(2).ln()
    return min(e0,e1,e2)
if __name__=='__main__':
    with localcontext() as ctx:
        ctx.prec=44
        print("p, analytic upper bound on excess in bits (display rounded)")
        for p in ('.10','.08','.06','.05','.04','.03','.02','.01','.005','.001','.0001'):
            print(p,format(upper(D(p)),'.10E'))
