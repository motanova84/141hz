"""Fail-closed custody orchestrator. Run from any directory."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
H=ROOT/"artifacts/relationis/hamiltoniana/v0.1"
V=ROOT/"artifacts/relationis/intervalis/v0.2"
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def run(cmd,cwd):
    try:
        p=subprocess.run(cmd,cwd=cwd,capture_output=True,text=True,timeout=900,env={**os.environ,"PYTHONOPTIMIZE":"0"})
        return {"passed":p.returncode==0,"exit_code":p.returncode,"stdout":p.stdout,"stderr":p.stderr}
    except (OSError,subprocess.TimeoutExpired) as e:
        return {"passed":False,"error":str(e)}
def main():
    gates={}
    gates["hamiltoniana"]=run([sys.executable,"verify.py"],H)
    gates["rational_primitives"]=run([sys.executable,"verify_principia_suite.py"],V)
    gates["lean"]=run(["lake","build","QCAL.Unitatis","QCAL.Relationis"],ROOT)
    for name in ("septem","autodynamica","scalar_intervals","prony_full_witness"):
        gates[name]={"passed":False,"state":"PENDING_INTEGRATION"}
    required=[H/"verify.py",H/"laboratorium_dynamica_hamiltoniana.py",H/"hamiltoniana_results.json",H/"SHA256SUMS",V/"rational_verifier.py",V/"verify_prony_witness.py",V/"verify_principia_suite.py",V/"formal/QCAL/Relationis/CertificatorIntervalis.lean",V/"formal/QCAL/Relationis/CertificatorPronyIntervalis.lean",ROOT/"QCAL/Unitatis.lean",ROOT/"QCAL/Relationis.lean",ROOT/"docs/PRINCIPIA_GEOMETRIAE_RELATIONIS.md",ROOT/"custodia/CUSTODIA_QCAL_MANIFEST.md",Path(__file__).resolve()]
    missing=[str(p.relative_to(ROOT)) for p in required if not p.is_file()]
    hashes={str(p.relative_to(ROOT)):digest(p) for p in required if p.is_file()}
    report={"protocol":"PRINCIPIA_CUSTODIA_V1","reference":{"f0_hz":"141.7001","psi_target":"0.999999","measured":False},"gates":gates,"missing":missing,"source_file_sha256":hashes,"all_gates_passed":not missing and all(g["passed"] for g in gates.values())}
    report["manifest_sha256"]=hashlib.sha256(json.dumps(report,sort_keys=True,ensure_ascii=False,separators=(",",":")).encode()).hexdigest()
    (ROOT/"MANIFEST_SHA256.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2))
    return 0 if report["all_gates_passed"] else 1
if __name__=="__main__": sys.exit(main())
