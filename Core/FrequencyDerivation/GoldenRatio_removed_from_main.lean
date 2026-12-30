/-
Copyright (c) 2025 José Manuel Mota Burruezo. All rights reserved.
José Manuel Mota Burruezo · QCAL · ICQ (Instituto Conciencia Cuántica)
-/

/-
Preserved verbatim from Core/FrequencyDerivation/GoldenRatio.lean (main).
These blocks are absent from the live file and from the concatenated blocks.
This file is not part of the Lake build.
-/

-- Core/FrequencyDerivation/GoldenRatio.lean lines 16-23
/-- Golden ratio equation: φ² = φ + 1 -/
theorem phi_golden_equation : φ ^ 2 = φ + 1 := by
  unfold φ
  field_simp
  ring_nf
  rw [pow_two (Real.sqrt 5)]
  rw [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)]
  ring

-- Core/FrequencyDerivation/GoldenRatio.lean lines 34-47
/-- Numerical bounds on φ -/
theorem phi_bounds : 1.618 < φ ∧ φ < 1.619 := by
  unfold φ
  constructor
  · have : (2.236:ℝ) < Real.sqrt 5 := by
      rw [Real.sqrt_lt']
      constructor <;> norm_num
      norm_num
    linarith
  · have : Real.sqrt 5 < (2.237:ℝ) := by
      rw [Real.sqrt_lt']
      constructor <;> norm_num
      norm_num
    linarith

-- Core/FrequencyDerivation/GoldenRatio.lean lines 49-62
/-- φ³ bounds -/
theorem phi_cubed_bounds : 4.236 < φ_cubed ∧ φ_cubed < 4.237 := by
  unfold φ_cubed
  have h := phi_bounds
  constructor
  · calc φ^3 > (1.618:ℝ)^3 := by
      apply pow_lt_pow_left h.1
      · linarith [phi_pos]
      · norm_num
    _ > 4.236 := by norm_num
  · calc φ^3 < (1.619:ℝ)^3 := by
      apply pow_lt_pow_left h.2 phi_pos
      norm_num
    _ < 4.237 := by norm_num

