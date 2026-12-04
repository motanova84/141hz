import Mathlib

namespace QCAL.Unitatis.ParticipationExtremal

def kappa (s : ℝ) : ℝ := (s - 1 / 7) / 7

theorem extremal_value : kappa (13 / 35) = 8 / 245 := by
  norm_num [kappa]

theorem extremal_upper (s : ℝ) (h : s ≤ 13 / 35) :
    kappa s ≤ 8 / 245 := by
  unfold kappa
  linarith

theorem far_region :
    (6 / 7 : ℝ)^2 + (53 / 70)^2 + (27 / 70)^2 < 52 / 35 := by
  norm_num

theorem near_region (d : ℝ) (hd : 0 ≤ d) (hu : d ≤ 1 / 10) :
    52 / 35 - 39 / 100 * d + 6 / 5 * d^2 ≤ 52 / 35 - 27 / 100 * d := by
  have h := mul_nonneg hd (sub_nonneg.mpr hu)
  nlinarith

theorem near_region_strict (d : ℝ) (hd : 0 < d) (hu : d ≤ 1 / 10) :
    52 / 35 - 39 / 100 * d + 6 / 5 * d^2 < 52 / 35 := by
  have h := near_region d (le_of_lt hd) hu
  linarith

def radiusBound (r : ℝ) : ℝ :=
  ((181 / 1000 * r^2 + 9 / 100 * r^3) /
    (7 - 283 / 200 * r - r^2 / 7))^2

theorem radius_018 : radiusBound (9 / 50) ≤ 1 / 1000000 := by
  norm_num [radiusBound]

theorem lower_energy_constants :
    (93965423 / 799995000 : ℝ) > 1 / 9 ∧
      (804522577 / 5676720000 : ℝ) > 7 / 50 := by
  norm_num

end QCAL.Unitatis.ParticipationExtremal
