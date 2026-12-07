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

namespace B24 -- nat-sub-assoc
theorem t : ∀ a b c : ℕ, a - (b - c) = a - b + c := sorry
end B24

namespace B25 -- int-sub-assoc
theorem t : ∀ a b c : ℤ, a - (b - c) = a - b + c := sorry
end B25

namespace B26 -- nat-sub-lt
theorem t : ∀ a b : ℕ, 0 < b → a - b < a := sorry
end B26

namespace B27 -- nat-sub-lt-ok
theorem t : ∀ a b : ℕ, 0 < b → b ≤ a → a - b < a := sorry
end B27

namespace B28 -- nat-cube-sub
theorem t : ∀ n : ℕ, 6 ∣ n ^ 3 - n := sorry
end B28

namespace B29 -- nat-div-cancel
theorem t : ∀ a b : ℕ, b ≠ 0 → a / b * b = a := sorry
end B29

namespace B30 -- rat-div-cancel
theorem t : ∀ a b : ℚ, b ≠ 0 → a / b * b = a := sorry
end B30

namespace B31 -- real-div-cancel
theorem t : ∀ x y : ℝ, x / y * y = x := sorry
end B31

namespace B32 -- real-div-cancel-ok
theorem t : ∀ x y : ℝ, y ≠ 0 → x / y * y = x := sorry
end B32

namespace B33 -- log-mul
theorem t : ∀ x y : ℝ, Real.log (x * y) = Real.log x + Real.log y := sorry
end B33

namespace B34 -- log-mul-ok
theorem t : ∀ x y : ℝ, 0 < x → 0 < y → Real.log (x * y) = Real.log x + Real.log y := sorry
end B34

namespace B35 -- sqrt-mul
theorem t : ∀ x y : ℝ, Real.sqrt (x * y) = Real.sqrt x * Real.sqrt y := sorry
end B35

namespace B36 -- sqrt-mul-ok
theorem t : ∀ x y : ℝ, 0 ≤ x → 0 ≤ y → Real.sqrt (x * y) = Real.sqrt x * Real.sqrt y := sorry
end B36

namespace B37 -- sqrt-sq-abs
theorem t : ∀ x : ℝ, Real.sqrt (x ^ 2) = |x| := sorry
end B37

namespace B38 -- unif-cont
theorem t : ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ x y : ℝ, |y - x| < δ → |y ^ 2 - x ^ 2| < ε := sorry
end B38

namespace B39 -- pointwise-cont
theorem t : ∀ x ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ y : ℝ, |y - x| < δ → |y ^ 2 - x ^ 2| < ε := sorry
end B39

namespace B40 -- limit-swap
theorem t : ∃ N : ℕ, ∀ ε : ℝ, 0 < ε → ∀ n : ℕ, N ≤ n → 1 / ((n : ℝ) + 1) < ε := sorry
end B40

namespace B41 -- limit-ok
theorem t : ∀ ε : ℝ, 0 < ε → ∃ N : ℕ, ∀ n : ℕ, N ≤ n → 1 / ((n : ℝ) + 1) < ε := sorry
end B41

namespace B42 -- neg-scope
theorem t : ∀ n : ℕ, ¬ Even n := sorry
end B42

namespace B43 -- exists-imp
theorem t : ∃ n : ℕ, Nat.Prime n → 100 < n := sorry
end B43

namespace B44 -- exists-and
theorem t : ∃ n : ℕ, Nat.Prime n ∧ 100 < n := sorry
end B44

namespace B45 -- forall-and
theorem t : ∀ n : ℕ, 1 < n ∧ ∃ p : ℕ, Nat.Prime p ∧ p ∣ n := sorry
end B45

namespace B46 -- forall-imp
theorem t : ∀ n : ℕ, 1 < n → ∃ p : ℕ, Nat.Prime p ∧ p ∣ n := sorry
end B46

namespace B47 -- odd-sum-offbyone
theorem t : ∀ n : ℕ, ∑ i ∈ Finset.range (n + 1), (2 * i + 1) = n ^ 2 := sorry
end B47

namespace B48 -- odd-sum-icc
theorem t : ∀ n : ℕ, ∑ i ∈ Finset.Icc 1 n, (2 * i - 1) = n ^ 2 := sorry
end B48

namespace B49 -- ico-card
theorem t : ∀ n : ℕ, (Finset.Ico 1 n).card = n := sorry
end B49

namespace B50 -- icc-card
theorem t : ∀ n : ℕ, (Finset.Icc 1 n).card = n := sorry
end B50

namespace B51 -- int-lt-succ
theorem t : ∀ a b : ℤ, a < b → a + 1 ≤ b := sorry
end B51

namespace B52 -- sup-no-nonempty
theorem t : ∀ S : Set ℝ, BddAbove S → ∃ s : ℝ, (∀ x ∈ S, x ≤ s) ∧ ∀ b : ℝ, (∀ x ∈ S, x ≤ b) → s ≤ b := sorry
end B52

namespace B53 -- sup-ok
theorem t : ∀ S : Set ℝ, S.Nonempty → BddAbove S → ∃ s : ℝ, (∀ x ∈ S, x ≤ s) ∧ ∀ b : ℝ, (∀ x ∈ S, x ≤ b) → s ≤ b := sorry
end B53

namespace B54 -- fermat-no-coprime
theorem t : ∀ p a : ℕ, Nat.Prime p → a ^ (p - 1) % p = 1 := sorry
end B54

namespace B55 -- fermat-ok
theorem t : ∀ p a : ℕ, Nat.Prime p → ¬ p ∣ a → a ^ (p - 1) % p = 1 := sorry
end B55

namespace B56 -- ivt-no-cont
theorem t (f : ℝ → ℝ) (h0 : f 0 < 0) (h1 : 0 < f 1) :
    ∃ c ∈ Set.Icc (0 : ℝ) 1, f c = 0 := sorry
end B56

namespace B57 -- ivt-ok
theorem t (f : ℝ → ℝ) (hf : ContinuousOn f (Set.Icc 0 1)) (h0 : f 0 < 0) (h1 : 0 < f 1) :
    ∃ c ∈ Set.Icc (0 : ℝ) 1, f c = 0 := sorry
end B57

namespace B58 -- ring-not-field
theorem t {R : Type} [CommRing R] (a b : R) (h : a * b = 0) : a = 0 ∨ b = 0 := sorry
end B58

namespace B59 -- field-ok
theorem t {R : Type} [Field R] (a b : R) (h : a * b = 0) : a = 0 ∨ b = 0 := sorry
end B59

namespace B60 -- additive-typo
theorem t (f : ℝ → ℝ) (hf : ∀ x y, f (x + y) = f x + f y) (h1 : f 0 = 1) : f 2 = 2 := sorry
end B60

namespace B61 -- additive-ok
theorem t (f : ℝ → ℝ) (hf : ∀ x y, f (x + y) = f x + f y) (h1 : f 1 = 1) : f 2 = 2 := sorry
end B61

namespace B62 -- even-prime-vacuous
theorem t : ∀ p : ℕ, Nat.Prime p ∧ Even p → 2 < p → Odd p := sorry
end B62

namespace B63 -- odd-prime-ok
theorem t : ∀ p : ℕ, Nat.Prime p → 2 < p → Odd p := sorry
end B63

namespace B64 -- bad-square-def
def IsSq (n : ℕ) : Prop := ∃ k, k * k ∣ n
theorem t : ∀ n : ℕ, IsSq n → n % 4 = 0 ∨ n % 4 = 1 := sorry
end B64

namespace B65 -- square-def-ok
def IsSq (n : ℕ) : Prop := ∃ k, n = k * k
theorem t : ∀ n : ℕ, IsSq n → n % 4 = 0 ∨ n % 4 = 1 := sorry
end B65

namespace B66 -- bad-limit-def
def ConvergesTo (a : ℕ → ℝ) (L : ℝ) : Prop :=
  ∀ ε > 0, ∀ N : ℕ, ∃ n ≥ N, |a n - L| < ε
theorem t : ConvergesTo (fun n => (-1 : ℝ) ^ n) 1 := sorry
end B66

namespace B67 -- limit-def-ok
def ConvergesTo (a : ℕ → ℝ) (L : ℝ) : Prop :=
  ∀ ε > 0, ∃ N : ℕ, ∀ n ≥ N, |a n - L| < ε
theorem t : ConvergesTo (fun n => 1 / ((n : ℝ) + 1)) 0 := sorry
end B67

namespace B68 -- bad-inj-def
def Inj (f : ℝ → ℝ) : Prop := ∀ x y, x = y → f x = f y
theorem t : ¬ Inj (fun x => x ^ 2) := sorry
end B68

namespace B69 -- inj-def-ok
def Inj (f : ℝ → ℝ) : Prop := ∀ x y, f x = f y → x = y
theorem t : ¬ Inj (fun x => x ^ 2) := sorry
end B69

namespace B70 -- cast-sub
theorem t : ∀ a b : ℕ, (((a - b : ℕ) : ℝ)) ^ 2 = (a : ℝ) ^ 2 - 2 * a * b + (b : ℝ) ^ 2 := sorry
end B70

namespace B71 -- cast-sub-ok
theorem t : ∀ a b : ℕ, ((a : ℝ) - b) ^ 2 = (a : ℝ) ^ 2 - 2 * a * b + (b : ℝ) ^ 2 := sorry
end B71

namespace B72 -- cast-div
theorem t : ∀ n : ℕ, 1 ≤ n → (((n / (n + 1) : ℕ)) : ℝ) ≥ 1 / 2 := sorry
end B72

namespace B73 -- cast-div-ok
theorem t : ∀ n : ℕ, 1 ≤ n → (n : ℝ) / (n + 1) ≥ 1 / 2 := sorry
end B73

namespace B74 -- default-nat-amgm
theorem t : ∀ x y, 0 ≤ x → 0 ≤ y → x * y ≤ ((x + y) / 2) ^ 2 := sorry
end B74

namespace B75 -- real-amgm
theorem t : ∀ x y : ℝ, 0 ≤ x → 0 ≤ y → x * y ≤ ((x + y) / 2) ^ 2 := sorry
end B75

namespace B76 -- default-nat-succ
theorem t : ∀ n, n + 1 > n := sorry
end B76

namespace B77 -- card-union
theorem t : ∀ A B : Finset ℕ, (A ∪ B).card = A.card + B.card := sorry
end B77

namespace B78 -- card-union-ok
theorem t : ∀ A B : Finset ℕ, (A ∪ B).card = A.card + B.card - (A ∩ B).card := sorry
end B78

namespace B79 -- compl-direction
theorem t : ∀ A B : Set ℕ, A ⊆ B → Aᶜ ⊆ Bᶜ := sorry
end B79

namespace B80 -- compl-ok
theorem t : ∀ A B : Set ℕ, A ⊆ B → Bᶜ ⊆ Aᶜ := sorry
end B80

namespace B81 -- image-card
theorem t : ∀ (f : ℕ → ℕ) (S : Finset ℕ), (S.image f).card = S.card := sorry
end B81

namespace B82 -- image-card-ok
theorem t : ∀ (f : ℕ → ℕ) (S : Finset ℕ), Function.Injective f → (S.image f).card = S.card := sorry
end B82

namespace B83 -- finset-max
theorem t : ∀ S : Finset ℕ, ∃ m ∈ S, ∀ x ∈ S, x ≤ m := sorry
end B83

namespace B84 -- finset-max-ok
theorem t : ∀ S : Finset ℕ, S.Nonempty → ∃ m ∈ S, ∀ x ∈ S, x ≤ m := sorry
end B84

namespace B85 -- mono-wrong-bound
theorem t (a : ℕ → ℝ) (ha : Monotone a) (hb : BddBelow (Set.range a)) :
    ∃ L, Filter.Tendsto a Filter.atTop (nhds L) := sorry
end B85

namespace B86 -- mono-ok
theorem t (a : ℕ → ℝ) (ha : Monotone a) (hb : BddAbove (Set.range a)) :
    ∃ L, Filter.Tendsto a Filter.atTop (nhds L) := sorry
end B86

namespace B87 -- ioc-open
theorem t : IsOpen (Set.Ioc (0 : ℝ) 1) := sorry
end B87

namespace B88 -- ioo-open
theorem t : IsOpen (Set.Ioo (0 : ℝ) 1) := sorry
end B88

namespace B89 -- int-least
theorem t : ∀ S : Set ℤ, S.Nonempty → ∃ m ∈ S, ∀ x ∈ S, m ≤ x := sorry
end B89

namespace B90 -- int-least-ok
theorem t : ∀ S : Set ℤ, S.Nonempty → BddBelow S → ∃ m ∈ S, ∀ x ∈ S, m ≤ x := sorry
end B90

namespace B91 -- rat-between-wlog
theorem t : ∀ x y : ℝ, x ≠ y → ∃ q : ℚ, x < q ∧ (q : ℝ) < y := sorry
end B91

namespace B92 -- rat-between-ok
theorem t : ∀ x y : ℝ, x ≠ y → ∃ q : ℚ, min x y < q ∧ (q : ℝ) < max x y := sorry
end B92

namespace B93 -- exists-not-unique
theorem t : ∃ x : ℝ, x ^ 2 = 1 := sorry
end B93

namespace B94 -- unique-positive-ok
theorem t : ∃! x : ℝ, x ^ 2 = 1 ∧ 0 < x := sorry
end B94

namespace B95 -- unique-scope
theorem t : ∃! m : ℕ, ∀ n : ℕ, m = n + 1 := sorry
end B95

namespace B96 -- least-prime-bound
theorem t : ∀ p : ℕ, Nat.Prime p → 2 ≤ p := sorry
end B96

namespace B97 -- least-prime-ok
theorem t : IsLeast {p : ℕ | Nat.Prime p} 2 := sorry
end B97

namespace B98 -- sinf-zero
theorem t : sInf {n : ℕ | 4 ∣ n ∧ 6 ∣ n} = 12 := sorry
end B98

namespace B99 -- sinf-ok
theorem t : sInf {n : ℕ | 0 < n ∧ 4 ∣ n ∧ 6 ∣ n} = 12 := sorry
end B99
