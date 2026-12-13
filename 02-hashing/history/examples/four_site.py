"""Log and outward rounding helpers from the handoff four_site.py."""
import math
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path


def ln(q):
    """Outward rational endpoints, with Decimal.ln rounded to nearest."""
    q = F(q)
    with localcontext() as ctx:
        ctx.prec = 60
        def log_integer(n):
            if n == 1:
                return F(0), F(0)
            a = Decimal(n).ln()
            return F(a.next_minus()), F(a.next_plus())
        a, b = log_integer(q.numerator), log_integer(q.denominator)
        return a[0]-b[1], a[1]-b[0]


def outward(x, n=14):
    def fmt(a):
        k = abs(a)
        return ('-' if a < 0 else '') + f'{k//10**n}.{k%10**n:0{n}d}'
    lo, hi = x if isinstance(x, tuple) else (x, x)
    return fmt(math.floor(lo*10**n)), fmt(math.ceil(hi*10**n))

