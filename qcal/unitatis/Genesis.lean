import Mathlib

namespace QCAL.Unitatis.Genesis

theorem cycle_count : Nat.choose 7 2 - 6 = 15 := by decide
theorem binary_orbits : (2 : ℕ)^21 = 2^6 * 2^15 := by decide

def bracket {R : Type*} [Ring R] (x y : R) : R := x*y-y*x

theorem jacobi {R : Type*} [Ring R] (x y z : R) :
    bracket x (bracket y z) + bracket y (bracket z x) +
      bracket z (bracket x y) = 0 := by
  unfold bracket
  noncomm_ring

theorem triangle_gauge (a b c x y z : ℝ) :
    (a+y-x)+(b+z-y)+(c+x-z)=a+b+c := by ring

theorem defect_identity (I A : ℝ) :
    1-I*A = (1-I)+I*(1-A) := by ring

theorem metric_bounds (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (x+y)/7 ≤ x/7+y ∧ x/7+y ≤ x+y := by
  constructor <;> linarith

theorem common_kernel {V W Z : Type*}
    [AddCommGroup V] [AddCommGroup W] [AddCommGroup Z]
    (f : V →+ W) (g : V →+ Z) (v : V) :
    (f v, g v) = (0, 0) ↔ f v = 0 ∧ g v = 0 := by
  simp

end QCAL.Unitatis.Genesis
