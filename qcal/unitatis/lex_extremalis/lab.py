"""Independent numerical regression. Requires NumPy and SciPy."""
import json
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import minimize
from extremalis import EDGES,shared_edge,radius_bound
B=np.zeros((7,21)); U=np.zeros((7,21))
for j,(a,b) in enumerate(EDGES):
    B[a,j]=-1; B[b,j]=1; U[a,j]=U[b,j]=1
Q=null_space(B)
rng=np.random.default_rng(1417)
def concentration(z):
    x=z/np.linalg.norm(z); q=Q@x; s=U@(q*q)
    f=s@s/4
    grad=Q.T@(q*(U.T@s))
    return -f,-(grad-x*(x@grad))/np.linalg.norm(z)
values=[]
for _ in range(100):
    r=minimize(concentration,rng.normal(size=15),jac=True,method='BFGS',options={'gtol':1e-10,'maxiter':500})
    values.append(-r.fun)
q=np.array(shared_edge(),float); q/=np.linalg.norm(q)
x=Q.T@q;s=U@(q*q); f=s@s/4
H=Q.T@(np.diag(U.T@s)+2*np.diag(q)@U.T@U@np.diag(q))@Q-4*f*np.eye(15)
V=null_space(x[None,:]); eig=np.linalg.eigvalsh(V.T@H@V)
def direct(q):
    A=np.ones((7,7),complex)-np.eye(7)
    for (a,b),v in zip(EDGES,q): A[a,b]=np.exp(1j*v); A[b,a]=A[a,b].conjugate()
    e,v=np.linalg.eigh(6*np.eye(7)-A); u=v[:,0]; defect=np.linalg.norm(u-u.mean())**2
    return float(e[0]),float(defect),float(e[1]-e[0])
rows=[]
for t in [.18,.1,.05,.025,.0125]:
    e,d,g=direct(t*q); bound=float(radius_bound(str(t)))
    assert d<=bound+1e-15
    rows.append(dict(radius=t,energy=e,defect=d,ratio=d/e**2,bound=bound,gap=g))
maxratio=0
for _ in range(1000):
    z=rng.normal(size=15); q0=.18*Q@z/np.linalg.norm(z); e,d,g=direct(q0)
    maxratio=max(maxratio,d/float(radius_bound('.18')))
    assert d<=float(radius_bound('.18'))+1e-15
res=dict(seed=1417,starts=100,max_concentration=max(values),starts_at_max=int(sum(abs(v-13/35)<1e-9 for v in values)),hessian_eigenvalues=eig.tolist(),extremizer=rows,random_checks=1000,max_random_fraction_of_bound=maxratio,numpy=np.__version__)
print(json.dumps(res,indent=2))
