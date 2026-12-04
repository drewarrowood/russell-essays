import Mathlib

namespace X0
example (p q r : Prop) (hqr : q → r) (hpq : p → q) (hp : p) : r := by
  apply hqr
  apply hpq
  exact hp

example (n : ℕ) (h2 : 2 ∣ n) (h3 : 3 ∣ n) : 6 ∣ n := by
  suffices h : 2 * 3 ∣ n by simpa using h
  exact Nat.Coprime.mul_dvd_of_dvd_of_dvd (by norm_num) h2 h3

example (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  obtain ⟨p, hp, hprime⟩ := Nat.exists_infinite_primes (n + 1)
  use p
  exact ⟨by omega, hprime⟩

example (a b : ℕ) (h : ∀ k, k * a = k * b) : a = b := by
  specialize h 1
  simpa using h
end X0

namespace X1
theorem plan (n : ℕ) : n < 2 ^ n := by
  have step : ∀ k, k < 2 ^ k → k + 1 < 2 ^ (k + 1) := by
    sorry
  induction n with
  | zero => norm_num
  | succ k ih => exact step k ih

#print axioms plan
-- 'plan' depends on axioms: [propext, sorryAx, Classical.choice, Quot.sound]

theorem zero_add' (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]

#print axioms zero_add'
-- 'zero_add'' does not depend on any axioms
end X1

namespace X2
example (f : ℕ → ℕ) (h : ¬ ∀ n, f n ≤ 5) : ∃ n, 5 < f n := by
  push Not at h
  exact h

example (a b : ℕ) (h : a * b = 0) (ha : a ≠ 0) : b = 0 := by
  by_contra! hb
  exact absurd h (Nat.mul_ne_zero ha hb)

example (x : ℕ) (h : x ^ 2 ≠ 0) : x ≠ 0 := by
  contrapose! h
  simp [h]
end X2

namespace X3
class HasDual (α : Type) where
  dual : α → α
  dual_dual : ∀ a, dual (dual a) = a

instance : HasDual Bool where
  dual := not
  dual_dual := by decide

example (b : Bool) : HasDual.dual (HasDual.dual b) = b := HasDual.dual_dual b

inductive Atom where
  | p | q | r
  deriving DecidableEq, Repr

example : Atom.p ≠ Atom.q := by decide
end X3

namespace X4
section
variable {R : Type*} [CommRing R] (a b : R)

theorem sq_add' : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2 := by ring

private theorem helper : a * b = b * a := mul_comm a b
end

#check @sq_add'
-- @sq_add' : ∀ {R : Type u_1} [inst : CommRing R] (a b : R), ...
end X4

namespace X5
open Finset in
example (n : ℕ) : ∑ i ∈ range n, (i + 1) = ∑ i ∈ range n, i + n := by
  rw [sum_add_distrib, sum_const, card_range, smul_eq_mul, mul_one]

open Finset in
example (s : Finset ℕ) (f g : ℕ → ℕ) (h : ∀ i ∈ s, f i ≤ g i) :
    ∑ i ∈ s, f i ≤ ∑ i ∈ s, g i :=
  sum_le_sum h

open Finset in
theorem gauss (n : ℕ) : 2 * ∑ i ∈ range (n + 1), i = n * (n + 1) := by
  induction n with
  | zero => simp
  | succ k ih => rw [sum_range_succ, mul_add, ih]; ring
end X5

namespace X6
example (a b : ℕ) (h : (a : ℤ) < b) : a < b := by exact_mod_cast h

example (m n : ℕ) (h : n ≤ m) : ((m - n : ℕ) : ℝ) = m - n := by
  rw [Nat.cast_sub h]

example (m n : ℕ) (h : n ≤ m) : ((m - n : ℕ) : ℤ) = m - n := by omega

example (a b : ℕ) (h : a + b = 10) : (a : ℝ) + b = 10 := by exact_mod_cast h
end X6

namespace X7
example (a b c : ℝ) (h : a ≤ b) (hc : 0 ≤ c) : a * c ≤ b * c := by gcongr

example (x : ℝ) : 0 < x ^ 2 + 1 := by positivity

example (a b : ℝ) (h0 : 0 ≤ a) (hab : a ≤ b) : a ^ 3 + 1 ≤ b ^ 3 + 1 := by gcongr
end X7

namespace X8
example : (fun x : ℕ => x + 0) = (fun x => x) := by
  funext x
  rfl

example (s t : Set ℕ) : s ∩ t = t ∩ s := by
  ext x
  constructor <;> rintro ⟨h1, h2⟩ <;> exact ⟨h2, h1⟩

example (f : ℕ → ℕ) (a b : ℕ) (h : a = b) : f a + 1 = f b + 1 := by
  congr
end X8

namespace X9
theorem six_dvd' (n : ℕ) : 6 ∣ n * (n + 1) * (n + 2) := by
  rw [Nat.dvd_iff_mod_eq_zero]
  have h : n % 6 < 6 := Nat.mod_lt _ (by norm_num)
  interval_cases hn : n % 6 <;> simp [Nat.mul_mod, Nat.add_mod, hn]

def clamp (n : ℕ) : ℕ := if n ≤ 10 then n else 10

example (n : ℕ) : clamp n ≤ 10 := by
  unfold clamp
  split_ifs with h
  · exact h
  · exact le_refl 10

example (i : Fin 3) : i.val < 3 := by fin_cases i <;> decide
end X9

namespace X10
open Filter Topology in
example : Tendsto (fun n : ℕ => (1 : ℝ) / (n + 1)) atTop (𝓝 0) :=
  tendsto_one_div_add_atTop_nhds_zero_nat

example : Continuous (fun x : ℝ => x ^ 2 + 3 * x) := by fun_prop

example : HasDerivAt (fun x : ℝ => x ^ 2) (2 * 3) 3 := by
  simpa using hasDerivAt_pow 2 (3 : ℝ)
end X10

namespace X11
def dbl (n : ℕ) : ℕ := 2 * n

@[simp] theorem dbl_succ (n : ℕ) : dbl (n + 1) = dbl n + 2 := by unfold dbl; ring

example (n : ℕ) : dbl (n + 2) = dbl n + 4 := by simp

example (p q : Prop) (hp : p) (h : p → q) : q := by simp_all

abbrev NatPair := ℕ × ℕ
example : NatPair := (1, 2)
end X11

namespace X12
noncomputable def bigPrime (n : ℕ) : ℕ := Classical.choose (Nat.exists_infinite_primes n)

theorem bigPrime_spec (n : ℕ) : n ≤ bigPrime n ∧ (bigPrime n).Prime :=
  Classical.choose_spec (Nat.exists_infinite_primes n)

example (h : ∀ n : ℕ, ∃ m, n < m) : ∃ f : ℕ → ℕ, ∀ n, n < f n := by
  choose f hf using h
  exact ⟨f, hf⟩
end X12

namespace X13
def parity : Setoid ℕ where
  r a b := a % 2 = b % 2
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h₁ h₂ => h₁.trans h₂⟩

def Parity := Quotient parity

def Parity.isEven : Parity → Bool :=
  Quotient.lift (fun n => n % 2 == 0) (fun a b (h : a % 2 = b % 2) => by simp [h])

example : (Quotient.mk parity 4 : Parity) = Quotient.mk parity 0 := Quotient.sound rfl
end X13

namespace X14
example : (fun x : ℕ => x + 0) = (fun x => x) := by
  conv =>
    lhs
    ext x
    rw [Nat.add_zero]

example (a b c : ℕ) : a * (b + c) = a * (c + b) := by
  conv_lhs => rw [Nat.add_comm b c]
end X14

namespace X15
example (a b c : ℕ) (f : ℕ → ℕ) (h₁ : a = b) (h₂ : b = c) : f a = f c := by grind

example (a b : ℕ) (h : a ≤ b) : a < b + 1 := by apply?
end X15

namespace X16
inductive MF where
  | atom : ℕ → MF
  | imp : MF → MF → MF
  | box : MF → MF

local prefix:max "□" => MF.box
local infixr:25 " ⟹ " => MF.imp

example : MF := □(.atom 0) ⟹ .atom 0

macro "triv_arith" : tactic => `(tactic| first | rfl | omega | norm_num)

example (n : ℕ) (h : n < 3) : n < 5 := by triv_arith
end X16

