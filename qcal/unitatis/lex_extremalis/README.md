# Lex Extremalis · Certificator Participationis — LE.1

> **Lex Asymptotica Universalis:** [demostración general y verificación](README-Universalis.md). Ejecutar `python universal_law.py` desde este directorio, o `python universal_law.py --numeric` con mpmath 1.3.0 instalado.


Companion to Principia Unitatis QCAL ∞³. Complete graph K7, unit weights, horizontal U(1) phase representative. See `Proof.md` for the sharp theorem, equality classification and the analytic finite-radius certificate. Neither the finite model nor the auxiliary Lean lemmas establish a universal physical frequency or solve a Millennium problem.

## Reproduction

- Open `Certificator_Participationis.html` in a browser (offline; exact BigInt rational decisions).
- `python extremalis.py` evaluates the shared-edge extremizer and a conservative radius.
- `python -m unittest -v` runs the seven standard-library tests.
- With NumPy and SciPy installed, `python lab.py > lab-results.json` reproduces 100 BFGS starts, the constrained Hessian, direct diagonalizations and 1000 random regression checks.
- With Playwright and Chromium installed, `python browser_test.py` checks the HTML controls. Its Chromium path is `/usr/bin/chromium`; adapt to your platform.
- `ParticipationExtremal.lean` contains seven auxiliary arithmetic lemmas. Move into a compatible Mathlib project and run `lake env lean ParticipationExtremal.lean`. Not compiled in creation environment; the full matrix/projector theorem is not formalized by these lemmas.

Exact inputs are rational phases in the horizontal frame, not arbitrary gauge representatives. The browser accepts decimals and treats entered phases as a direction. The chosen radius defines a separate, uniform certificate. A failed certificate is inconclusive rather than proof of violation.

The bound `8/245` is an asymptotic coefficient, not a bound for the exact ratio at positive energy. The rational certificate `U(r)` is a sufficient bound at finite radius. The energy-only variant E≤0.0045 requires the local assumption ||phi||≤1.

No network calls, no physical experiments, no token transactions. Reference frequency 141.700100 Hz and target 0.999999 do not enter the extremal proof.
