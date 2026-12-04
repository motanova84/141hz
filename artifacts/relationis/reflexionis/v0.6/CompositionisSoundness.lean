import Compositionis
namespace QCAL.Relationis.Reflexionis.Compositionis
theorem rationalCertificate_sound (d q N : ℚ)
    (h : rationalCertificate d q N = true) :
    0 ≤ (d : ℝ) ∧ 0 ≤ (q : ℝ) ∧ (q : ℝ) < 1 ∧
    0 < (N : ℝ) ∧ 7000000*(d : ℝ)^2 ≤ (1-(q : ℝ))^2*(N : ℝ) := by
  have hq : 0 ≤ d ∧ 0 ≤ q ∧ q < 1 ∧ 0 < N ∧
      7000000*d^2 ≤ (1-q)^2*N := of_decide_eq_true h
  rcases hq with ⟨hd,hq0,hq1,hN,hc⟩
  refine ⟨?_,?_,?_,?_,?_⟩ <;> exact_mod_cast (by assumption)
theorem accepted_residual (d q N : ℚ) (E : ℝ)
    (h : rationalCertificate d q N = true)
    (he : E ≤ 7*((d : ℝ)/(1-(q : ℝ)))^2) :
    (999999 : ℝ)/1000000 ≤ 1-E/(N : ℝ) := by
  rcases rationalCertificate_sound d q N h with ⟨_,_,hq,hN,hc⟩
  exact scalar_fidelity _ _ _ _ hq hN hc he
end QCAL.Relationis.Reflexionis.Compositionis
