# Testimonium — 2026-12-04
Local commands executed:
- Hamiltoniana: sha256sum -c SHA256SUMS (6/6); python verify.py (PASS: 8 scenarios; reference equality: True).
- Intervalis v0.1: python prony_intervalis.py (clean CERTIFICADO; small_noise CERTIFICADO; large_noise ABSTENTIO Rouche separation; collision ABSTENTIO contraction); sha256sum -c SHA256SUMS (4/4).
Remote blob identifiers compared with local git hash-object:
- Hamiltoniana verify.py: 9367531ab52b8432deefd0203a49e97d737094eb
- Hamiltoniana laboratorium_dynamica_hamiltoniana.py: 12cec0a8087d0e90bf626e623b53cb6e8ac63e4a
- Hamiltoniana hamiltoniana_results.json: 5cc467394244ee179877ede4f1f0bc9bd1348587
- Intervalis prony_intervalis.py: aa8d2d0b1330b55f16be73680d901440a8fd1d9d
All four matched. Local manifest checks do not imply remote manifest verification. Intervalis v0.1 uses synthetic observations and uncertainty bounds, not actual injected noise. No Lean/Lake executable found in local PATH. No global seal; v0.2 full witness and master suite execution pending.
