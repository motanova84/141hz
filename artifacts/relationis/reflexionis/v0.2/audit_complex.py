from rational_verifier import I,C,F,point,horner
from itertools import product
import json

def inside(B,z):
    return B.re.lo<=z.re.lo<=B.re.hi and B.im.lo<=z.im.lo<=B.im.hi

def samples(B):
    return [point(x,y) for x,y in product((B.re.lo,(B.re.lo+B.re.hi)/2,B.re.hi),(B.im.lo,(B.im.lo+B.im.hi)/2,B.im.hi))]
ints=[I(a,b) for a in map(F,range(-2,3)) for b in map(F,range(-2,3)) if a<=b]
boxes=[C(a,b) for a,b in product(ints,repeat=2)]
counts={'complex_product':0,'horner':0}
for A,B in product(boxes[::5],repeat=2):
    enclosure=A*B
    for a,b in product(samples(A),samples(B)):
        if not inside(enclosure,a*b): raise AssertionError('product')
        counts['complex_product']+=1
for Z in boxes:
    coeff=[C(I(-1,2),I(-2,1)),C(I(0,1),I(-1,0)),point(1)]
    enclosure=horner(coeff,Z)
    for z,a,b in product(samples(Z),samples(coeff[0]),samples(coeff[1])):
        if not inside(enclosure,a+b*z+z*z): raise AssertionError('horner')
        counts['horner']+=1
print(json.dumps(counts,sort_keys=True))
