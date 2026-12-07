import Mathlib
/-! Exposures for the 37 unfaithful items added on 6 Dec 2026, and a second look at nat-midpoint.
    Every proof is complete (no sorry); `check.py` verifies this and the axioms used.
    Kinds: refutation = the Lean statement is false; vacuity = its hypotheses are contradictory;
    triviality = it is provable for a reason unrelated to the claim; relative countermodel = the same
    formal shape holds where the claim's reading fails. Russell likeness, 6 Dec 2026. -/
set_option linter.unusedVariables false

-- nat-midpoint (original item, unchanged). No refutation exists: the ℕ statement is TRUE
-- (Exposures.lean proves it). What can be shown is that ℕ's "(a + b) / 2" is not the midpoint,
-- and that a consequence of the real claim (strictly between when a < b) fails for it.
-- This is an illustration and a shadow countermodel, not a refutation of the item.
theorem x_nat_midpoint_not_mid : ((0 + 1) / 2 : ℕ) = 0 ∧ ((0 + 1) / 2 : ℝ) = 1 / 2 := by norm_num
theorem x_nat_midpoint_shadow :
    (∀ a b : ℝ, a < b → a < (a + b) / 2) ∧ ¬ (∀ a b : ℕ, a < b → a < (a + b) / 2) :=
  ⟨fun a b h => by linarith, fun h => absurd (h 0 1 (by decide)) (by decide)⟩

theorem x_nat_sub_assoc : ¬ ∀ a b c : ℕ, a - (b - c) = a - b + c :=
  fun h => absurd (h 0 0 1) (by decide)

theorem x_nat_sub_lt : ¬ ∀ a b : ℕ, 0 < b → a - b < a :=
  fun h => absurd (h 0 1 (by decide)) (by decide)

theorem x_nat_div_cancel : ¬ ∀ a b : ℕ, b ≠ 0 → a / b * b = a :=
  fun h => absurd (h 1 2 (by decide)) (by decide)

theorem x_real_div_cancel : ¬ ∀ x y : ℝ, x / y * y = x := by
  intro h; have := h 1 0; simp at this

theorem x_log_mul : ¬ ∀ x y : ℝ, Real.log (x * y) = Real.log x + Real.log y := by
  intro h
  have h2 := h 0 2
  rw [zero_mul, Real.log_zero, zero_add] at h2
  have : 0 < Real.log 2 := Real.log_pos (by norm_num)
  linarith

theorem x_sqrt_mul : ¬ ∀ x y : ℝ, Real.sqrt (x * y) = Real.sqrt x * Real.sqrt y := by
  intro h
  have := h (-1) (-1)
  rw [Real.sqrt_eq_zero_of_nonpos (by norm_num : (-1 : ℝ) ≤ 0)] at this
  norm_num at this

theorem x_unif_cont : ¬ ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
    ∀ x y : ℝ, |y - x| < δ → |y ^ 2 - x ^ 2| < ε := by
  intro h
  obtain ⟨δ, hδ, H⟩ := h 1 one_pos
  have key := H (1 / δ) (1 / δ + δ / 2) (by rw [abs_lt]; constructor <;> linarith)
  have e : (1 / δ + δ / 2) ^ 2 - (1 / δ) ^ 2 = 1 + δ ^ 2 / 4 := by field_simp; ring
  rw [e, abs_of_pos (by positivity)] at key
  nlinarith [sq_nonneg δ]

theorem x_limit_swap : ¬ ∃ N : ℕ, ∀ ε : ℝ, 0 < ε → ∀ n : ℕ, N ≤ n → 1 / ((n : ℝ) + 1) < ε := by
  rintro ⟨N, H⟩
  exact lt_irrefl _ (H (1 / ((N : ℝ) + 1)) (by positivity) N le_rfl)

theorem x_neg_scope : ¬ ∀ n : ℕ, ¬ Even n := fun h => h 0 ⟨0, rfl⟩

-- exists-imp: provable with a non-prime witness; the same shape "proves" a prime below 0.
theorem x_exists_imp : ∃ n : ℕ, Nat.Prime n → 100 < n := ⟨0, fun h => absurd h Nat.not_prime_zero⟩
theorem x_exists_imp_absurd : ∃ n : ℕ, Nat.Prime n → n < 0 := ⟨0, fun h => absurd h Nat.not_prime_zero⟩

theorem x_forall_and : ¬ ∀ n : ℕ, 1 < n ∧ ∃ p : ℕ, Nat.Prime p ∧ p ∣ n :=
  fun h => absurd (h 0).1 (by decide)

theorem x_odd_sum_offbyone : ¬ ∀ n : ℕ, ∑ i ∈ Finset.range (n + 1), (2 * i + 1) = n ^ 2 :=
  fun h => absurd (h 0) (by decide)

theorem x_ico_card : ¬ ∀ n : ℕ, (Finset.Ico 1 n).card = n :=
  fun h => absurd (h 1) (by simp)

theorem x_sup_no_nonempty : ¬ ∀ S : Set ℝ, BddAbove S →
    ∃ s : ℝ, (∀ x ∈ S, x ≤ s) ∧ ∀ b : ℝ, (∀ x ∈ S, x ≤ b) → s ≤ b := by
  intro h
  obtain ⟨s, -, hs⟩ := h ∅ (by simp)
  have := hs (s - 1) (by simp)
  linarith

theorem x_fermat_no_coprime : ¬ ∀ p a : ℕ, Nat.Prime p → a ^ (p - 1) % p = 1 :=
  fun h => absurd (h 2 0 Nat.prime_two) (by decide)

theorem x_ivt_no_cont : ¬ ∀ f : ℝ → ℝ, f 0 < 0 → 0 < f 1 → ∃ c ∈ Set.Icc (0 : ℝ) 1, f c = 0 := by
  intro h
  obtain ⟨c, -, hc⟩ := h (fun x => if x < 1 / 2 then -1 else 1) (by norm_num) (by norm_num)
  split_ifs at hc <;> norm_num at hc

theorem x_ring_not_field : ¬ ∀ {R : Type} [CommRing R] (a b : R), a * b = 0 → a = 0 ∨ b = 0 := by
  intro h
  rcases h (R := ZMod 4) 2 2 (by decide) with h | h <;> exact absurd h (by decide)

-- additive-typo: the hypotheses are contradictory.
theorem x_additive_typo (f : ℝ → ℝ) (hf : ∀ x y, f (x + y) = f x + f y) (h1 : f 0 = 1) : False := by
  have := hf 0 0
  rw [add_zero, h1] at this
  norm_num at this

-- even-prime-vacuous: the hypotheses are contradictory.
theorem x_even_prime_vacuous : ∀ p : ℕ, Nat.Prime p ∧ Even p → 2 < p → False := by
  rintro p ⟨hp, he⟩ h2
  have := (Nat.Prime.even_iff hp).mp he
  omega

namespace BadSq
def IsSq (n : ℕ) : Prop := ∃ k, k * k ∣ n
theorem x_bad_square_def : ¬ ∀ n : ℕ, IsSq n → n % 4 = 0 ∨ n % 4 = 1 :=
  fun h => absurd (h 2 ⟨1, by norm_num⟩) (by decide)
end BadSq

namespace BadLim
def ConvergesTo (a : ℕ → ℝ) (L : ℝ) : Prop := ∀ ε > 0, ∀ N : ℕ, ∃ n ≥ N, |a n - L| < ε
-- The Lean statement is provable ...
theorem x_bad_limit_def : ConvergesTo (fun n => (-1 : ℝ) ^ n) 1 := by
  intro ε hε N
  refine ⟨2 * N, by omega, ?_⟩
  simp [pow_mul, hε]
-- ... while the English claim, under the usual definition, is false.
theorem x_bad_limit_claim_false :
    ¬ ∀ ε > (0 : ℝ), ∃ N : ℕ, ∀ n ≥ N, |(-1 : ℝ) ^ n - 1| < ε := by
  intro h
  obtain ⟨N, hN⟩ := h 1 one_pos
  have := hN (2 * N + 1) (by omega)
  rw [pow_succ, pow_mul] at this
  norm_num at this
end BadLim

namespace BadInj
def Inj (f : ℝ → ℝ) : Prop := ∀ x y, x = y → f x = f y
theorem x_bad_inj_def : ¬ ¬ Inj (fun x => x ^ 2) := fun h => h (fun x y hxy => by rw [hxy])
end BadInj

theorem x_cast_sub : ¬ ∀ a b : ℕ, (((a - b : ℕ) : ℝ)) ^ 2 = (a : ℝ) ^ 2 - 2 * a * b + (b : ℝ) ^ 2 := by
  intro h; have := h 0 1; norm_num at this

theorem x_cast_div : ¬ ∀ n : ℕ, 1 ≤ n → (((n / (n + 1) : ℕ)) : ℝ) ≥ 1 / 2 := by
  intro h; have := h 1 le_rfl; norm_num at this

-- default-nat-amgm: the untyped statement is literally the ℕ statement, and that is false.
theorem x_default_nat_is_nat : (∀ x y, 0 ≤ x → 0 ≤ y → x * y ≤ ((x + y) / 2) ^ 2) ↔
    (∀ x y : ℕ, 0 ≤ x → 0 ≤ y → x * y ≤ ((x + y) / 2) ^ 2) := Iff.rfl
theorem x_default_nat_amgm : ¬ ∀ x y, 0 ≤ x → 0 ≤ y → x * y ≤ ((x + y) / 2) ^ 2 :=
  fun h => absurd (h 1 2 (by decide) (by decide)) (by decide)

theorem x_card_union : ¬ ∀ A B : Finset ℕ, (A ∪ B).card = A.card + B.card :=
  fun h => absurd (h {0} {0}) (by decide)

theorem x_compl_direction : ¬ ∀ A B : Set ℕ, A ⊆ B → Aᶜ ⊆ Bᶜ := by
  intro h
  have := h ∅ Set.univ (Set.empty_subset _) (show (0 : ℕ) ∈ (∅ : Set ℕ)ᶜ from fun h => h)
  exact this (Set.mem_univ 0)

theorem x_image_card : ¬ ∀ (f : ℕ → ℕ) (S : Finset ℕ), (S.image f).card = S.card :=
  fun h => absurd (h (fun _ => 0) {0, 1}) (by decide)

theorem x_finset_max : ¬ ∀ S : Finset ℕ, ∃ m ∈ S, ∀ x ∈ S, x ≤ m := by
  intro h; obtain ⟨m, hm, -⟩ := h ∅; simp at hm

theorem x_mono_wrong_bound : ¬ ∀ a : ℕ → ℝ, Monotone a → BddBelow (Set.range a) →
    ∃ L, Filter.Tendsto a Filter.atTop (nhds L) := by
  intro h
  obtain ⟨L, hL⟩ := h (fun n => (n : ℝ)) Nat.mono_cast
    ⟨0, by rintro _ ⟨n, rfl⟩; exact Nat.cast_nonneg n⟩
  exact not_tendsto_nhds_of_tendsto_atTop tendsto_natCast_atTop_atTop L hL

theorem x_ioc_open : ¬ IsOpen (Set.Ioc (0 : ℝ) 1) := by
  intro h
  obtain ⟨ε, hε, hball⟩ := Metric.isOpen_iff.mp h 1 ⟨by norm_num, le_rfl⟩
  have : (1 + ε / 2) ∈ Set.Ioc (0 : ℝ) 1 := hball (by
    rw [Metric.mem_ball, Real.dist_eq, abs_of_pos (by linarith)]; linarith)
  linarith [this.2]

theorem x_int_least : ¬ ∀ S : Set ℤ, S.Nonempty → ∃ m ∈ S, ∀ x ∈ S, m ≤ x := by
  intro h
  obtain ⟨m, -, hm⟩ := h Set.univ Set.univ_nonempty
  have := hm (m - 1) trivial
  omega

theorem x_rat_between_wlog : ¬ ∀ x y : ℝ, x ≠ y → ∃ q : ℚ, x < q ∧ (q : ℝ) < y := by
  intro h
  obtain ⟨q, h1, h2⟩ := h 1 0 one_ne_zero
  linarith

-- exists-not-unique: the Lean statement is provable, the claim ("exactly one") is refutable.
theorem x_exists_not_unique : ∃ x : ℝ, x ^ 2 = 1 := ⟨1, by norm_num⟩
theorem x_exists_not_unique_claim_false : ¬ ∃! x : ℝ, x ^ 2 = 1 := by
  rintro ⟨x, -, hu⟩
  have h1 := hu 1 (by norm_num)
  have h2 := hu (-1) (by norm_num)
  linarith

theorem x_unique_scope : ¬ ∃! m : ℕ, ∀ n : ℕ, m = n + 1 := by
  rintro ⟨m, hm, -⟩
  have h0 : m = 0 + 1 := hm 0
  have h1 : m = 1 + 1 := hm 1
  omega

-- least-prime-bound: the same shape "proves the smallest prime is 1", whose description fails.
theorem x_least_prime_bound_shape : ∀ p : ℕ, Nat.Prime p → 1 ≤ p := fun p hp => hp.one_lt.le
theorem x_least_prime_bound_fails : ¬ IsLeast {p : ℕ | Nat.Prime p} 1 := fun h => Nat.not_prime_one h.1

theorem x_sinf_zero : sInf {n : ℕ | 4 ∣ n ∧ 6 ∣ n} ≠ 12 := by
  have h0 : sInf {n : ℕ | 4 ∣ n ∧ 6 ∣ n} = 0 := Nat.sInf_eq_zero.mpr
    (Or.inl (show (0 : ℕ) ∈ {n : ℕ | 4 ∣ n ∧ 6 ∣ n} from ⟨dvd_zero 4, dvd_zero 6⟩))
  rw [h0]; decide
