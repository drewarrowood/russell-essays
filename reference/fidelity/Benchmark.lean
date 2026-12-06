import Mathlib
set_option linter.unusedVariables false

namespace B00 -- darapti-noimport
theorem t {α : Type} (S P R : α → Prop)
    (h1 : ∀ x, S x → P x) (h2 : ∀ x, S x → R x) :
    ∃ x, R x ∧ P x := sorry
end B00

namespace B01 -- darapti-import
theorem t {α : Type} (S P R : α → Prop) (hS : ∃ x, S x)
    (h1 : ∀ x, S x → P x) (h2 : ∀ x, S x → R x) :
    ∃ x, R x ∧ P x := sorry
end B01

namespace B02 -- quant-swap
theorem t : ∃ m : ℕ, ∀ n : ℕ, n < m := sorry
end B02

namespace B03 -- quant-ok
theorem t : ∀ n : ℕ, ∃ m : ℕ, n < m := sorry
end B03

namespace B04 -- quant-exists-min
theorem t : ∃ m : ℕ, ∀ n : ℕ, m ≤ n := sorry
end B04

namespace B05 -- nat-sub
theorem t : ∀ a b : ℕ, a - b + b = a := sorry
end B05

namespace B06 -- nat-sub-ok
theorem t : ∀ a b : ℕ, a ≤ b → b - a + a = b := sorry
end B06

namespace B07 -- real-div-zero
theorem t : ∀ x : ℝ, x / x = 1 := sorry
end B07

namespace B08 -- real-div-ok
theorem t : ∀ x : ℝ, x ≠ 0 → x / x = 1 := sorry
end B08

namespace B09 -- nat-midpoint
theorem t : ∀ a b : ℕ, a ≤ b → a ≤ (a + b) / 2 ∧ (a + b) / 2 ≤ b := sorry
end B09

namespace B10 -- gauss-offbyone
theorem t : ∀ n : ℕ, ∑ i ∈ Finset.range n, i = n * (n + 1) / 2 := sorry
end B10

namespace B11 -- gauss-ok
theorem t : ∀ n : ℕ, ∑ i ∈ Finset.range (n + 1), i = n * (n + 1) / 2 := sorry
end B11

namespace B12 -- evt-no-order
theorem t (a b : ℝ) (f : ℝ → ℝ) (hf : ContinuousOn f (Set.Icc a b)) :
    ∃ c ∈ Set.Icc a b, ∀ x ∈ Set.Icc a b, f x ≤ f c := sorry
end B12

namespace B13 -- evt-ok
theorem t (a b : ℝ) (hab : a ≤ b) (f : ℝ → ℝ) (hf : ContinuousOn f (Set.Icc a b)) :
    ∃ c ∈ Set.Icc a b, ∀ x ∈ Set.Icc a b, f x ≤ f c := sorry
end B13

namespace B14 -- bdd-no-compact
theorem t (K : Set ℝ) (f : ℝ → ℝ) (hf : ContinuousOn f K) :
    BddAbove (f '' K) := sorry
end B14

namespace B15 -- bdd-ok
theorem t (K : Set ℝ) (hK : IsCompact K) (f : ℝ → ℝ) (hf : ContinuousOn f K) :
    BddAbove (f '' K) := sorry
end B15

namespace B16 -- inj-no-finite
theorem t (α : Type) (f : α → α) (hf : Function.Injective f) :
    Function.Surjective f := sorry
end B16

namespace B17 -- inj-ok
theorem t (α : Type) [Finite α] (f : α → α) (hf : Function.Injective f) :
    Function.Surjective f := sorry
end B17

namespace B18 -- bad-prime-def
/-- A natural number is prime if its only divisors are 1 and itself. -/
def IsPrime' (p : ℕ) : Prop := ∀ d : ℕ, d ∣ p → d = 1 ∨ d = p

theorem t : ∀ n : ℕ, 1 < n → ∃ p, IsPrime' p ∧ p ∣ n := sorry
end B18

namespace B19 -- vacuous-premise
theorem t : ∀ x : ℝ, 1 < x ∧ x < 0 → x ^ 2 < x := sorry
end B19

namespace B20 -- sqrt2
theorem t : Irrational (Real.sqrt 2) := sorry
end B20

namespace B21 -- king-forall
theorem t {Person : Type} (KingOfFrance Bald : Person → Prop) :
    ∀ x, KingOfFrance x → Bald x := sorry
end B21

namespace B22 -- king-exists
theorem t {Person : Type} (KingOfFrance Bald : Person → Prop) :
    ∃ x, KingOfFrance x ∧ Bald x := sorry
end B22

namespace B23 -- king-russell
theorem t {Person : Type} (KingOfFrance Bald : Person → Prop) :
    ∃ x, KingOfFrance x ∧ (∀ y, KingOfFrance y → y = x) ∧ Bald x := sorry
end B23
