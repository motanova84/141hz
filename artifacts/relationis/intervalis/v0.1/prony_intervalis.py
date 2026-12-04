import numpy as np
import mpmath as mp
from fractions import Fraction
import json
iv=mp.iv
iv.dps=60

def box(z):
    z=complex(z)
    return iv.mpc(iv.mpf(z.real),iv.mpf(z.imag))
def upper(x): return x.b
def norm(x): return abs(x).b
def enc(x):
    def rat(t):
        sign,m,e,_=t
        return str(Fraction((-1)**sign*m)*Fraction(2)**e)
    return [rat(t) for t in x._mpi_]
def solve(A,b,M):
    n=len(b); R=np.linalg.inv(M); x=np.linalg.solve(M,np.array([complex(float(t.real.mid),float(t.imag.mid)) for t in b])); R=[[box(z) for z in row] for row in R]; X=[box(z) for z in x]
    E=[[iv.mpc(int(i==j))-sum(R[i][k]*A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    q=max(sum(norm(z) for z in row).b for row in E)
    if not q<1: raise ValueError('contraction')
    residual=[b[i]-sum(A[i][j]*X[j] for j in range(n)) for i in range(n)]
    rho=max(norm(sum(R[i][j]*residual[j] for j in range(n))) for i in range(n)); B=(rho/(1-q)).b
    delta=iv.mpf([-B,B]); return x,[z+iv.mpc(delta,delta) for z in X],q,B

def certify(y,eps):
    out={'status':'ABSTENTIO'}
    try:
        if len(y)!=14 or not np.all(np.isfinite(y)) or not iv.mpf(eps)>=0: raise ValueError('input')
        e=iv.mpf(eps).b; d=iv.mpf([-e,e]); Y=[box(z)+iv.mpc(d,d) for z in y]
        H=[[Y[i+j] for j in range(7)] for i in range(7)]; M=np.array([[y[i+j] for j in range(7)] for i in range(7)])
        c,C,q,B=solve(H,[-z for z in Y[7:]],M); out['qH']=enc(q); out['coefficient_radius']=enc(B)
        roots=np.roots(np.r_[1,c[::-1]]); Z=[box(z) for z in roots]
        Q=[iv.mpc(1)]
        for z in Z:
            new=[iv.mpc(0) for _ in range(len(Q)+1)]
            for k,t in enumerate(Q): new[k]-=z*t; new[k+1]+=t
            Q=new
        diff=[norm(C[k]-Q[k]) for k in range(7)]
        for exponent in range(-15,0):
            r=iv.mpf(10)**exponent
            if not all(abs(Z[i]-Z[j]).a>2*r.b for i in range(7) for j in range(i)): continue
            margins=[]
            for i,z in enumerate(Z):
                lhs=sum(diff[k]*(abs(z)+r)**k for k in range(7)); rhs=r
                for j,w in enumerate(Z):
                    if i!=j: rhs*=abs(z-w)-r
                margins.append((rhs-lhs).a)
            if min(margins)>0: break
        else: raise ValueError('Rouche separation')
        out['root_radius']=enc(r); out['rouche_margins']=[enc(t) for t in margins]; out['centers']=[[float(z.real),float(z.imag)] for z in roots]
        d=iv.mpf([-r.b,r.b]); W=[z+iv.mpc(d,d) for z in Z]; V=[[z**k for z in W] for k in range(7)]; VM=np.array([[z**k for z in roots] for k in range(7)])
        a,AA,q,B=solve(V,Y[:7],VM); out['qV']=enc(q); out['amplitude_radius']=enc(B); out['amplitudes']=[{'re':enc(z.real),'im':enc(z.imag)} for z in AA]
        N=sum(abs(box(z))**2 for z in a); loss=7*B**2/N
        out['fidelity_lower']=enc((1-loss).a); out['status']='CERTIFICADO' if loss.b<=iv.mpf('0.000001').a else 'ABSTENTIO'; out['reason']='fidelity threshold'
    except (ValueError,ZeroDivisionError,np.linalg.LinAlgError) as ex: out['reason']=str(ex)
    return out

if __name__=='__main__':
    results=[]
    for name,eps,collision in [('clean','1e-12',False),('small_noise','1e-9',False),('large_noise','0.01',False),('collision','1e-12',True)]:
        z=np.exp(2j*np.pi*np.arange(7)/7); a=np.arange(1,8)/7
        if collision:z[1]=z[0]
        y=np.array([sum(a*z**k) for k in range(14)])
        r=certify(y,eps); r['case']=name; results.append(r); print(name,r['status'],r.get('reason'))
    with open('intervalis_results.json','w') as f:json.dump(results,f,indent=2)
