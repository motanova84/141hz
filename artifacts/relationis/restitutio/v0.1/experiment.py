import numpy as np
import json,copy
from rational_verifier import F,point,csum,horner
from verify_prony_witness import verify,around,box

def enc(z): return [str(F(float(z.real))),str(F(float(z.imag)))]
def encbox(z): return [[str(z.re.lo),str(z.re.hi)],[str(z.im.lo),str(z.im.hi)]]
def lin(A,b):
    R=np.linalg.inv(A); x=R@b
    return {'R':[[enc(z) for z in row] for row in R],'x':[enc(z) for z in x]},x

def produce(obs,eps,radius):
    y=np.array([complex(float(z.re.lo),float(z.im.lo)) for z in obs]); H=np.array([[y[i+j] for j in range(7)] for i in range(7)])
    h,c=lin(H,-y[7:]); p=np.r_[1,c[::-1]]; roots=sorted(np.roots(p),key=np.angle)
    V=np.array([[z**j for z in roots] for j in range(7)]); v,_=lin(V,y[:7]); rr=[]
    for z in roots:
        q=enc(z); center=point(*map(F,q)); rr.append({'center':q,'box':encbox(around(center,radius)),'R':enc(1/np.polyval(np.polyder(p),z))})
    return {'samples':[encbox(around(z,eps)) for z in obs],'hankel':h,'roots':rr,'vandermonde':v}

def contains(b,z): return b.re.lo<=z.re.lo<=b.re.hi and b.im.lo<=z.im.lo<=b.im.hi

def main():
    roots=[point(1),point(-1),point(0,1),point(0,-1),point(F(3,5),F(4,5)),point(F(3,5),F(-4,5)),point(F(-3,5),F(4,5))]
    amps=[point(F(j+1,7),F((-1)**j,10)) for j in range(7)]
    clean=[csum(a*horner([point()]*n+[point(1)],z) for a,z in zip(amps,roots)) for n in range(14)]
    eps=F(1,10**12); noise=[point(eps*F((-1)**n,3),eps*F(1,4)) for n in range(14)]
    assert all(z.re.lo**2+z.im.lo**2<=eps**2 for z in noise)
    obs=[a+b for a,b in zip(clean,noise)]; results={}
    for name,e,r in [('clean',F(0),F(1,10**9)),('noisy',eps,F(1,10**7)),('large',F(1,10),F(1,10**7))]:
        w=produce(clean if name=='clean' else obs,e,r)
        with open(name+'_witness.json','w') as f: json.dump(w,f,sort_keys=True,indent=2)
        try: result=verify(w)
        except ValueError as ex: result={'status':'ABSTENTIO','reason':str(ex)}
        if name!='large':
            assert result['status']=='CERTIFICADO',result
            for rr,aa in zip(w['roots'],result['amplitudes']):
                matches=[i for i,z in enumerate(roots) if contains(box(rr['box']),z)]
                assert len(matches)==1 and contains(box(aa),amps[matches[0]])
            result['truth_containment']=True
        else: assert result['status']=='ABSTENTIO'
        results[name]=result
    w=json.load(open('noisy_witness.json'))
    for name,change in [('zero_inverse',lambda t:t['hankel'].update(R=[[['0','0']]*7 for _ in range(7)])),('duplicate_root',lambda t:t['roots'].__setitem__(1,t['roots'][0])),('missing_sample',lambda t:t['samples'].pop())]:
        t=copy.deepcopy(w); change(t)
        try: result=verify(t)
        except ValueError as ex: result={'status':'ABSTENTIO','reason':str(ex)}
        assert result['status']=='ABSTENTIO'; results[name]=result
    with open('results.json','w') as f: json.dump(results,f,sort_keys=True,indent=2)
    for name,r in results.items(): print(name,r['status'],r.get('reason',''),float(F(r['fidelity_deficit_upper'])) if 'fidelity_deficit_upper' in r else '')
if __name__=='__main__': main()
