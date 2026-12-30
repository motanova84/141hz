/-
Copyright (c) 2025 José Manuel Mota Burruezo.
-/

import Mathlib.Data.Real.Basic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace QC_LLM.Core

/-- Golden ratio φ = (1 + √5) / 2 -/
noncomputable def φ : ℝ := (1 + Real.sqrt 5) / 2

/-- φ cubed -/
noncomputable def φ_cubed : ℝ := φ ^ 3

/-- Golden ratio equation: φ² = φ + 1 -/
theorem phi_golden_equation : φ ^ 2 = φ + 1 := by
  unfold φ
  field_simp
  ring_nf
  rw [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)]
  ring

/-- φ is positive -/
theorem phi_pos : 0 < φ := by
  unfold φ
  apply div_pos
  · apply add_pos_of_pos_of_nonneg
    · norm_num
    · exact Real.sqrt_nonneg 5
  · norm_num

/-- Numerical bounds on φ -/
theorem phi_bounds : 1.618 < φ ∧ φ < 1.619 := by
  unfold φ
  constructor
  · have : (2.236:ℝ) < Real.sqrt 5 := by
      exact (Real.lt_sqrt (by norm_num)).2 (by norm_num)
    have hdiv : (1 + (2.236 : ℝ)) / 2 < (1 + Real.sqrt 5) / 2 := by gcongr
    have hrat : (1.618 : ℝ) = (1 + 2.236) / 2 := by norm_num
    have hlo : (1618 / 1000 : ℝ) = 1.618 := by norm_num
    have hdec : (2.236 : ℝ) = 2236 / 1000 := by norm_num
    linarith
  · have hs : Real.sqrt 5 < (2.237 : ℝ) :=
      (Real.sqrt_lt (by norm_num) (by norm_num)).2 (by norm_num)
    have hdiv : (1 + Real.sqrt 5) / 2 < (1 + (2.237 : ℝ)) / 2 := by gcongr
    have : (1 + (2.237 : ℝ)) / 2 < 1.619 := by norm_num
    exact lt_trans hdiv this

/-- φ³ bounds -/
theorem phi_cubed_bounds : 4.236 < φ_cubed ∧ φ_cubed < 4.237 := by
  have hcube : φ_cubed = 2 * φ + 1 := by
    have hs := phi_golden_equation
    unfold φ_cubed
    calc φ ^ 3 = φ * φ ^ 2 := by ring
      _ = φ * (φ + 1) := by rw [hs]
      _ = φ ^ 2 + φ := by ring
      _ = (φ + 1) + φ := by rw [hs]
      _ = 2 * φ + 1 := by ring
  have hlo : (161803 / 100000 : ℝ) < φ := by
    unfold φ
    have hs : (223606 / 100000 : ℝ) < Real.sqrt 5 :=
      (Real.lt_sqrt (by norm_num)).2 (by norm_num)
    linarith
  have hhi : φ < (161804 / 100000 : ℝ) := by
    unfold φ
    have hs : Real.sqrt 5 < (223607 / 100000 : ℝ) :=
      (Real.sqrt_lt (by norm_num) (by norm_num)).2 (by norm_num)
    linarith
  constructor
  · have : (4.236 : ℝ) = 4236 / 1000 := by norm_num
    rw [this, hcube]
    linarith
  · have : (4.237 : ℝ) = 4237 / 1000 := by norm_num
    rw [this, hcube]
    linarith

end QC_LLM.Core
