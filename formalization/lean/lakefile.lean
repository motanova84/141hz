/-
Copyright (c) 2025 José Manuel Mota Burruezo. All rights reserved.
José Manuel Mota Burruezo · QCAL · ICQ (Instituto Conciencia Cuántica)
-/

import Lake
open Lake DSL

package f0derivation

require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @ "v4.3.0"

@[default_target]
lean_lib F0Derivation where
  -- Source files. Preserved verbatim copies stay outside this list.
  roots := #[`F0Derivation]
  globs := #[
    .one `F0Derivation.Basic,
    .one `F0Derivation.Complete,
    .one `F0Derivation.Constants,
    .one `F0Derivation.Convergence,
    .one `F0Derivation.Emergence,
    .one `F0Derivation.EmergentTime,
    .one `F0Derivation.F0Derivation,
    .one `F0Derivation.GoldenRatio,
    .one `F0Derivation.H_psi_core,
    .one `F0Derivation.HarmonicValidation,
    .one `F0Derivation.Invariants,
    .one `F0Derivation.Main,
    .one `F0Derivation.MainTheorem,
    .one `F0Derivation.Primes,
    .one `F0Derivation.PrimeSeries,
    .one `F0Derivation.QCAL,
    .one `F0Derivation.SATValidation,
    .one `F0Derivation.Zeta
  ]

lean_lib Invariants where
  -- Calabi-Yau spectral invariants
  roots := #[`Invariants]

lean_lib KappaPhi where
  -- κ_Π = 2.5773 corrected formalization
  roots := #[`KappaPhi]

lean_lib BerryKeating where
  -- Berry-Keating operator H_Ψ formalization
  roots := #[`BerryKeating]

lean_lib QCAL_SYNC_BRIDGE where
  -- Harmonic validation: f_base → f₀ → f_high
  roots := #[`QCAL_SYNC_BRIDGE]

lean_lib Noesis88 where
  -- Deductive chains and asymptotic stability
  roots := #[`Noesis88]
  globs := #[.submodules `Noesis88]

lean_lib EmergentTime where
  -- Emergent noetic time formalization
  roots := #[`F0Derivation.EmergentTime]

lean_lib TiempoNoetico where
  -- RAM-XVIII: Temporal emergence as noetic structure
  roots := #[`TiempoNoetico]

lean_lib MicrotubuleCoherence where
  -- Orch-OR theory: Quantum consciousness in microtubules
  roots := #[`MicrotubuleCoherence]

lean_lib GoldbachCircle where
  -- Hardy-Littlewood Circle Method: Large Sieve + Vaughan + Minor Arcs
  -- Main theorem: goldbach_existence_structural
  roots := #[`GoldbachCircle]
  globs := #[.submodules `GoldbachCircle]

lean_lib PicodePT where
  -- πCODE PT Non-Hermitian Operator: AdS/CFT + Riemann stabilizer
  -- Proves spectral reality under γ < γ_c = 2.57 (Bender-Boettcher 1998)
  srcDir := "../../physics"
  roots := #[`PicodePT]

lean_lib OperadorAutoadjuntoH where
  -- SC-1/SC-2/SC-3: Self-adjoint operator H on adelic L²(Σ)
  -- Weil trace formula, Weierstrass product Δ(s), Paley-Wiener identity Δ(s) = ξ(s)
  srcDir := "../../physics"
  roots := #[`OperadorAutoadjuntoH]

lean_lib RiemannAdelic where
  -- Frente I: rigidez analítica D ≡ Ξ (Spectral_Uniqueness)
  -- Frente II: traza regularizada Tr_reg sobre 𝔸_ℚˣ/ℚˣ (Trace_Fredholm)
  roots := #[`RiemannAdelic]
  globs := #[.submodules `RiemannAdelic]

lean_lib QCALPiTheorem where
  roots := #[`QCALPiTheorem]

lean_lib QCALSupport where
  roots := #[`QCAL.Support]

lean_exe f0derivation where
  root := `Main
  supportInterpreter := true
