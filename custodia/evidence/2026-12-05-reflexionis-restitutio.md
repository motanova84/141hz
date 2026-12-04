# Verification evidence — 2026-12-05

Workflow commit: 544c6ea6149f95c2ac6dfc77df6c155860430db5.
Local Restitutio: `python -m unittest -v verify_principia_suite`: 7 tests passed. `python experiment.py`: clean CERTIFICADO deficit 2.9592779275200635e-14; noisy CERTIFICADO deficit 2.959363377280361e-10; large noise, zero inverse, duplicate root and missing sample ABSTENTIO. `sha256sum -c SHA256SUMS`: all 10 files passed after reproduction. These are local results, not Lean compilation evidence. Lean executable not found locally. No global seal is issued. CI outcome must be independently retrieved.
