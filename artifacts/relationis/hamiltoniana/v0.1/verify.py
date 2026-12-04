import json, math, subprocess, sys
from pathlib import Path
p=Path(__file__).resolve().parent
r=json.loads(subprocess.check_output([sys.executable,str(p/'laboratorium_dynamica_hamiltoniana.py')]))
ref=json.loads((p/'hamiltoniana_results.json').read_text())
assert len(r)==len(ref)==8
for a,b in zip(r,ref):
    for k in ('nu','omega','phase','silent','v0','tol','wrong_sign'):
        assert a[k]==b[k]
    assert a['norm_error']<1e-8
    assert a['energy_error']>0.1 if a['wrong_sign'] else a['energy_error']<1e-8
    assert len(a['crossings'])==len(b['crossings'])
    for c,d in zip(a['crossings'],b['crossings']):
        for k in c: assert math.isclose(c[k],d[k],abs_tol=1e-7,rel_tol=1e-7)
    if a['omega']==0:
        assert math.isclose(a['T_numeric'],a['T_exact'],rel_tol=1e-7)
        assert math.isclose(abs(a['crossings'][0]['v']),a['v_exact'],rel_tol=1e-7)
assert r[6]['s_final']==.9 and r[7]['crossings'][0]['pcrit']>0.1
print('PASS: 8 scenarios; reference equality:',r==ref)
