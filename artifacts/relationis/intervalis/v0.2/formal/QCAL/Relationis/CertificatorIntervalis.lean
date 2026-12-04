import Mathlib
namespace QCAL.Relationis.CertificatorIntervalis
structure ValidInterval where
  lo : ℝ
  hi : ℝ
  valid : lo ≤ hi
def ValidInterval.mem (I : ValidInterval) (x : ℝ) : Prop := I.lo ≤ x ∧ x ≤ I.hi
theorem hankel_margin (S E : ValidInterval) {s e : ℝ}
    (hs : S.mem s) (he : E.mem e) (h : 7 * E.hi < S.lo) : 7 * e < s := by
  have hs' := hs.1
  have he' := he.2
  linarith
theorem positive_sound (I : ValidInterval) {x : ℝ}
    (hx : I.mem x) (h : 0 < I.lo) : 0 < x := lt_of_lt_of_le h hx.1
theorem temporal_bound (b t : ℝ) (h : b ≤ t) (ht : t ≤ 1) :
    (1-t)^2 ≤ (1-b)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 2-b-t by linarith)]
end QCAL.Relationis.CertificatorIntervalis
