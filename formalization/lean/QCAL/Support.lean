/-
Copyright (c) 2025 José Manuel Mota Burruezo. All rights reserved.
José Manuel Mota Burruezo · QCAL · ICQ (Instituto Conciencia Cuántica)

  QCAL/Support.lean

  Infraestructura auxiliar para cerrar enunciados de categoría C
  cuya prueba cabe en el núcleo de Lean 4.3 + Mathlib v4.3.0.

  No introduce axiomas. Cada lema es una demostración comprobable
  por el kernel.
-/

import Mathlib.LinearAlgebra.Matrix.Hermitian
import Mathlib.LinearAlgebra.Matrix.DotProduct
import Mathlib.Data.Complex.Order
import Mathlib.Analysis.Distribution.SchwartzSpace
import Mathlib.Tactic

open Matrix Filter Topology
open scoped ComplexConjugate ComplexOrder

namespace QCAL.Support

/-- Los autovalores de una matriz hermítica finita son reales.

    Si `Hᴴ = H` y `H v = μ v` con `v ≠ 0`, entonces
    `μ ‖v‖² = ⟨H v, v⟩` es real, luego `μ.im = 0`. -/
theorem hermitian_eigenvalue_im_zero
    {n : Type*} [Fintype n]
    (H : Matrix n n ℂ)
    (hH : Matrix.IsHermitian H)
    (μ : ℂ)
    (hμ : ∃ v : n → ℂ, v ≠ 0 ∧ H.mulVec v = μ • v) :
    μ.im = 0 := by
  rcases hμ with ⟨v, hv, heig⟩
  have hs : star v ⬝ᵥ v ≠ 0 := by
    intro h
    exact hv ((dotProduct_star_self_eq_zero (v := v)).1 h)
  have hleft : star v ⬝ᵥ H.mulVec v = μ * (star v ⬝ᵥ v) := by
    rw [heig, dotProduct_smul, smul_eq_mul]
  have hherm : star (star v ⬝ᵥ H.mulVec v) = star v ⬝ᵥ H.mulVec v := by
    have hstar : star (H.mulVec v) = vecMul (star v) H := by
      rw [star_mulVec, hH.eq]
    calc
      star (star v ⬝ᵥ H.mulVec v) = star (H.mulVec v) ⬝ᵥ v := by
        rw [star_dotProduct, star_star]
      _ = vecMul (star v) H ⬝ᵥ v := by rw [hstar]
      _ = star v ⬝ᵥ H.mulVec v := by rw [dotProduct_mulVec]
  have hμs : star (μ * (star v ⬝ᵥ v)) = μ * (star v ⬝ᵥ v) := by
    rw [← hleft, hherm]
  have hsstar : star (star v ⬝ᵥ v) = star v ⬝ᵥ v := by
    rw [← star_dotProduct_star, star_star]
  have hstarμ : star μ * (star v ⬝ᵥ v) = μ * (star v ⬝ᵥ v) := by
    have := hμs
    rw [StarMul.star_mul, hsstar] at this
    simpa [mul_comm] using this
  have hμeq : star μ = μ := by
    have hsub : (star μ - μ) * (star v ⬝ᵥ v) = 0 := by
      rw [sub_mul, hstarμ, sub_self]
    exact sub_eq_zero.mp ((mul_eq_zero.mp hsub).resolve_right hs)
  exact Complex.conj_eq_iff_im.mp hμeq

/-- El producto de dos funciones de Schwartz tiende a 0 en `+∞`. -/
theorem schwartz_mul_conj_tendsto_atTop (f g : SchwartzMap ℝ ℂ) :
    Filter.Tendsto (fun x : ℝ => (f x : ℂ) * conj (g x)) Filter.atTop (𝓝 0) := by
  obtain ⟨Cf, hCf, hf⟩ := f.decay 0 0
  obtain ⟨Cg, _, hg⟩ := g.decay 1 0
  simp only [norm_iteratedFDeriv_zero, pow_zero, one_mul] at hf
  simp only [norm_iteratedFDeriv_zero, pow_one] at hg
  have hbound : ∀ x : ℝ, 1 ≤ |x| → ‖(f x : ℂ) * conj (g x)‖ ≤ Cf * Cg / |x| := by
    intro x hx
    have hxpos : 0 < |x| := lt_of_lt_of_le (by norm_num) hx
    have hfx : ‖f x‖ ≤ Cf := hf x
    have hgx : ‖g x‖ ≤ Cg / |x| := by
      have hxg : |x| * ‖g x‖ ≤ Cg := by
        simpa [Real.norm_eq_abs] using hg x
      exact (le_div_iff hxpos).2 (by simpa [mul_comm] using hxg)
    calc
      ‖(f x : ℂ) * conj (g x)‖ = ‖f x‖ * ‖g x‖ := by simp
      _ ≤ Cf * (Cg / |x|) :=
        mul_le_mul hfx hgx (norm_nonneg _) (le_of_lt hCf)
      _ = Cf * Cg / |x| := by ring
  refine tendsto_zero_iff_norm_tendsto_zero.2 ?_
  have htop : Filter.Tendsto (fun x : ℝ => Cf * Cg / |x|) Filter.atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_abs_atTop_atTop
  refine squeeze_zero' (Filter.eventually_of_forall fun _ => norm_nonneg _) ?_ htop
  filter_upwards [Filter.eventually_ge_atTop (1 : ℝ)] with x hx
  exact hbound x (hx.trans (le_abs_self x))

end QCAL.Support
