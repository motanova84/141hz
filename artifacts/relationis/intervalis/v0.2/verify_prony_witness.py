"""Independent end-to-end verifier. All witness coordinates are rational strings."""
from rational_verifier import I,C,F,point,linear_certificate,root_certificate,horner
from itertools import combinations
import json,sys

def scalar(v):
    if not isinstance(v,str): raise ValueError("rational strings required")
    return F(v)

def pt(v):
    if len(v)!=2: raise ValueError("complex point")
    return point(*map(scalar,v))

def box(v):
    if len(v)!=2 or any(len(a)!=2 for a in v): raise ValueError("complex box")
    return C(*(I(*map(scalar,a)) for a in v))

def around(c,r):
    return C(I(c.re.lo-r,c.re.hi+r),I(c.im.lo-r,c.im.hi+r))

def linear(A,b,w):
    R=[[pt(z) for z in row] for row in w["R"]]
    x=[pt(z) for z in w["x"]]
    result=linear_certificate(A,b,R,x)
    if result is None: raise ValueError("linear contraction")
    q,r=result
    return [around(z,r) for z in x],x,r,q

def verify(w):
    y=[box(z) for z in w["samples"]]
    if len(y)!=14: raise ValueError("14 samples required")
    H=[[y[i+j] for j in range(7)] for i in range(7)]
    coeff,_,_,qh=linear(H,[-z for z in y[7:]],w["hankel"])
    coeff.append(point(1))
    Z=[]
    for root in w["roots"]:
        z=box(root["box"]); c=pt(root["center"]); R=pt(root["R"])
        if not (z.re.lo<=c.re.lo<=z.re.hi and z.im.lo<=c.im.lo<=z.im.hi):
            raise ValueError("center outside box")
        if not root_certificate(coeff,z,c,R): raise ValueError("root contraction")
        Z.append(z)
    if len(Z)!=7 or not all(a.disjoint(b) for a,b in combinations(Z,2)):
        raise ValueError("pole separation")
    V=[[horner([point()]*j+[point(1)],z) for z in Z] for j in range(7)]
    amplitudes,x,r,qv=linear(V,y[:7],w["vandermonde"])
    norm2=sum(z.re.lo**2+z.im.lo**2 for z in x)
    if norm2<=0: raise ValueError("zero candidate norm")
    deficit=7*r*r/norm2
    return {"status":"CERTIFICADO" if deficit<=F(1,1000000) else "ABSTENTIO",
            "q_h":str(qh),"q_v":str(qv),"amplitude_radius":str(r),
            "fidelity_deficit_upper":str(deficit),
            "amplitudes":[[[str(z.re.lo),str(z.re.hi)],[str(z.im.lo),str(z.im.hi)]] for z in amplitudes]}

if __name__=="__main__":
    try:
        with open(sys.argv[1]) as f: result=verify(json.load(f))
    except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError) as e:
        result={"status":"ABSTENTIO","reason":str(e)}
    print(json.dumps(result,indent=2))
    sys.exit(0 if result["status"]=="CERTIFICADO" else 1)
