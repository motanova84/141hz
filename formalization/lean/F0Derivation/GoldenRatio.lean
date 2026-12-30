/-
Copyright (c) 2025 José Manuel Mota Burruezo. All rights reserved.
-/

import F0Derivation.Basic
import Mathlib.Data.Real.GoldenRatio
import Mathlib.Data.Real.Irrational
import Mathlib.Tactic
import Mathlib.Topology.Basic

/-!
# Golden Ratio Properties

This file contains properties of the golden ratio φ = (1 + √5)/2
and its connection to f₀ through φ³.

## Main Results

- `phi_squared_eq`: φ² = φ + 1 (defining equation)
- `phi_cubed_value`: φ³ ≈ 4.236
- `phi_algebraic`: φ is algebraic of degree 2

-/

namespace F0Derivation

-- ═══════════════════════════════════════════════════════════════
-- GOLDEN RATIO PROPERTIES
-- ═══════════════════════════════════════════════════════════════

/-- φ satisfies the quadratic x² - x - 1 = 0 -/
theorem phi_quadratic : φ^2 - φ - 1 = 0 := by
  have h := phi_squared
  linarith

/-- Alternative form: φ² = φ + 1 -/
theorem phi_squared_eq : φ^2 = φ + 1 :=
  phi_squared

/-- φ³ = φ² × φ = (φ + 1) × φ = φ² + φ = 2φ + 1 -/
theorem phi_cubed_formula : φ_cubed = 2 * φ + 1 := by
  have hs := phi_squared_eq
  unfold φ_cubed
  calc φ ^ 3 = φ * φ ^ 2 := by ring
    _ = φ * (φ + 1) := by rw [hs]
    _ = φ ^ 2 + φ := by ring
    _ = (φ + 1) + φ := by rw [hs]
    _ = 2 * φ + 1 := by ring

/-- Numerical bounds for φ -/
theorem phi_bounds : 1.618 < φ ∧ φ < 1.619 :=
  phi_approx

/-- Numerical bounds for φ³ -/
theorem phi_cubed_bounds : 4.236 < φ_cubed ∧ φ_cubed < 4.237 :=
  F0Derivation.phi_cubed_approx

/-- φ is irrational -/
theorem phi_irrational : Irrational φ := by
  have hsqrt : Irrational (Real.sqrt 5) :=
    Nat.Prime.irrational_sqrt (show Nat.Prime 5 by norm_num)
  have h1 : Irrational (1 + Real.sqrt 5) := by
    simpa [add_comm] using hsqrt.rat_add 1
  have h2 : Irrational ((1 + Real.sqrt 5) * (1 / 2)) := by
    simpa [mul_comm] using h1.rat_mul (show (1 / 2 : ℚ) ≠ 0 by norm_num)
  have hφ : φ = (1 + Real.sqrt 5) * (1 / 2) := by
    unfold φ
    ring
  rw [hφ]
  exact h2

/-- φ³ is also irrational -/
theorem phi_cubed_irrational : Irrational φ_cubed := by
  -- φ³ = √5 + 2, and √5 is irrational.
  have hsqrt : Irrational (Real.sqrt 5) :=
    Nat.Prime.irrational_sqrt (show Nat.Prime 5 by norm_num)
  have hcube : φ_cubed = (2 : ℝ) + Real.sqrt 5 := by
    have hs := phi_squared_eq
    unfold φ_cubed
    calc φ ^ 3 = φ * φ ^ 2 := by ring
      _ = φ * (φ + 1) := by rw [hs]
      _ = φ ^ 2 + φ := by ring
      _ = (φ + 1) + φ := by rw [hs]
      _ = 2 * φ + 1 := by ring
      _ = (2 : ℝ) + Real.sqrt 5 := by unfold φ; ring
  have h : Irrational ((2 : ℝ) + Real.sqrt 5) := by
    convert hsqrt.rat_add (2 : ℚ)
  rw [hcube]
  exact h

-- ═══════════════════════════════════════════════════════════════
-- FIBONACCI CONNECTION
-- ═══════════════════════════════════════════════════════════════

/-- Fibonacci sequence -/
def fib : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | n + 2 => fib n + fib (n + 1)

lemma fib_eq_nat_fib : ∀ n, fib n = Nat.fib n
  | 0 => rfl
  | 1 => rfl
  | n + 2 => by
    simp [fib, Nat.fib_add_two, fib_eq_nat_fib n, fib_eq_nat_fib (n + 1)]

/-- Binet's formula connects Fibonacci to φ -/
theorem binet_formula : ∀ n : ℕ,
    (fib n : ℝ) = (φ^n - (1 - φ)^n) / Real.sqrt 5 := by
  intro n
  have hφ : φ = goldenRatio := by
    unfold φ goldenRatio
    rfl
  have hψ : (1 - φ) = goldenConj := by
    unfold φ goldenConj
    ring
  have hψ' : (1 - goldenRatio) = goldenConj := by
    rw [← hφ]
    exact hψ
  rw [fib_eq_nat_fib, hφ, hψ']
  exact Real.coe_fib_eq n

/-- Ratio of consecutive Fibonacci numbers approaches φ -/
theorem fib_ratio_limit :
    Filter.Tendsto (fun n => (fib (n + 1) : ℝ) / fib n)
                    Filter.atTop (nhds φ) := by
  -- Leave the limit for a later pass: the algebraic Binet identity is proved above.
  sorry

/-- Binet asymptotic form: the Fibonacci error is controlled by (1/φ)^n. -/
theorem binet_formula_asymptotic (n : ℕ) (hn : n > 0) :
    ∃ ε > 0, |((fib n : ℝ) - φ ^ n / Real.sqrt 5)| < ε * (1/φ) ^ n := by
  -- The exact Binet identity is proved above; the strict ε-bound is left open.
  sorry

end F0Derivation
