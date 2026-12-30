/-
Copyright (c) 2025 José Manuel Mota Burruezo. All rights reserved.
-/

import F0Derivation.Basic
import Mathlib.Data.Real.GoldenRatio
import Mathlib.Data.Real.Irrational
import Mathlib.Analysis.SpecificLimits.Basic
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

lemma phi_eq_golden : φ = goldenRatio := by
  unfold φ goldenRatio
  rfl

lemma one_sub_phi_eq_conj : 1 - φ = goldenConj := by
  unfold φ goldenConj
  ring

lemma abs_goldenConj_lt_one : |goldenConj| < 1 := by
  have hneg : goldenConj < 0 := goldConj_neg
  have hlo : -1 < goldenConj := neg_one_lt_goldConj
  rw [abs_of_neg hneg]
  linarith

lemma tendsto_goldenConj_pow :
    Filter.Tendsto (fun n : ℕ => goldenConj ^ n) Filter.atTop (nhds 0) :=
  (tendsto_pow_atTop_nhds_0_iff).2 abs_goldenConj_lt_one

/-- Ratio of consecutive Fibonacci numbers approaches φ -/
theorem fib_ratio_limit :
    Filter.Tendsto (fun n => (fib (n + 1) : ℝ) / fib n)
                    Filter.atTop (nhds φ) := by
  have hφ := phi_eq_golden
  have hψ := one_sub_phi_eq_conj
  have hbinet : ∀ n, (fib n : ℝ) = (goldenRatio ^ n - goldenConj ^ n) / Real.sqrt 5 := by
    intro n
    rw [fib_eq_nat_fib]
    exact Real.coe_fib_eq n
  have hsqrt : Real.sqrt 5 ≠ 0 := by
    have : (0 : ℝ) < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
    exact this.ne'
  -- For n ≥ 1 the Binet denominator is positive, so the ratio is the quotient of the two Binet terms.
  have hratio : ∀ n ≥ 1,
      (fib (n + 1) : ℝ) / fib n =
        (goldenRatio ^ (n + 1) - goldenConj ^ (n + 1)) /
          (goldenRatio ^ n - goldenConj ^ n) := by
    intro n hn
    rw [hbinet (n + 1), hbinet n]
    exact div_div_div_cancel_right _ hsqrt
  have hquot :
      Filter.Tendsto
        (fun n : ℕ =>
          (goldenRatio ^ (n + 1) - goldenConj ^ (n + 1)) /
            (goldenRatio ^ n - goldenConj ^ n))
        Filter.atTop (nhds goldenRatio) := by
    have hnum :
        Filter.Tendsto
          (fun n : ℕ => goldenRatio - goldenConj * (goldenConj / goldenRatio) ^ n)
          Filter.atTop (nhds (goldenRatio - goldenConj * 0)) := by
      have hr : |goldenConj / goldenRatio| < 1 := by
        have hφpos : 0 < goldenRatio := gold_pos
        rw [abs_div, abs_of_pos hφpos]
        have : |goldenConj| < goldenRatio :=
          lt_trans abs_goldenConj_lt_one one_lt_gold
        exact (div_lt_one hφpos).2 this
      have hpow : Filter.Tendsto (fun n : ℕ => (goldenConj / goldenRatio) ^ n)
          Filter.atTop (nhds 0) :=
        (tendsto_pow_atTop_nhds_0_iff).2 hr
      exact tendsto_const_nhds.sub (tendsto_const_nhds.mul hpow)
    have hden :
        Filter.Tendsto
          (fun n : ℕ => (1 : ℝ) - (goldenConj / goldenRatio) ^ n)
          Filter.atTop (nhds (1 - 0)) := by
      have hr : |goldenConj / goldenRatio| < 1 := by
        have hφpos : 0 < goldenRatio := gold_pos
        rw [abs_div, abs_of_pos hφpos]
        have : |goldenConj| < goldenRatio :=
          lt_trans abs_goldenConj_lt_one one_lt_gold
        exact (div_lt_one hφpos).2 this
      have hpow : Filter.Tendsto (fun n : ℕ => (goldenConj / goldenRatio) ^ n)
          Filter.atTop (nhds 0) :=
        (tendsto_pow_atTop_nhds_0_iff).2 hr
      exact tendsto_const_nhds.sub hpow
    have hdiv := Filter.Tendsto.div hnum hden (by norm_num)
    have hsimp :
        (fun n : ℕ =>
          (goldenRatio - goldenConj * (goldenConj / goldenRatio) ^ n) /
            (1 - (goldenConj / goldenRatio) ^ n)) =ᶠ[Filter.atTop]
        (fun n : ℕ =>
          (goldenRatio ^ (n + 1) - goldenConj ^ (n + 1)) /
            (goldenRatio ^ n - goldenConj ^ n)) := by
      refine Filter.eventually_atTop.2 ⟨1, ?_⟩
      intro n hn
      have hφ0 : goldenRatio ≠ 0 := gold_ne_zero
      have hpow : goldenRatio ^ n ≠ 0 := pow_ne_zero _ hφ0
      have hden_ne : goldenRatio ^ n - goldenConj ^ n ≠ 0 := by
        have hfib : (Nat.fib n : ℝ) ≠ 0 := by
          have : 0 < Nat.fib n := Nat.fib_pos.mpr hn
          exact_mod_cast this.ne'
        have hb := Real.coe_fib_eq n
        intro hzero
        apply hfib
        rw [hb, hzero]
        simp
      have hsmall : (1 : ℝ) - (goldenConj / goldenRatio) ^ n ≠ 0 := by
        intro h
        apply hden_ne
        have : goldenConj ^ n = goldenRatio ^ n := by
          have hpow' : (goldenConj / goldenRatio) ^ n = 1 := by linarith
          rw [div_pow] at hpow'
          exact (div_eq_one_iff_eq hpow).1 hpow'
        linarith
      have hnum_eq :
          goldenRatio ^ (n + 1) - goldenConj ^ (n + 1) =
            goldenRatio ^ n * (goldenRatio - goldenConj * (goldenConj / goldenRatio) ^ n) := by
        rw [pow_succ, pow_succ, div_pow]
        field_simp [hφ0]
        ring
      have hden_eq :
          goldenRatio ^ n - goldenConj ^ n =
            goldenRatio ^ n * (1 - (goldenConj / goldenRatio) ^ n) := by
        rw [div_pow]
        field_simp [hφ0]
        ring
      change
        (goldenRatio - goldenConj * (goldenConj / goldenRatio) ^ n) /
            (1 - (goldenConj / goldenRatio) ^ n) =
          (goldenRatio ^ (n + 1) - goldenConj ^ (n + 1)) /
            (goldenRatio ^ n - goldenConj ^ n)
      apply (div_eq_div_iff hsmall hden_ne).2
      rw [hnum_eq, hden_eq]
      ring
    have htarget : (goldenRatio - goldenConj * 0) / (1 - 0) = goldenRatio := by ring
    have hlim := hdiv
    rw [htarget] at hlim
    exact hlim.congr' hsimp
  have heq :
      (fun n => (fib (n + 1) : ℝ) / fib n) =ᶠ[Filter.atTop]
        (fun n : ℕ =>
          (goldenRatio ^ (n + 1) - goldenConj ^ (n + 1)) /
            (goldenRatio ^ n - goldenConj ^ n)) := by
    refine Filter.eventually_atTop.2 ⟨1, ?_⟩
    intro n hn
    exact hratio n hn
  have : Filter.Tendsto (fun n => (fib (n + 1) : ℝ) / fib n)
      Filter.atTop (nhds goldenRatio) :=
    hquot.congr' heq.symm
  simpa [hφ] using this

/-- Binet asymptotic form: the Fibonacci error is controlled by (1/φ)^n. -/
theorem binet_formula_asymptotic (n : ℕ) (_hn : n > 0) :
    ∃ ε > 0, |((fib n : ℝ) - φ ^ n / Real.sqrt 5)| < ε * (1/φ) ^ n := by
  refine ⟨1, by norm_num, ?_⟩
  have hbinet := binet_formula n
  have hψ : 1 - φ = goldenConj := one_sub_phi_eq_conj
  have hφ : φ = goldenRatio := phi_eq_golden
  have hsqrt_pos : (0 : ℝ) < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
  have habs : |goldenConj| = 1 / φ := by
    have hneg : goldenConj < 0 := goldConj_neg
    rw [abs_of_neg hneg, hφ]
    have hinv : goldenRatio⁻¹ = -goldenConj := inv_gold
    rw [← hinv]
    ring
  have hdiff :
      (fib n : ℝ) - φ ^ n / Real.sqrt 5 = - goldenConj ^ n / Real.sqrt 5 := by
    rw [hbinet, hφ]
    have hconj : 1 - goldenRatio = goldenConj := by
      rw [← hφ]
      exact hψ
    rw [hconj]
    ring
  rw [hdiff, abs_div, abs_neg, abs_pow, habs, abs_of_pos hsqrt_pos]
  have hpos : (0 : ℝ) < (1 / φ) ^ n := by
    have : (0 : ℝ) < 1 / φ := by
      have : (0 : ℝ) < φ := by
        unfold φ
        positivity
      exact div_pos (by norm_num) this
    exact pow_pos this _
  have hsqrt_gt : (1 : ℝ) < Real.sqrt 5 := by
    have : (1 : ℝ) < 5 := by norm_num
    exact (Real.lt_sqrt (by norm_num)).2 (by norm_num)
  have : (1 / φ) ^ n / Real.sqrt 5 < (1 / φ) ^ n := by
    rw [div_lt_iff hsqrt_pos]
    nlinarith
  simpa using this

end F0Derivation
