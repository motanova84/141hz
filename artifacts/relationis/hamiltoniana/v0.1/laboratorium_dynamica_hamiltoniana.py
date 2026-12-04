import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import beta
import json

def run(nu, omega, phase=0., silent=False, v0=0., tol=1e-11, wrong=False):
    A=np.zeros((28,28)); A[20,22]=omega; A[22,20]=-omega; A[21,23]=.75*omega; A[23,21]=-.75*omega
    s0=.8 if omega==0 else .9
    c=.6 if omega==0 else (.0 if silent else .5)
    y=np.zeros(30,complex); y[21]=np.sqrt(c); y[23]=np.sqrt(1-c)*np.exp(1j*phase); y[28:]=[s0,v0]
    def diag(s):
        d=np.zeros(28); d[:21]=1; d[21]=abs(s)**(2*nu)
        dp=np.zeros(28); dp[21]=2*nu*abs(s)**(2*nu-1)*np.sign(s) if s else 0
        return d,dp
    def rhs(t,y):
        p=y[:28]; s,v=y[28:].real; d,dp=diag(s); ap=A@p; comm=A@(d*p)-d*ap
        return np.r_[-1j*d*p-v*ap,v,-np.vdot(p,dp*p+(-1 if wrong else 1)*comm).real]
    def event(t,y): return y[28].real
    T=4/np.sqrt(2*c)*s0**(1-nu)*beta(1/(2*nu),.5)/(2*nu) if c else None
    sol=solve_ivp(rhs,(0,2.2*T if omega==0 else 12),y,events=event,method='DOP853',rtol=tol,atol=tol/100,max_step=.05)
    assert sol.success
    p=sol.y[:28]; s,v=sol.y[28:].real; norm=np.sum(abs(p)**2,axis=0); E=.5*v*v+np.sum(abs(p[:21])**2,axis=0)+abs(s)**(2*nu)*abs(p[21])**2
    crosses=[dict(t=float(t),v=float(z[29].real),pcrit=float(abs(z[21])**2),psil=float(abs(z[23])**2)) for t,z in zip(sol.t_events[0],sol.y_events[0])]
    return dict(nu=nu,omega=omega,phase=phase,silent=silent,v0=v0,tol=tol,wrong_sign=wrong,norm_error=float(max(abs(norm-1))),energy_error=float(max(abs(E-E[0]))),energy_initial=float(E[0]),crossings=crosses,T_exact=T if omega==0 else None,T_numeric=2*(crosses[1]['t']-crosses[0]['t']) if omega==0 and len(crosses)>1 else None,v_exact=np.sqrt(2*c)*s0**nu if omega==0 else None,s_final=float(s[-1]))
if __name__=='__main__':
    results=[run(n,0) for n in [.5,1,1.5]]+[run(1,.8),run(1,.8,tol=1e-13),run(1,.8,wrong=True),run(1,.8,silent=True),run(1,.8,silent=True,v0=-.5)]
    print(json.dumps(results,indent=2))
