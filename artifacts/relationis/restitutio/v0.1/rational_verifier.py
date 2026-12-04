"""Exact rational rectangular arithmetic; independent of NumPy and mpmath."""
from fractions import Fraction as F
from dataclasses import dataclass

@dataclass(frozen=True)
class I:
    lo: F
    hi: F
    def __post_init__(self):
        object.__setattr__(self,"lo",F(self.lo))
        object.__setattr__(self,"hi",F(self.hi))
        if self.lo>self.hi: raise ValueError("invalid interval")
    def __add__(a,b): return I(a.lo+b.lo,a.hi+b.hi)
    def __neg__(a): return I(-a.hi,-a.lo)
    def __sub__(a,b): return a+-b
    def __mul__(a,b):
        t=[x*y for x in (a.lo,a.hi) for y in (b.lo,b.hi)]
        return I(min(t),max(t))
    def upper_abs(a): return max(abs(a.lo),abs(a.hi))

@dataclass(frozen=True)
class C:
    re: I
    im: I
    def __add__(a,b): return C(a.re+b.re,a.im+b.im)
    def __neg__(a): return C(-a.re,-a.im)
    def __sub__(a,b): return a+-b
    def __mul__(a,b): return C(a.re*b.re-a.im*b.im,a.re*b.im+a.im*b.re)
    def bound(a): return a.re.upper_abs()+a.im.upper_abs()
    def disjoint(a,b):
        return a.re.hi<b.re.lo or b.re.hi<a.re.lo or a.im.hi<b.im.lo or b.im.hi<a.im.lo
    def interior(a,b):
        return b.re.lo<a.re.lo<=a.re.hi<b.re.hi and b.im.lo<a.im.lo<=a.im.hi<b.im.hi

def point(x=0,y=0): return C(I(x,x),I(y,y))
def csum(xs): return sum(xs,point())
def linear_certificate(A,b,R,x):
    n=len(b)
    if not n or len(A)!=n or len(R)!=n or len(x)!=n or any(len(row)!=n for row in A+R):
        raise ValueError("dimensions")
    E=[[point(int(i==j))-csum(R[i][k]*A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    q=max(sum(z.bound() for z in row) for row in E)
    if q>=1: return None
    r=[b[i]-csum(A[i][j]*x[j] for j in range(n)) for i in range(n)]
    d=max(csum(R[i][j]*r[j] for j in range(n)).bound() for i in range(n))
    return q,d/(1-q)

def horner(coeff,z):
    p=point()
    for c in reversed(coeff): p=p*z+c
    return p

def root_certificate(coeff,Z,c,R):
    if R==point(): return False
    derivative=[point(k)*coeff[k] for k in range(1,len(coeff))]
    E=point(1)-R*horner(derivative,Z)
    K=c-R*horner(coeff,c)+E*(Z-c)
    return E.bound()<1 and K.interior(Z)
