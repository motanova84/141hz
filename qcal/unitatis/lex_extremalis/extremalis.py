"""Lex Extremalis K7: exact rational participation and sufficient radius certificate."""
from fractions import Fraction as F
from itertools import combinations
EDGES = tuple(combinations(range(7), 2))
KMAX = F(8,245)


def participation(values):
    q = tuple(F(str(x)) for x in values)
    if len(q) != 21:
        raise ValueError('21 edge coordinates required')
    balance = [F(0)]*7
    s = [F(0)]*7
    for (i,j), x in zip(EDGES,q):
        balance[i] -= x
        balance[j] += x
        s[i] += x*x
        s[j] += x*x
    if any(balance):
        raise ValueError('not an exactly horizontal circulation')
    S = sum(s)
    if not S:
        raise ValueError('zero circulation has no participation distribution')
    p = tuple(x/S for x in s)
    c = sum(x*x for x in p)
    k = (c-F(1,7))/7
    assert 0 <= k <= KMAX
    return dict(p=p, N_eff=1/c, kappa=k, norm_sq=S/2)


def radius_bound(radius):
    """For ||phi||_edge <= radius, in [0,1], return exact rational upper bound on 1-Psi_P."""
    r = F(str(radius))
    if not 0 <= r <= 1:
        raise ValueError('radius must be between 0 and 1')
    denominator = 7-F(283,200)*r-r*r/7
    numerator = F(181,1000)*r*r+F(9,100)*r**3
    return (numerator/denominator)**2


def certificate(radius, target='0.999999'):
    r, target = F(str(radius)), F(str(target))
    if not 0 <= target <= 1:
        raise ValueError('target outside [0,1]')
    bound = radius_bound(r)
    return dict(radius=r, defect_upper=bound, fidelity_lower=1-bound,
                target=target, guaranteed=bound <= 1-target)


def shared_edge():
    q = dict.fromkeys(EDGES,0)
    q[0,1] = 5
    for j in range(2,7):
        q[1,j] = 1
        q[0,j] = -1
    return tuple(q[e] for e in EDGES)


def rational_checks():
    assert F(6,7)**2+F(53,70)**2+F(27,70)**2 == F(3569,2450) < F(52,35)
    assert F(3,5)**2 > F(8,25)
    assert F(7,5)**2/10 < F(1,2)**2
    assert -F(12,7)+F(4,35)+F(121,100) == -F(39,100)
    assert -F(39,100)+F(6,5)/10 == -F(27,100)
    assert F(181,1000)**2 > KMAX
    assert F(9,100)**2 > F(2,7)/36
    assert F(283,200)**2 > 2
    assert participation(shared_edge())['kappa'] == KMAX
    assert certificate('0.18')['guaranteed']
    for r, lower in [(F(1),F(1,9)),(F(1,4),F(7,50))]:
        c=F(1,7)-r*r/84-r*r*(F(181,1000)+F(9,100)*r)**2/(7-F(283,200)*r-r*r/7)
        assert c>lower
    assert 9*F(9,2000)<F(1,16)
    assert F(50,7)*F(9,2000)<F(9,50)**2
    return True


if __name__ == '__main__':
    import json
    rational_checks()
    print(json.dumps({'extremizer':participation(shared_edge()),
                      'certificate':certificate('0.18')},default=str,indent=2))
