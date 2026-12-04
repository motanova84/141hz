import Mathlib

namespace QCAL.Relationis.PunctiFixi

-- Candidate lemmas: not yet compiled.
theorem fixed_unique {X : Type*} [MetricSpace X]
    (T : X → X) (q : ℝ) (hq : q < 1)
    (hT : ∀ x y, dist (T x) (T y) ≤ q * dist x y)
    (x y : X) (hx : T x = x) (hy : T y = y) : x = y := by
  have h := hT x y
  rw [hx, hy] at h
  have hn := dist_nonneg (x := x) (y := y)
  have hz : dist x y = 0 := by
    by_contra hne
    have hp : 0 < dist x y := lt_of_le_of_ne hn (Ne.symm hne)
    nlinarith [mul_pos (sub_pos.mpr hq) hp]
  exact dist_eq_zero.mp hz

theorem fixed_iff_root (p : ℂ → ℂ) (R z : ℂ) (hR : R ≠ 0) :
    z - R * p z = z ↔ p z = 0 := by
  constructor
  · intro h
    have hm : R * p z = 0 := by linear_combination -h
    exact (mul_eq_zero.mp hm).resolve_left hR
  · intro h
    simp [h]

theorem residual_bound (q d e : ℝ) (hq : q < 1)
    (h : e ≤ d + q * e) : e ≤ d / (1-q) := by
  apply (le_div_iff₀ (sub_pos.mpr hq)).2
  nlinarith

end QCAL.Relationis.PunctiFixi
