import Mathlib

namespace QCAL.Relationis.Reflexionis

structure QInterval where
  lo : ℚ
  hi : ℚ
  deriving DecidableEq

def valid (a : QInterval) : Bool := decide (a.lo ≤ a.hi)
def Mem (a : QInterval) (x : ℝ) : Prop := (a.lo : ℝ) ≤ x ∧ x ≤ (a.hi : ℝ)
def add (a b : QInterval) : QInterval := ⟨a.lo+b.lo, a.hi+b.hi⟩
def neg (a : QInterval) : QInterval := ⟨-a.hi,-a.lo⟩
def sub (a b : QInterval) : QInterval := add a (neg b)
def separated (a b : QInterval) : Bool := decide (a.hi < b.lo ∨ b.hi < a.lo)

theorem valid_sound (a : QInterval) (h : valid a = true) : (a.lo : ℝ) ≤ (a.hi : ℝ) := by
  have hq : a.lo ≤ a.hi := of_decide_eq_true h
  exact_mod_cast hq

theorem add_sound (a b : QInterval) (x y : ℝ) (hx : Mem a x) (hy : Mem b y) : Mem (add a b) (x+y) := by
  rcases hx with ⟨hx₁,hx₂⟩
  rcases hy with ⟨hy₁,hy₂⟩
  simp only [Mem, add, Rat.cast_add]
  constructor <;> linarith

theorem neg_sound (a : QInterval) (x : ℝ) (hx : Mem a x) : Mem (neg a) (-x) := by
  rcases hx with ⟨h₁,h₂⟩
  simp only [Mem, neg, Rat.cast_neg]
  constructor <;> linarith

theorem sub_sound (a b : QInterval) (x y : ℝ) (hx : Mem a x) (hy : Mem b y) : Mem (sub a b) (x-y) := by
  simpa only [sub, sub_eq_add_neg] using add_sound a (neg b) x (-y) hx (neg_sound b y hy)

theorem separated_sound (a b : QInterval) (h : separated a b = true) (x : ℝ) (hx : Mem a x) (hy : Mem b x) : False := by
  have hq : a.hi < b.lo ∨ b.hi < a.lo := of_decide_eq_true h
  rcases hq with hq | hq
  · have hr : (a.hi : ℝ) < (b.lo : ℝ) := by exact_mod_cast hq
    exact (not_lt_of_ge (le_trans hy.1 hx.2)) hr
  · have hr : (b.hi : ℝ) < (a.lo : ℝ) := by exact_mod_cast hq
    exact (not_lt_of_ge (le_trans hx.1 hy.2)) hr

end QCAL.Relationis.Reflexionis
