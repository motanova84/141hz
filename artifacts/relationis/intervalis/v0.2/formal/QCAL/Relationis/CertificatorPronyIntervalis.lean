import QCAL.Relationis.CertificatorIntervalis
namespace QCAL.Relationis.CertificatorPronyIntervalis
open QCAL.Relationis.CertificatorIntervalis
structure ComplexBox where
  re : ValidInterval
  im : ValidInterval
def ComplexBox.mem (B : ComplexBox) (z : ℂ) : Prop := B.re.mem z.re ∧ B.im.mem z.im
theorem separated (A B : ComplexBox) {z w : ℂ}
    (hz : A.mem z) (hw : B.mem w)
    (h : A.re.hi < B.re.lo ∨ B.re.hi < A.re.lo ∨ A.im.hi < B.im.lo ∨ B.im.hi < A.im.lo) :
    z ≠ w := by
  intro he
  subst w
  rcases h with h | h | h | h
  · exact (not_lt_of_ge (le_trans hw.1.1 hz.1.2)) h
  · exact (not_lt_of_ge (le_trans hz.1.1 hw.1.2)) h
  · exact (not_lt_of_ge (le_trans hw.2.1 hz.2.2)) h
  · exact (not_lt_of_ge (le_trans hz.2.1 hw.2.2)) h
theorem residual_bound (q d e : ℝ) (hq : q < 1)
    (h : e ≤ d + q*e) : e ≤ d/(1-q) := by
  apply (le_div_iff₀ (sub_pos.mpr hq)).2
  linarith
end QCAL.Relationis.CertificatorPronyIntervalis
