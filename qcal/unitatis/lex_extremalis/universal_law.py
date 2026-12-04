"""QCAL Lex Asymptotica: exact rational coefficients for connected weighted graphs.
Default: standard-library verification. --numeric: independent high-precision check (mpmath).
All phases are in a fixed weighted-horizontal gauge; energies are dimensionless.
"""
from fractions import Fraction as F
from itertools import combinations
import argparse
import json
from math import isqrt
import unittest


def require(condition, message):
    if not condition:
        raise ValueError(message)


def solve(A, b):
    """Exact Gaussian elimination over Q."""
    n = len(b)
    M = [[F(x) for x in row] + [F(y)] for row, y in zip(A, b)]
    for i in range(n):
        pivot = next((j for j in range(i, n) if M[j][i]), None)
        require(pivot is not None, 'singular system')
        M[i], M[pivot] = M[pivot], M[i]
        d = M[i][i]
        M[i] = [x/d for x in M[i]]
        for j in range(n):
            if j != i:
                d = M[j][i]
                M[j] = [x-d*y for x,y in zip(M[j],M[i])]
    return [row[-1] for row in M]


def coefficient(n, edges):
    """edges: iterable of (i,j,positive weight,phase), i<j, zero-based.
    Integers, Fraction or exact rational strings accepted; floats rejected.
    The coefficient is n || L0^+ p ||^2. Disconnected/zero/nonhorizontal rejected.
    """
    require(isinstance(n,int) and not isinstance(n,bool) and n>=2,'invalid n')
    L = [[F(0) for _ in range(n)] for _ in range(n)]
    s, balance = [F(0)]*n, [F(0)]*n
    seen = set()
    adj = [set() for _ in range(n)]
    for i,j,w,t in edges:
        require(isinstance(i,int) and isinstance(j,int) and 0<=i<j<n,'invalid endpoints')
        require((i,j) not in seen,'duplicate edge')
        require(isinstance(w,(int,str,F)) and isinstance(t,(int,str,F)),'use exact rational inputs')
        w,t = F(w),F(t)
        require(w>0,'nonpositive weight')
        seen.add((i,j)); adj[i].add(j); adj[j].add(i)
        L[i][i]+=w; L[j][j]+=w; L[i][j]-=w; L[j][i]-=w
        balance[i]-=w*t; balance[j]+=w*t
        s[i]+=w*t*t; s[j]+=w*t*t
    visited={0}; stack=[0]
    while stack:
        for j in adj[stack.pop()]-visited:
            visited.add(j); stack.append(j)
    require(len(visited)==n,'disconnected graph')
    require(not any(balance),'not weighted-horizontal')
    S=sum(s); require(S>0,'zero circulation')
    p=[v/S for v in s]
    z=solve([[x+F(1,n) for x in row] for row in L], [x-F(1,n) for x in p])
    if sum(z)!=0 or any(sum(a*b for a,b in zip(row,z))!=pi-F(1,n) for row,pi in zip(L,p)):
        raise ArithmeticError('exact Poisson residual')
    return {'p':p,'N_eff':1/sum(x*x for x in p),'kappa':n*sum(x*x for x in z),'poisson':z,'S':S}


def complete(n, phases):
    return [(i,j,1,phases.get((i,j),0)) for i,j in combinations(range(n),2)]


def cycle(vertices):
    q={}
    for i,j in zip(vertices,vertices[1:]+vertices[:1]):
        e=min(i,j),max(i,j)
        q[e]=q.get(e,0)+(1 if i<j else -1)
    return q


def shared(n,a=0,b=1,sign=1):
    q={}
    for j in range(n):
        if j not in (a,b):
            for e,v in cycle([a,b,j]).items():
                q[e]=q.get(e,0)+sign*v
    return q


def sqrt_upper(q, denominator=10**12):
    """Rational upper rounding of sqrt(q); no floating-point operations."""
    q=F(q)
    require(q>=0 and isinstance(denominator,int) and denominator>0,'invalid square root')
    a=q.numerator*denominator**2; b=q.denominator
    k=isqrt(a//b)
    return F(k+(k*k*b<a),denominator)


def finite_certificate(n, edges, t, target='0.999999'):
    """Sufficient finite-t fidelity certificate, exact rational decisions.
    t scales the supplied horizontal phase direction. A failed bound is inconclusive.
    """
    edges=list(edges)
    r=coefficient(n,edges)
    require(isinstance(t,(int,str,F)) and isinstance(target,(int,str,F)), 'use exact rational inputs')
    t=abs(F(t)); target=F(target)
    require(0<=target<=1,'invalid target')
    L=[[F(0) for _ in range(n)] for _ in range(n)]
    for i,j,w,a in edges:
        w=F(w); L[i][i]+=w; L[j][j]+=w; L[i][j]-=w; L[j][i]-=w
    M=[[v+F(1,n) for v in row] for row in L]
    cols=[solve(M,[F(int(i==j))-F(1,n) for i in range(n)]) for j in range(n)]
    # L0^+ is symmetric; ||L0^+||_op <= max absolute row sum.
    gamma=1/max(sum(abs(cols[j][i]) for j in range(n)) for i in range(n))
    A=sqrt_upper(2*sum(F(w)**2*F(a)**2 for i,j,w,a in edges))
    S=r['S']; s=[S*pi for pi in r['p']]
    B2=sqrt_upper(sum((si-S/n)**2 for si in s)/(4*n))
    B3=sqrt_upper(F(2,n))*sum(F(w)*abs(F(a))**3 for i,j,w,a in edges)/6
    D=gamma-A*t-S*t*t/(2*n)
    if D<=0:
        return {'gap_lower':gamma,'denominator':D,'defect_upper':None,'guaranteed':False}
    B=B2*t*t+B3*t**3
    U=B*B/(D*D+B*B)
    return {'gap_lower':gamma,'denominator':D,'defect_upper':U,'fidelity_lower':1-U,'guaranteed':U<=1-target}


def example_graph():
    return [(0,1,1,1),(0,2,1,-1),(1,2,1,1),(2,3,1,0)]


class ExactTests(unittest.TestCase):
    def test_complete_cycles(self):
        for n in range(3,13):
            for m in range(3,n+1):
                r=coefficient(n,complete(n,cycle(list(range(m)))))
                self.assertEqual(r['kappa'],F(n-m,m*n*n))
                self.assertEqual(r['N_eff'],m)

    def test_all_42_extremizers(self):
        for a,b in combinations(range(7),2):
            for sign in (-1,1):
                r=coefficient(7,complete(7,shared(7,a,b,sign)))
                self.assertEqual(r['kappa'],F(8,245))
                self.assertEqual(r['N_eff'],F(35,13))

    def test_weight_scaling(self):
        e=example_graph(); k=coefficient(4,e)['kappa']
        self.assertEqual(coefficient(4,[(i,j,3*w,t) for i,j,w,t in e])['kappa'],k/9)

    def test_phase_scaling(self):
        e=example_graph(); k=coefficient(4,e)['kappa']
        self.assertEqual(coefficient(4,[(i,j,w,-5*t) for i,j,w,t in e])['kappa'],k)

    def test_weighted_horizontal(self):
        e=[(0,1,2,F(1,2)),(0,2,3,F(-1,3)),(1,2,5,F(1,5))]
        r=coefficient(3,e)
        self.assertGreater(r['kappa'],0)

    def test_invalid(self):
        for n,e in [(3,[(0,1,1,0)]),(3,[(0,1,1,1),(1,2,1,0)]),(3,complete(3,{})),(3,[(0,1,-1,1)]),(3,[(0,1,1,0),(0,1,1,0)]),(3,[(0,1,1,.1)])]:
            with self.assertRaises(ValueError): coefficient(n,e)

    def test_graph_dependence(self):
        a=coefficient(4,example_graph()); b=coefficient(4,complete(4,cycle([0,1,2])))
        self.assertEqual(a['p'],b['p'])
        self.assertNotEqual(a['kappa'],b['kappa'])

    def test_finite_certificate(self):
        e=example_graph()
        self.assertTrue(finite_certificate(4,e,'0.001')['guaranteed'])
        self.assertEqual(finite_certificate(4,e,0)['defect_upper'],0)
        self.assertFalse(finite_certificate(4,e,100)['guaranteed'])
        for q in (F(0),F(2),F(1,7),F(49,4)):
            u=sqrt_upper(q); self.assertGreaterEqual(u*u,q)
            if u>0: self.assertLess((u-F(1,10**12))**2,q)

    def test_LE1_rational_checks(self):
        # Same rational constants as the global K7 proof; no sampling used here.
        self.assertEqual(F(6,7)**2+F(53,70)**2+F(27,70)**2,F(3569,2450))
        self.assertLess(F(3569,2450),F(52,35))
        self.assertGreater(F(3,5)**2,F(8,25))
        self.assertLess(F(7,5)**2/10,F(1,4))
        self.assertEqual(-F(12,7)+F(4,35)+F(121,100),-F(39,100))
        self.assertEqual(-F(39,100)+F(6,5)/10,-F(27,100))
        r=F(9,50)
        self.assertLess(((F(181,1000)*r*r+F(9,100)*r**3)/(7-F(283,200)*r-r*r/7))**2,F(1,10**6))


def numeric():
    import mpmath as mp
    mp.mp.dps=70
    def rat(x):
        x=F(x); return mp.mpf(x.numerator)/x.denominator
    out=[]
    examples=[('K7 triangle',7,complete(7,cycle([0,1,2]))),('K7 shared edge',7,complete(7,shared(7))),('K7 uniform',7,complete(7,cycle(list(range(7))))),('K4 triangle',4,complete(4,cycle([0,1,2]))),('triangle with tail',4,example_graph()),('weighted triangle',3,[(0,1,2,F(1,2)),(0,2,3,F(-1,3)),(1,2,5,F(1,5))])]
    for name,n,edges in examples:
        expected=coefficient(n,edges)['kappa']; rows=[]
        for ts in ['0.01','0.001','0.0001','0.00001']:
            t=mp.mpf(ts); L=mp.matrix(n)
            for i,j,w,a in edges:
                w=rat(w); a=rat(a)
                L[i,i]+=w; L[j,j]+=w
                L[i,j]=-w*mp.exp(1j*t*a); L[j,i]=mp.conj(L[i,j])
            E,V=mp.eighe(L); u=V[:,0]; mean=sum(u)/n
            defect=sum(abs(x-mean)**2 for x in u)
            ratio=defect/E[0]**2
            cert=finite_certificate(n,edges,ts)
            if cert['defect_upper'] is None or defect>rat(cert['defect_upper'])+mp.mpf('1e-60'):
                raise ArithmeticError('finite bound check failed: '+name)
            rows.append({'t':ts,'energy':mp.nstr(E[0],18),'ratio':mp.nstr(ratio,18),'abs_error':mp.nstr(abs(ratio-rat(expected)),8),'defect':mp.nstr(defect,18),'finite_upper':mp.nstr(rat(cert['defect_upper']),18)})
        if abs(ratio-rat(expected))>mp.mpf('1e-8'):
            raise ArithmeticError('high precision convergence check failed: '+name)
        out.append({'name':name,'kappa_exact':str(expected),'samples':rows})
    return {'mpmath':mp.__version__,'decimal_digits':mp.mp.dps,'examples':out}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--numeric',action='store_true',help='run high-precision eigensolver checks')
    args=parser.parse_args()
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ExactTests))
    if not result.wasSuccessful(): raise SystemExit(1)
    data={'exact_tests':result.testsRun,'K7_extremizer':coefficient(7,complete(7,shared(7))),'K4_triangle':coefficient(4,complete(4,cycle([0,1,2]))),'triangle_with_tail':coefficient(4,example_graph()),'tail_finite_certificate':finite_certificate(4,example_graph(),'0.001')}
    if args.numeric: data['numerical']=numeric()
    print(json.dumps(data,default=str,indent=2))

if __name__=='__main__': main()
