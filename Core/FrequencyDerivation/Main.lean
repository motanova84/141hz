/-
Copyright (c) 2025 José Manuel Mota Burruezo.
-/

import Core.FrequencyDerivation.ZetaConnection
import Core.FrequencyDerivation.GoldenRatio

namespace QC_LLM.Core

/-- Fundamental coherence frequency in Hz -/
noncomputable def f₀ : ℝ := 141.7001

/-- Reference frequency (rational) -/
def f_ref : ℚ := 55100 / 550

/-- Reference as real -/
noncomputable def f_ref_real : ℝ := (f_ref : ℝ)

/-- √2 -/
noncomputable def sqrt2 : ℝ := Real.sqrt 2

/-- **MAIN THEOREM**: f₀ derivation -/
theorem fundamental_frequency_derivation :
    |f₀ - sqrt2 * f_ref_real| < 0.001 := by
  unfold f₀ sqrt2 f_ref_real f_ref
  
  have h_sqrt2_lower : (1.41421356:ℝ) < Real.sqrt 2 :=
    (Real.lt_sqrt (by norm_num)).2 (by norm_num)

  have h_sqrt2_upper : Real.sqrt 2 < (1.41421357:ℝ) :=
    (Real.sqrt_lt (by norm_num) (by norm_num)).2 (by norm_num)
  
  have h_product_lower : Real.sqrt 2 * (55100/550:ℝ) > 141.699 := by
    calc Real.sqrt 2 * (55100/550:ℝ)
        > (1.41421356:ℝ) * (100.181818:ℝ) := by
          exact mul_lt_mul_of_pos_right h_sqrt2_lower (by norm_num)
        _ > 141.699 := by norm_num
  
  have h_product_upper : Real.sqrt 2 * (55100/550:ℝ) < 141.701 := by
    calc Real.sqrt 2 * (55100/550:ℝ)
        < (1.41421357:ℝ) * (100.182:ℝ) := by
          exact mul_lt_mul_of_pos_right h_sqrt2_upper (by norm_num)
        _ < 141.701 := by norm_num
  
  rw [abs_sub_lt_iff]
  constructor <;> linarith

/-- Scale factor k connecting to ζ and φ -/
noncomputable def scale_factor : ℝ := 
  f_ref_real / (zeta_prime_half * φ_cubed)

theorem scale_factor_value : 16.19 < scale_factor ∧ scale_factor < 16.20 := by
  unfold scale_factor f_ref_real f_ref
  have hφ := phi_cubed_bounds
  have hφ1 : (4236 / 1000 : ℝ) < φ_cubed := by
    have : (4.236 : ℝ) = 4236 / 1000 := by norm_num
    linarith [hφ.1]
  have hφ2 : φ_cubed < (4237 / 1000 : ℝ) := by
    have : (4.237 : ℝ) = 4237 / 1000 := by norm_num
    linarith [hφ.2]
  have hz : (0 : ℝ) < zeta_prime_half := zeta_prime_half_pos
  have hden_lo : zeta_prime_half * (4236 / 1000 : ℝ) < zeta_prime_half * φ_cubed :=
    mul_lt_mul_of_pos_left hφ1 hz
  have hden_hi : zeta_prime_half * φ_cubed < zeta_prime_half * (4237 / 1000 : ℝ) :=
    mul_lt_mul_of_pos_left hφ2 hz
  have hden_pos : (0 : ℝ) < zeta_prime_half * φ_cubed :=
    mul_pos hz (lt_trans (by norm_num) hφ1)
  have hfpos : (0 : ℝ) < (55100 / 550 : ℝ) := by norm_num
  constructor
  · have h1 : (55100 / 550 : ℝ) / (zeta_prime_half * (4237 / 1000 : ℝ)) <
        (55100 / 550) / (zeta_prime_half * φ_cubed) :=
      div_lt_div_of_lt_left hfpos hden_pos hden_hi
    have h2 : (1619 / 100 : ℝ) < (55100 / 550 : ℝ) / (zeta_prime_half * (4237 / 1000 : ℝ)) := by
      unfold zeta_prime_half; norm_num
    have : (16.19 : ℝ) = 1619 / 100 := by norm_num
    rw [this]
    simpa [zeta_prime_half] using lt_trans h2 h1
  · have hdenlo_pos : (0 : ℝ) < zeta_prime_half * (4236 / 1000 : ℝ) := by
      unfold zeta_prime_half; norm_num
    have h1 : (55100 / 550 : ℝ) / (zeta_prime_half * φ_cubed) <
        (55100 / 550) / (zeta_prime_half * (4236 / 1000 : ℝ)) :=
      div_lt_div_of_lt_left hfpos hdenlo_pos hden_lo
    have h2 : (55100 / 550 : ℝ) / (zeta_prime_half * (4236 / 1000 : ℝ)) < (1620 / 100 : ℝ) := by
      unfold zeta_prime_half; norm_num
    have : (16.20 : ℝ) = 1620 / 100 := by norm_num
    rw [this]
    simpa [zeta_prime_half] using lt_trans h1 h2

/-- Alternative formulation via fundamental constants -/
theorem f0_via_fundamental_constants :
    ∃ k, 16.19 < k ∧ k < 16.20 ∧
    |f₀ - sqrt2 * k * zeta_prime_half * φ_cubed| < 0.01 := by
  use scale_factor
  constructor
  · exact scale_factor_value.1
  constructor
  · exact scale_factor_value.2
  · -- scale_factor * zeta * φ³ = f_ref, so the product is √2 * f_ref
    have hprod : scale_factor * zeta_prime_half * φ_cubed = f_ref_real := by
      unfold scale_factor
      have hz : zeta_prime_half ≠ 0 := (zeta_prime_half_pos).ne'
      have hφ : φ_cubed ≠ 0 := by
        have := phi_cubed_bounds.1
        exact (lt_trans (by norm_num) this).ne'
      field_simp [hz, hφ]
    have hrew : sqrt2 * scale_factor * zeta_prime_half * φ_cubed =
        sqrt2 * f_ref_real := by
      calc sqrt2 * scale_factor * zeta_prime_half * φ_cubed
          = sqrt2 * (scale_factor * zeta_prime_half * φ_cubed) := by ring
        _ = sqrt2 * f_ref_real := by rw [hprod]
    rw [hrew]
    exact fundamental_frequency_derivation

end QC_LLM.Core
