import Mathlib

namespace QCAL.Relationis.Vandermonde

-- Algebraic factorization entrywise, for arbitrary finite mode count.
theorem hankel_entry {m : ℕ} (a z : Fin m → ℂ) (k l : ℕ) :
    (∑ j, a j * z j ^ (k+l)) =
    ∑ j, z j ^ k * a j * z j ^ l := by
  apply Finset.sum_congr rfl
  intro j hj
  rw [pow_add]
  ring

-- A monic annihilator implies the recurrence for every exponential sum.
theorem annihilator_recurrence {m d : ℕ}
    (a z : Fin m → ℂ) (c : Fin d → ℂ) (n : ℕ)
    (h : ∀ j, z j ^ d + ∑ k, c k * z j ^ (k : ℕ) = 0) :
    ∑ j : Fin m, a j * z j ^ n *
      (z j ^ d + ∑ k, c k * z j ^ (k : ℕ)) = 0 := by
  apply Finset.sum_eq_zero
  intro j hj
  rw [h j, mul_zero]

-- Residual estimate, independently of matrix representation.
theorem amplitude_error (q d e : ℝ) (hq : q < 1)
    (he : e ≤ d + q*e) : e ≤ d/(1-q) := by
  apply (le_div_iff₀ (sub_pos.mpr hq)).2
  nlinarith

end QCAL.Relationis.Vandermonde
