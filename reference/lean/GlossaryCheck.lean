import Mathlib

namespace X0
-- first line of every file used for these lectures
-- import Mathlib
example : (2 : ℕ) + 2 = 4 := rfl
end X0

namespace X1
theorem two_two : 2 + 2 = 4 := rfl
end X1

namespace X2
example (p : Prop) (hp : p) : p := hp
end X2

namespace X3
def double (n : ℕ) : ℕ := n + n
example : double 3 = 6 := rfl
end X3

namespace X4
def isZero : ℕ → Bool
  | 0 => true
  | _ + 1 => false
example : isZero 0 = true := rfl
end X4

namespace X5
inductive Colour where
  | red | green
#check @Colour.rec
end X5

namespace X6
inductive Ev : ℕ → Prop
  | zero : Ev 0
  | add_two : ∀ n, Ev n → Ev (n + 2)
example : ¬ Ev 1 := by intro h; cases h
end X6

namespace X7
structure Pt where
  x : ℕ
  y : ℕ
example : (Pt.mk 1 2).y = 2 := rfl
end X7

namespace X8
structure A where
  a : ℕ
structure B extends A where
  b : ℕ
example (t : B) : t.a = t.toA.a := rfl
end X8

namespace X9
structure Pt where
  x : ℕ
  y : ℕ
def origin : Pt where
  x := 0
  y := 0
end X9

namespace X10
class inductive MyDec (p : Prop) where
  | no (h : ¬p) : MyDec p
  | yes (h : p) : MyDec p
instance : MyDec True := .yes trivial
end X10

namespace X11
namespace Foo
def one : ℕ := 1
end Foo
example : Foo.one = 1 := rfl
end X11

namespace X12
open Finset in
example : ∑ i ∈ range 3, i = 3 := by decide
end X12

namespace X13
universe u
def idd {α : Sort u} (a : α) : α := a
end X13

namespace X14
mutual
def ev : ℕ → Bool
  | 0 => true
  | n + 1 => od n
def od : ℕ → Bool
  | 0 => false
  | n + 1 => ev n
end
example : ev 4 = true := by decide
end X14

namespace X15
def g : ℕ → ℕ → ℕ
  | 0, b => b
  | a + 1, b => g (b % (a + 1)) (a + 1)
termination_by a => a
decreasing_by exact Nat.mod_lt _ (Nat.succ_pos _)
end X15

namespace X16
#check @Nat.rec
#check (2 : ℚ) / 3
end X16

namespace X17
theorem t3 (a b : ℕ) (h : a = b) : b = a := by rw [h]
#print t3
end X17

namespace X18
#eval (2 : ℕ) / 3
#eval ((3 : ℤ) - 5, (3 : ℕ) - 5)
end X18

namespace X19
#synth Div ℕ
#synth HDiv ℕ ℕ ℕ
end X19

namespace X20
set_option pp.all true in
#check 2 / 3
end X20

namespace X21
#check Prop
#check Type
#check Type 1
end X21

namespace X22
example : (∀ n : ℕ, n = n) = ((n : ℕ) → n = n) := rfl
end X22

namespace X23
#check (∀ p : Prop, p → p : Prop)
#check (∀ α : Type, α → α)
end X23

namespace X24
example (p : Prop) (a b : p) : a = b := rfl
end X24

namespace X25
-- allowed: eliminating Or into Prop
example (p q : Prop) (h : p ∨ q) : q ∨ p :=
  Or.elim h Or.inr Or.inl
end X25

namespace X26
example (α : Type) : Type 1 := ULift.{1} α
end X26

namespace X27
example {E : Type*} (x : E) : x = x := rfl
end X27

namespace X28
example : (true && false) = false := rfl
example : ((3 : ℕ) < 5) = True := by simp
end X28

namespace X29
#synth Decidable ((3 : ℕ) < 5)
example : (3 : ℕ) < 5 := by decide
end X29

namespace X30
example (p : Prop) (h : False) : p := h.elim
example (p : Prop) (hp : p) : ¬¬p := fun hn => hn hp
end X30

namespace X31
example (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
example : ∃ n : ℕ, n + 1 = 3 := ⟨2, rfl⟩
end X31

namespace X32
example : (7 : ℕ) - 9 = 0 := rfl
example : (7 : ℤ) - 9 = -2 := by decide
end X32

namespace X33
example (v : Fin 3) : v.val < 3 := v.isLt
end X33

namespace X34
example : [1, 2] ++ [3] = [1, 2, 3] := rfl
example : [1, 2, 3].reverse = [3, 2, 1] := rfl
end X34

namespace X35
example (e : Empty) : 0 = 1 := nomatch e
end X35

namespace X36
def Pos := {n : ℕ // 0 < n}
example : Pos := ⟨1, Nat.one_pos⟩
end X36

namespace X37
example : (⟨2, ⟨rfl⟩⟩ : Σ n : ℕ, PLift (n = 2)).1 = 2 := rfl
end X37

namespace X38
example (s t : Set ℕ) : s ∩ t ⊆ s := fun _ h => h.1
end X38

namespace X39
example : (Finset.range 4).card = 4 := by simp
example : Fintype.card (Fin 5) = 5 := by simp
end X39

namespace X40
example : (fun x : ℕ => x + 1) 2 = 3 := rfl
end X40

namespace X41
example : ∃ p, 3 < p ∧ p = 5 := ⟨5, by decide, rfl⟩
end X41

namespace X42
inductive T where | a | b
example : T := .a
end X42

namespace X43
example (p : ℕ) (hp : p.Prime) : 0 < p := hp.pos
end X43

namespace X44
example : ((2 : ℚ) / 3) ≠ 0 := by norm_num
end X44

namespace X45
example : (3 : ℝ) ^ 2 + 4 ^ 2 = 25 := by
  rw [show (3 : ℝ) ^ 2 = 9 by norm_num]
  norm_num
end X45

namespace X46
example : ∃ n : ℕ, n * n = 9 := ⟨3, by norm_num⟩
end X46

namespace X47
example : @List.length ℕ [1, 2] = 2 := rfl
end X47

namespace X48
example : Nat.rec (motive := fun _ => ℕ) 0 (fun _ ih => ih + 2) 3 = 6 := rfl
end X48

namespace X49
def neg : Bool → Bool := fun b => match b with
  | true => false
  | false => true
end X49

namespace X50
example : (![10, 20] : Fin 2 → ℕ) 1 = 20 := rfl
end X50

namespace X51
example : (!₂[3, 4] : EuclideanSpace ℝ (Fin 2)) 0 = 3 := by simp
end X51

namespace X52
example : (!(true && false)) = (!true || !false) := rfl
end X52

namespace X53
example : (3 : ℕ) ∣ 12 := ⟨4, rfl⟩
example : (17 : ℕ) / 5 = 3 ∧ 17 % 5 = 2 := by decide
end X53

namespace X54
open Finset in
example : ∑ i ∈ range 4, i = 6 := by decide
end X54

namespace X55
example (a b : ℕ) (h₁ : a = b) : b = a := h₁.symm
end X55

namespace X56
#check @Eq.refl
end X56

namespace X57
example : 2 + 2 = 4 := rfl
example (n : ℕ) : n + 0 = n := rfl
end X57

namespace X58
example (a b : Bool) : (!(a && b)) = (!a || !b) := by cases a <;> cases b <;> rfl
end X58

namespace X59
example (n : ℕ) : n + 0 = n := rfl
example (n : ℕ) : 0 + n = n := Nat.zero_add n
end X59

namespace X60
example (a b : ℕ) (P : ℕ → Prop) (h : a = b) (hp : P a) : P b :=
  Eq.mpr (congrArg (fun x => P x) h.symm) hp
end X60

namespace X61
example (a b : ℕ) (h : a = b) : a + 1 = b + 1 := congrArg (· + 1) h
end X61

namespace X62
example (a b : ℕ) (P : ℕ → Prop) (h : a = b) (hp : P a) : P b := h ▸ hp
end X62

namespace X63
example (a b c : ℕ) (h₁ : a = b) (h₂ : b = c) : c = a := (h₁.trans h₂).symm
end X63

namespace X64
example {α : Type} (a b : α) (h : ∀ P : α → Prop, P a → P b) : a = b :=
  h (fun x => a = x) rfl
end X64

namespace X65
theorem zero_add'' : ∀ n : ℕ, 0 + n = n :=
  fun n => Nat.rec (motive := fun n => 0 + n = n) rfl
    (fun k ih => by rw [Nat.add_succ, ih]) n
end X65

namespace X66
#check @Eq.rec
#check @Or.rec
end X66

namespace X67
theorem my_ind {P : ℕ → Prop} (h0 : P 0) (hs : ∀ n, P n → P (n + 1)) : ∀ n, P n :=
  fun n => Nat.rec h0 hs n
example (n : ℕ) : 0 + n = n := by
  induction n using my_ind with
  | h0 => rfl
  | hs k ih => omega
end X67

namespace X68
def g : ℕ → ℕ → ℕ
  | 0, b => b
  | a + 1, b => g (b % (a + 1)) (a + 1)
termination_by a => a
decreasing_by exact Nat.mod_lt _ (Nat.succ_pos _)
#check @g.induct
end X68

namespace X69
example (n : ℕ) (h : 2 ≤ n) : ∃ p, p.Prime ∧ p ∣ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    by_cases hp : n.Prime
    · exact ⟨n, hp, dvd_rfl⟩
    · obtain ⟨m, hm, h2, hlt⟩ := Nat.exists_dvd_of_not_prime2 h hp
      obtain ⟨p, hpp, hpm⟩ := ih m hlt h2
      exact ⟨p, hpp, hpm.trans hm⟩
end X69

namespace X70
#synth @Trans ℕ ℕ ℕ (· ≤ ·) (· < ·) (· < ·)
end X70

namespace X71
example : (2 : ℝ) = ((2 : ℕ) : ℝ) := by norm_num
end X71

namespace X72
example : 2 / 3 = 0 := rfl
end X72

namespace X73
example (x : ℝ) : x ^ 2 = x * x := sq x
end X73

namespace X74
def first {α : Type} (l : List α) (d : α) : α := l.headD d
example : first [5, 6] 0 = 5 := rfl
end X74

namespace X75
example {G : Type*} [AddCommGroup G] (a b : G) : a + b = b + a := add_comm a b
end X75

namespace X76
#check @Trans.trans
end X76

namespace X77
example (n : ℕ) (x : ℝ) : (n : ℝ) + x = x + n := add_comm _ _
end X77

namespace X78
example (n m : ℕ) (h : n = m) (v : Fin n) : v.val < m := by
  subst h
  exact v.isLt
end X78

namespace X79
theorem tt (a b c : ℕ) (h₁ : a = b) (h₂ : b = c) : a = c := by rw [h₁, h₂]
#print tt
end X79

namespace X80
example (p : ℕ) [hp : Fact p.Prime] : 2 ≤ p := hp.out.two_le
end X80

namespace X81
example (p q : Prop) (hq : q) : p → q := by
  intro _
  exact hq
end X81

namespace X82
example (p : Prop) (hp : p) : p := by exact hp
end X82

namespace X83
example (n : ℕ) : 0 < n.factorial + 1 := by
  have h := Nat.factorial_pos n
  omega
end X83

namespace X84
example (n : ℕ) : n + 1 + (n + 1) = 2 * (n + 1) := by
  set m := n + 1 with hm
  omega
end X84

namespace X85
example : ∃ n : ℕ, 1 < n ∧ n < 3 := by
  refine ⟨2, ?_, ?_⟩ <;> norm_num
end X85

namespace X86
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := by
  constructor
  · exact hp
  · exact hq
end X86

namespace X87
example (p q : Prop) (hq : q) : p ∨ q := by right; exact hq
end X87

namespace X88
example (p : Prop) : p ∨ ¬p := by
  by_cases h : p
  · exact Or.inl h
  · exact Or.inr h
end X88

namespace X89
example (n : ℕ) (h : ¬ n < 5) : 5 ≤ n := by
  by_contra h'
  omega
end X89

namespace X90
theorem bool_em (b : Bool) : b = true ∨ b = false := by
  cases b <;> simp
end X90

namespace X91
example (n m : ℕ) (h : n = m) (v : Fin n) : v.val < m := by
  subst h
  exact v.isLt
end X91

namespace X92
example (b : Bool) : (b && true) = b := by cases b <;> rfl
end X92

namespace X93
example (n : ℕ) (h : 2 ∣ n) : ∃ k, n = k + k := by
  obtain ⟨r, rfl⟩ := h
  exact ⟨r, by ring⟩
end X93

namespace X94
example (p q : Prop) : p ∧ q → q := by
  rintro ⟨_, hq⟩
  exact hq
end X94

namespace X95
example (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]
end X95

namespace X96
def revAux : List α → List α → List α
  | [], acc => acc
  | x :: xs, acc => revAux xs (x :: acc)
theorem revAux_good (l acc : List ℕ) : revAux l acc = l.reverse ++ acc := by
  induction l generalizing acc with
  | nil => simp [revAux]
  | cons x xs ih => simp [revAux, ih]
end X96

namespace X97
example (n : ℕ) : n < 2 ^ n := by
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    rcases n with _ | m
    · norm_num
    · have := ih m (by omega); rw [pow_succ]; omega
end X97

namespace X98
example (a b : ℕ) (h : a = b) (h₂ : a + 1 = 5) : b + 1 = 5 := by
  rw [h] at h₂
  exact h₂
end X98

namespace X99
example (a b : ℕ) (h : a = b) (f : ℕ → ℕ) : f (a + a) = f (b + a) := by
  nth_rewrite 1 [h]
  rfl
end X99

namespace X100
example : (fun x : ℕ => x + 0) = (fun x => x) := by simp
end X100

namespace X101
example (a : ℕ) : a + 0 + 0 = a := by simp only [Nat.add_zero]
end X101

namespace X102
example : (fun x : ℕ => x + 0) = (fun x => x) := by simp?
end X102

namespace X103
example (r : ℕ) (h : 0 ^ 2 = 2 * r ^ 2) : r = 0 := by
  simp at h
  exact h
end X103

namespace X104
example (n : ℕ) (h : 0 + n = 3) : n = 3 := by simpa using h
end X104

namespace X105
example (m n : ℕ) : ((m + n : ℕ) : ℤ) = m + n := by push_cast; rfl
end X105

namespace X106
example (a b c : ℕ) (h₁ : a = b) (h₂ : b ≤ c) (h₃ : c < 10) : a < 10 :=
  calc a = b := h₁
    _ ≤ c := h₂
    _ < 10 := h₃
end X106

namespace X107
example : Nat.Prime 97 := by decide
example : (2 : ZMod 97) ^ 96 = 1 := by decide +kernel
end X107

namespace X108
example (n : ℕ) (h : n % 4 = 3) : n % 2 = 1 := by omega
end X108

namespace X109
example (k : ℕ) : (k + 1) ^ 2 = k ^ 2 + 2 * k + 1 := by ring
end X109

namespace X110
example (a b : ℝ) (h₁ : a < b) (h₂ : b ≤ 3) : a < 3 := by linarith
end X110

namespace X111
example (x : ℝ) (h : 0 ≤ x) : 0 ≤ x ^ 3 + x := by nlinarith [sq_nonneg x]
end X111

namespace X112
example : (3 : ℝ) ^ 2 + 4 ^ 2 = 5 ^ 2 := by norm_num
example : Nat.Prime 1000003 := by norm_num
end X112

namespace X113
example (s t : Set ℕ) : s ∩ t ⊆ s := by aesop
end X113

namespace X114
example (a b : ℕ) : a + b = b + a := by exact?
end X114

namespace X115
example (p : Prop) : (p ∧ True) = p := propext ⟨And.left, fun h => ⟨h, trivial⟩⟩
end X115

namespace X116
#check @Quot.sound
example (f g : ℕ → ℕ) (h : ∀ x, f x = g x) : f = g := funext h
end X116

namespace X117
#check @Classical.choice
end X117

namespace X118
example (p : Prop) : p ∨ ¬p := Classical.em p
end X118

namespace X119
noncomputable example (p : Prop) : Decidable p := Classical.propDecidable p
end X119

namespace X120
theorem my_em (p : Prop) : p ∨ ¬p := Classical.em p
#print axioms my_em
end X120

namespace X121
theorem big : 2 ^ 20 % 7 = 4 := by native_decide
#print axioms big
end X121

namespace X122
example (a b c : ℕ) : a + b + c = a + (c + b) := by rw [Nat.add_comm c b, Nat.add_assoc]
example (n m : ℕ) : n + Nat.succ m = Nat.succ (n + m) := Nat.add_succ n m
end X122

namespace X123
example (f : ℕ → ℕ) (n : ℕ) : ∑ i ∈ Finset.range (n + 1), f i = ∑ i ∈ Finset.range n, f i + f n :=
  Finset.sum_range_succ f n
end X123

namespace X124
example (n : ℕ) : 0 < n.factorial := Nat.factorial_pos n
example : 3 ∣ Nat.factorial 5 := Nat.dvd_factorial (by norm_num) (by norm_num)
end X124

namespace X125
example : (Nat.minFac 91).Prime := Nat.minFac_prime (by norm_num)
example (n : ℕ) : n.minFac ∣ n := Nat.minFac_dvd n
end X125

namespace X126
example (k m n : ℕ) (h : k ∣ m) : k ∣ m + n ↔ k ∣ n := Nat.dvd_add_right h
example (n : ℕ) (h : n ∣ 1) : n = 1 := Nat.dvd_one.mp h
end X126

namespace X127
example (a b : ℕ) (h : ¬ a < b) : b ≤ a := not_lt.mp h
end X127

namespace X128
example : Nat.Prime 2 := Nat.prime_two
example (p : ℕ) (hp : p.Prime) : 1 < p := hp.one_lt
end X128

namespace X129
example (p : ℕ) (h : 2 ∣ p ^ 2) : 2 ∣ p := Nat.prime_two.dvd_of_dvd_pow h
end X129

namespace X130
example (p : ℕ) (hp : p.Prime) (h : 2 ∣ p) : 2 = p := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hp).mp h
example (p : ℕ) (hp : p.Prime) (h : 2 ∣ p) : 2 = 1 ∨ 2 = p := hp.eq_one_or_self_of_dvd 2 h
end X130

namespace X131
example (n : ℕ) : ∃ p, n ≤ p ∧ p.Prime := Nat.exists_infinite_primes n
end X131

namespace X132
example (a b : ℕ) (h : a ∣ b) (hb : 0 < b) : a ≤ b := Nat.le_of_dvd hb h
end X132

namespace X133
example (n : ℕ) (h : 2 ≤ n) (hp : ¬ n.Prime) : ∃ m, m ∣ n ∧ 2 ≤ m ∧ m < n :=
  Nat.exists_dvd_of_not_prime2 h hp
end X133

namespace X134
example (a b c : ℕ) (h₁ : a ∣ b) (h₂ : b ∣ c) : a ∣ c := h₁.trans h₂
example (n : ℕ) : n ∣ n := dvd_rfl
end X134

namespace X135
example : Irrational (Real.sqrt 2) := irrational_sqrt_two
example : Irrational (Real.sqrt 2) := by simpa using Nat.prime_two.irrational_sqrt
end X135

namespace X136
example (r : ℕ) : r = 0 ∨ 0 < r := Nat.eq_zero_or_pos r
end X136

namespace X137
example (n : ℕ) : n % 6 < 6 := Nat.mod_lt _ (by norm_num)
example (a b n : ℕ) : a * b % n = (a % n) * (b % n) % n := Nat.mul_mod a b n
end X137

namespace X138
example (k : ℕ) : 2 ∣ k * (k + 1) := (Nat.even_mul_succ_self k).two_dvd
end X138

namespace X139
example (a b n : ℤ) : (a - b) % n = (a % n - b % n) % n := Int.sub_emod a b n
end X139

namespace X140
example (a : ℤ) : a ^ 3 = a ^ 2 * a := pow_succ a 2
end X140

namespace X141
example (p : ℕ) [Fact p.Prime] (a : ZMod p) : a ^ p = a := ZMod.pow_card a
end X141

namespace X142
example : 2 / 3 = Nat.div 2 3 := rfl
example (a b : ℕ) : a / b * b ≤ a := Nat.div_mul_le_self a b
end X142

namespace X143
example (m n : ℕ) : Nat.gcd m n = Nat.gcd (n % m) m := Nat.gcd_rec m n
end X143

namespace X144
example (n : ℕ) : n < n + 1 := Nat.lt_succ_self n
end X144

namespace X145
example (a b : ℝ) : 0 ≤ (a - b) ^ 2 := sq_nonneg _
end X145

namespace X146
open scoped InnerProductSpace in
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x : E) : ⟪x, x⟫_ℝ = ‖x‖ ^ 2 :=
  real_inner_self_eq_norm_sq x
end X146

namespace X147
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x y : E) :
    ‖x + y‖ ^ 2 = ‖x‖ ^ 2 + 2 * inner ℝ x y + ‖y‖ ^ 2 := norm_add_sq_real x y
end X147

namespace X148
example {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] (x y : E) (h : inner ℝ x y = 0) :
    ‖x + y‖ * ‖x + y‖ = ‖x‖ * ‖x‖ + ‖y‖ * ‖y‖ := norm_add_sq_eq_norm_sq_add_norm_sq_real h
end X148

namespace X149
example (A B : EuclideanSpace ℝ (Fin 2)) : dist A B = dist B A := dist_comm A B
end X149

namespace X150
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) : ∠ A B C = ∠ C B A := angle_comm A B C
end X150

namespace X151
open EuclideanGeometry in
example (A B C : EuclideanSpace ℝ (Fin 2)) (h : ∠ A B C = Real.pi / 2) :
    dist A C * dist A C = dist A B * dist A B + dist C B * dist C B :=
  (dist_sq_eq_dist_sq_add_dist_sq_iff_angle_eq_pi_div_two A B C).mpr h
end X151

namespace X152
example : dist (!₂[3, 0] : EuclideanSpace ℝ (Fin 2)) !₂[0, 4] = 5 := by
  rw [EuclideanSpace.dist_eq]
  simp [Fin.sum_univ_two]
  rw [show (3 : ℝ) ^ 2 + 4 ^ 2 = 5 ^ 2 by norm_num]
  exact Real.sqrt_sq (by norm_num)
end X152

