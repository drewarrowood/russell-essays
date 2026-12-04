import Mathlib

-- block 0 (lean)
namespace B0
example (p q r : Prop) (hqr : q → r) (hpq : p → q) (hp : p) : r := by
  apply hqr
  apply hpq
  exact hp
end B0

-- block 1 (lean)
namespace B1
example (a b c : ℕ) (hab : a ∣ b) (hbc : b ∣ c) : a ∣ c := by
  apply Nat.dvd_trans
  · exact hab
  · exact hbc
end B1

-- block 2 (lean)
namespace B2
example (n : ℕ) : ∃ m, n < m ∧ m % 2 = 0 := by
  refine ⟨2 * n + 2, ?_, ?_⟩
  · omega
  · omega
end B2

-- block 3 (lean)
namespace B3
example : ∃ n : ℕ, n * n = 49 := by
  use 7
end B3

-- block 4 (lean)
namespace B4
example (f : ℕ → ℕ) (h : ∀ x, f x = 2 * x) : f 3 = 6 := by
  specialize h 3
  rw [h]
end B4

-- block 5 (lean)
namespace B5
example (n : ℕ) (h2 : 2 ∣ n) (h3 : 3 ∣ n) : 6 ∣ n := by
  suffices h : 2 * 3 ∣ n by simpa using h
  exact Nat.Coprime.mul_dvd_of_dvd_of_dvd (by norm_num) h2 h3
end B5

-- block 6 (lean-sorry)
namespace B6
theorem plan (n : ℕ) : n < 2 ^ n := by
  have step : ∀ k, k < 2 ^ k → k + 1 < 2 ^ (k + 1) := by
    sorry
  induction n with
  | zero => norm_num
  | succ k ih => exact step k ih

#print axioms plan
end B6

-- block 7 (lean)
namespace B7
theorem sum_odds (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring

theorem euclid (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hne : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  set p := (n.factorial + 1).minFac with hp
  have hprime : p.Prime := Nat.minFac_prime hne
  refine ⟨p, ?_, hprime⟩
  by_contra hle
  have hle : p ≤ n := not_lt.mp hle
  have hdvd_fact : p ∣ n.factorial := Nat.dvd_factorial hprime.pos hle
  have hdvd_succ : p ∣ n.factorial + 1 := Nat.minFac_dvd _
  have : p ∣ 1 := (Nat.dvd_add_right hdvd_fact).mp hdvd_succ
  exact hprime.one_lt.ne' (Nat.dvd_one.mp this)

theorem not_and_iff (p q : Prop) : ¬(p ∧ q) ↔ (¬p ∨ ¬q) := by
  constructor
  · intro h
    by_cases hp : p
    · right; intro hq; exact h ⟨hp, hq⟩
    · left; exact hp
  · rintro (hnp | hnq) ⟨hp, hq⟩
    · exact hnp hp
    · exact hnq hq

theorem prime_97 : Nat.Prime 97 := by decide

theorem zero_add' (n : ℕ) : 0 + n = n := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.add_succ, ih]

#print axioms sum_odds
#print axioms euclid
#print axioms not_and_iff
#print axioms prime_97
#print axioms zero_add'
end B7

-- block 8 (lean)
namespace B8
theorem and_swap₁ (p q : Prop) : p ∧ q → q ∧ p :=
  fun ⟨hp, hq⟩ => ⟨hq, hp⟩

theorem and_swap₂ (p q : Prop) : p ∧ q → q ∧ p := by
  intro h
  simpa [and_comm] using h

#print axioms and_swap₁
#print axioms and_swap₂
end B8

-- block 9 (lean)
namespace B9
example (f : ℕ → ℕ) (h : ¬ ∀ n, ∃ m, n < m ∧ f m = 0) :
    ∃ n, ∀ m, n < m → f m ≠ 0 := by
  push Not at h
  exact h
end B9

-- block 10 (lean)
namespace B10
example (a b : ℕ) (h : a < b) : ¬ b ≤ a := by
  push Not
  exact h
end B10

-- block 11 (lean)
namespace B11
example (f : ℕ → ℕ) (h : ¬ ∀ n, f n ≤ 5) : ∃ n, 5 < f n := by
  push_neg at h
  exact h
end B11

-- block 12 (lean)
namespace B12
example (a b : ℕ) (h : a * b = 0) (ha : a ≠ 0) : b = 0 := by
  by_contra! hb
  exact absurd h (Nat.mul_ne_zero ha hb)
end B12

-- block 13 (lean)
namespace B13
example (x : ℕ) (h : x ^ 2 ≠ 0) : x ≠ 0 := by
  contrapose! h
  simp [h]
end B13

-- block 14 (lean-sorry)
namespace B14
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  sorry
end B14

-- block 15 (lean-sorry)
namespace B15
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  use (n.factorial + 1).minFac
  constructor
  · sorry
  · sorry
end B15

-- block 16 (lean-sorry)
namespace B16
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  use (n.factorial + 1).minFac
  constructor
  · by_contra! hle
    suffices h : (n.factorial + 1).minFac ∣ 1 by
      sorry
    sorry
  · apply Nat.minFac_prime
    sorry
end B16

-- block 17 (lean-sorry)
namespace B17
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hN : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  use (n.factorial + 1).minFac
  constructor
  · by_contra! hle
    suffices h : (n.factorial + 1).minFac ∣ 1 by
      exact hN (Nat.minFac_eq_one_iff.mp (Nat.dvd_one.mp h))
    apply (Nat.dvd_add_right (b := n.factorial) ?_).mp
    · sorry
    · sorry
  · exact Nat.minFac_prime hN
end B17

-- block 18 (lean)
namespace B18
theorem euclid_backwards (n : ℕ) : ∃ p, n < p ∧ p.Prime := by
  have hN : n.factorial + 1 ≠ 1 := by
    have := Nat.factorial_pos n
    omega
  use (n.factorial + 1).minFac
  constructor
  · by_contra! hle
    suffices h : (n.factorial + 1).minFac ∣ 1 by
      exact hN (Nat.minFac_eq_one_iff.mp (Nat.dvd_one.mp h))
    apply (Nat.dvd_add_right (b := n.factorial) ?_).mp
    · exact Nat.minFac_dvd _
    · apply Nat.dvd_factorial
      · exact Nat.minFac_pos _
      · exact hle
  · exact Nat.minFac_prime hN

#print axioms euclid_backwards
end B18

