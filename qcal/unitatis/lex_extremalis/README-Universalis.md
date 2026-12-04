# Lex Asymptotica Universalis · QCAL ∞³

**Mathematical domain:** finite, simple, connected, undirected weighted graphs; positive edge weights; unnormalized magnetic Laplacian; nonzero weighted-horizontal real phase direction (`B W phi = 0`). Fidelity is the squared ground-state overlap in the fixed horizontal frame. The frequency 141.700100 Hz and target 0.999999 are QCAL reference values, not parameters fitted by this theorem.

## Run the verification

From the repository root on the `unitatis/genesis-v0.1` branch:

```bash
python qcal/unitatis/lex_extremalis/universal_law.py
```

Python 3.9+; standard library only. Nine exact-arithmetic test methods include 55 complete-graph cycle cases, 42 signed extremizers of K7, weighted examples, invalid input handling and rational finite-radius certificates. A nonzero exit status indicates failure. For independent high-precision diagonalizations (optional):

```bash
python -m pip install mpmath==1.3.0
python qcal/unitatis/lex_extremalis/universal_law.py --numeric
```

The second command additionally checks 24 Hermitian diagonalizations at 70 decimal digits (six geometries, four amplitudes). The exact and numerical paths are separate: the latter uses the magnetic Laplacian itself rather than the rational Poisson solver. It also checks the finite bound at every sampled point. High precision is not interval arithmetic.

## The theorem

Let `s_i = sum_j w_ij phi_ij^2`, `S = sum_i s_i`, `p = s/S`, `E = lambda_min(L(t))` and `Psi_P = Tr(P0 P(t))`. If `L0_plus` is the Moore–Penrose pseudoinverse of the unperturbed graph Laplacian,

$$\lim_{t\to0}\frac{1-\Psi_P(t)}{E(t)^2}=\kappa_G=n\|L_0^+p\|_2^2.$$

On the complete graph of unit weights, this reduces to

$$\kappa_{K_n}=\frac{n-N_{\mathrm{eff}}}{n^2N_{\mathrm{eff}}},\qquad N_{\mathrm{eff}}=\frac{1}{\sum_i p_i^2}.$$

For K7, the sharp asymptotic maximum is 8/245, attained exactly by a shared-edge sum of five coherently oriented triangles, up to scale and permutation. The minimum effective participation is 35/13. The full analytic proof is separate from tests; numerical samples do not establish a global maximum.

## Exact coefficient and finite certificate

`coefficient(n, edges)` accepts tuples `(i,j,w,phi)` with zero-based `i<j`, positive rational weights, and rational phases (integers, `Fraction`, or strings such as `"1/3"`). It checks connectivity and weighted horizontal balance, solves the zero-mean Poisson equation over the rationals, and checks its residual exactly.

`finite_certificate(n, edges, t, target="0.999999")` bounds the actual finite-amplitude fidelity for phases `t*phi`. It computes a conservative gap bound from exact row sums of the pseudoinverse and rounds all square-root upper bounds upward using integer arithmetic. It returns an inconclusive verdict if its sufficient conditions fail, not a proof of fidelity violation.

An exact reproducible example:

```python
from universal_law import coefficient, finite_certificate, complete, shared
edges = complete(7, shared(7))
print(coefficient(7, edges)["kappa"])  # 8/245
print(finite_certificate(7, edges, "0.001")["guaranteed"])
```

Run the snippet from this directory. The old K7 uniform-radius certificate and interactive browser instrument remain available (`extremalis.py`, `Certificator_Participationis.html`). The sharper K7-specific guarantee is `||phi|| <= 0.18 => Psi_P >= 0.999999`.

## Scientific material

- `Lex_Universalis.md`: theorem, full perturbation derivation, exact cycle formulas, general weighted-graph law, spectral bounds, Poisson formulation and finite certificate.
- `Lex_Extremalis_clean.md`: complete sharp K7 proof with equality classification, finite-radius and local energy certificates, laboratory data.
- `universal_results.json`, `universal_tests.txt`: execution evidence (exact fractions and numerical samples).
- `ParticipationExtremal.lean`: previously prepared auxiliary arithmetic lemmas; not a compiled proof of the complete spectral theorem.

The law is universal within its stated mathematical domain. It does not assert a universal physical frequency, solve a Millennium problem, or claim that 8/245 is a sharp bound for other graphs or finite positive energy. No empirical physical data are used.
