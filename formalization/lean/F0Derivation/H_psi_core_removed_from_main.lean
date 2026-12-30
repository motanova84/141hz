/-
Copyright (c) 2025 José Manuel Mota Burruezo. All rights reserved.
José Manuel Mota Burruezo · QCAL · ICQ (Instituto Conciencia Cuántica)
-/

/-
Preserved verbatim from formalization/lean/F0Derivation/H_psi_core.lean (main).
These blocks are absent from the live file and from the concatenated blocks.
This file is not part of the Lake build.
-/

-- formalization/lean/F0Derivation/H_psi_core.lean lines 80-84
/-- Schwartz functions have rapid decay at ∞ -/
lemma tendsto_zero_of_schwartz_decay_at_infty (f g : SchwarzSpace) :
    Tendsto (fun x : ℝ => (f x : ℂ) * conj (g x)) atTop (𝓝 0) := by
  -- Schwartz functions decay faster than any polynomial at infinity
  sorry  -- This requires detailed measure theory bounds

-- formalization/lean/F0Derivation/H_psi_core.lean lines 214-218
/-- Linearity property: H_Ψ(c·f) = c·H_Ψ(f) -/
theorem H_psi_smul (c : ℂ) (f : SchwarzSpace) (x : ℝ) :
    H_psi_map (c • f) x = c * H_psi_map f x := by
  unfold H_psi_map H_psi_action
  sorry  -- Requires proving deriv (c • f) = c • deriv f

