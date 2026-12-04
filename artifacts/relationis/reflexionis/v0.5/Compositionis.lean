import Mathlib
namespace QCAL.Relationis.Reflexionis.Compositionis

theorem contraction_inf_bound (e d q : ℝ) (hq : q < 1)
    (h : e ≤ d + q*e) : e ≤ d/(1-q) := by
  apply (le_div_iff₀ (sub_pos.mpr hq)).2
  linarith

theorem sum_seven (e : Fin 7 → ℝ) (B : ℝ)
    (h : ∀ j, e j ≤ B^2) : (∑ j, e j) ≤ 7*B^2 := by
  calc
    (∑ j, e j) ≤ ∑ j : Fin 7, B^2 := Finset.sum_le_sum (fun j _ => h j)
    _ = 7*B^2 := by simp

def rationalCertificate (d q N : ℚ) : Bool :=
  decide (0 ≤ d ∧ 0 ≤ q ∧ q < 1 ∧ 0 < N ∧
    7000000*d^2 ≤ (1-q)^2*N)

theorem scalar_fidelity (d q N E : ℝ) (hq : q < 1)
    (hN : 0 < N) (hc : 7000000*d^2 ≤ (1-q)^2*N)
    (he : E ≤ 7*(d/(1-q))^2) :
    (999999 : ℝ)/1000000 ≤ 1-E/N := by
  have hp : 0 < (1-q)^2 := sq_pos_of_pos (sub_pos.mpr hq)
  have hrewrite : 7*(d/(1-q))^2 = (7*d^2)/(1-q)^2 := by
    rw [div_pow, mul_div_assoc]
  rw [hrewrite] at he
  have hb : E*(1-q)^2 ≤ 7*d^2 := (le_div_iff₀ hp).mp he
  have hh : E ≤ N/1000000 := by
    apply (le_of_mul_le_mul_right _ hp)
    nlinarith [hb, hc]
  have hr : E/N ≤ (1 : ℝ)/1000000 := by
    apply (div_le_iff₀ hN).2
    linarith
  linarith

end QCAL.Relationis.Reflexionis.Compositionis
