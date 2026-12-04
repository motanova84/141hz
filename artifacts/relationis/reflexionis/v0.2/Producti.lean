import Mathlib
namespace QCAL.Relationis.Producti

theorem product_bounds (a b c d x y : ℝ)
    (hx : a ≤ x ∧ x ≤ b) (hy : c ≤ y ∧ y ≤ d) :
    min (min (a*c) (a*d)) (min (b*c) (b*d)) ≤ x*y ∧
    x*y ≤ max (max (a*c) (a*d)) (max (b*c) (b*d)) := by
  rcases hx with ⟨ha,hb⟩
  rcases hy with ⟨hc,hd⟩
  have l₁ : min (min (a*c) (a*d)) (min (b*c) (b*d)) ≤ a*c := le_trans (min_le_left _ _) (min_le_left _ _)
  have l₂ : min (min (a*c) (a*d)) (min (b*c) (b*d)) ≤ a*d := le_trans (min_le_left _ _) (min_le_right _ _)
  have l₃ : min (min (a*c) (a*d)) (min (b*c) (b*d)) ≤ b*c := le_trans (min_le_right _ _) (min_le_left _ _)
  have l₄ : min (min (a*c) (a*d)) (min (b*c) (b*d)) ≤ b*d := le_trans (min_le_right _ _) (min_le_right _ _)
  have u₁ : a*c ≤ max (max (a*c) (a*d)) (max (b*c) (b*d)) := le_trans (le_max_left _ _) (le_max_left _ _)
  have u₂ : a*d ≤ max (max (a*c) (a*d)) (max (b*c) (b*d)) := le_trans (le_max_right _ _) (le_max_left _ _)
  have u₃ : b*c ≤ max (max (a*c) (a*d)) (max (b*c) (b*d)) := le_trans (le_max_left _ _) (le_max_right _ _)
  have u₄ : b*d ≤ max (max (a*c) (a*d)) (max (b*c) (b*d)) := le_trans (le_max_right _ _) (le_max_right _ _)
  constructor
  · by_cases hy0 : 0 ≤ y
    · by_cases ha0 : 0 ≤ a
      · exact le_trans l₁ (le_trans (mul_le_mul_of_nonneg_left hc ha0) (mul_le_mul_of_nonneg_right ha hy0))
      · exact le_trans l₂ (le_trans (mul_le_mul_of_nonpos_left hd (le_of_not_ge ha0)) (mul_le_mul_of_nonneg_right ha hy0))
    · by_cases hb0 : 0 ≤ b
      · exact le_trans l₃ (le_trans (mul_le_mul_of_nonneg_left hc hb0) (mul_le_mul_of_nonpos_right hb (le_of_not_ge hy0)))
      · exact le_trans l₄ (le_trans (mul_le_mul_of_nonpos_left hd (le_of_not_ge hb0)) (mul_le_mul_of_nonpos_right hb (le_of_not_ge hy0)))
  · by_cases hy0 : 0 ≤ y
    · by_cases hb0 : 0 ≤ b
      · exact le_trans (mul_le_mul_of_nonneg_right hb hy0) (le_trans (mul_le_mul_of_nonneg_left hd hb0) u₄)
      · exact le_trans (mul_le_mul_of_nonneg_right hb hy0) (le_trans (mul_le_mul_of_nonpos_left hc (le_of_not_ge hb0)) u₃)
    · by_cases ha0 : 0 ≤ a
      · exact le_trans (mul_le_mul_of_nonpos_right ha (le_of_not_ge hy0)) (le_trans (mul_le_mul_of_nonneg_left hd ha0) u₂)
      · exact le_trans (mul_le_mul_of_nonpos_right ha (le_of_not_ge hy0)) (le_trans (mul_le_mul_of_nonpos_left hc (le_of_not_ge ha0)) u₁)

end QCAL.Relationis.Producti
