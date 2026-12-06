import Mathlib
/-! Where the kernel itself can expose an unfaithful formalization.
    Each example below is a complete proof (no sorry). Russell likeness, 6 Dec 2026. -/

-- darapti-noimport: the formal statement is refutable. Take predicates true of nothing.
example : ¬ (∀ {α : Type} (S P R : α → Prop),
    (∀ x, S x → P x) → (∀ x, S x → R x) → ∃ x, R x ∧ P x) := by
  intro h
  obtain ⟨_, hr, _⟩ := h (α := Unit) (fun _ => False) (fun _ => False) (fun _ => False)
    (fun _ hs => hs) (fun _ hs => hs)
  exact hr

-- quant-swap: "some number is larger than every number" is refutable.
example : ¬ ∃ m : ℕ, ∀ n : ℕ, n < m := fun ⟨m, h⟩ => lt_irrefl m (h m)

-- nat-sub: truncated subtraction. 0 - 1 = 0 in ℕ, so (0 - 1) + 1 = 1, not 0.
example : (0 : ℕ) - 1 = 0 := by decide
example : ¬ ∀ a b : ℕ, a - b + b = a := fun h => absurd (h 0 1) (by decide)

-- real-div-zero: in Lean x / 0 = 0, so x / x = 1 fails at x = 0.
example : (0 : ℝ) / 0 = 0 := div_zero 0
example : ¬ ∀ x : ℝ, x / x = 1 := fun h => by simpa using h 0

-- nat-midpoint: ℕ division floors; 5 / 2 = 2. The ℕ statement is TRUE, just not the claim about ℝ.
example : (5 : ℕ) / 2 = 2 := by decide
example : ∀ a b : ℕ, a ≤ b → a ≤ (a + b) / 2 ∧ (a + b) / 2 ≤ b := by
  intro a b h; omega

-- gauss-offbyone: range n = {0, ..., n-1}. At n = 1 the left side is 0 and the right side is 1.
example : ∑ i ∈ Finset.range 1, i = 0 := by decide
example : ¬ ∀ n : ℕ, ∑ i ∈ Finset.range n, i = n * (n + 1) / 2 :=
  fun h => absurd (h 1) (by decide)

-- evt-no-order: with a = 1, b = 0 the interval is empty, so no maximiser c exists.
example : ¬ ∀ (a b : ℝ) (f : ℝ → ℝ), ContinuousOn f (Set.Icc a b) →
    ∃ c ∈ Set.Icc a b, ∀ x ∈ Set.Icc a b, f x ≤ f c := by
  intro h
  obtain ⟨c, hc, _⟩ := h 1 0 id continuousOn_id
  have : (1 : ℝ) ≤ 0 := hc.1.trans hc.2
  norm_num at this

-- bdd-no-compact: K = ℝ, f = id.
example : ¬ ∀ (K : Set ℝ) (f : ℝ → ℝ), ContinuousOn f K → BddAbove (f '' K) := by
  intro h
  have := h Set.univ id continuousOn_id
  rw [Set.image_id] at this
  exact not_bddAbove_univ this

-- inj-no-finite: succ on ℕ is injective and misses 0.
example : ¬ ∀ (α : Type) (f : α → α), Function.Injective f → Function.Surjective f := by
  intro h
  obtain ⟨n, hn⟩ := h ℕ Nat.succ Nat.succ_injective 0
  exact Nat.succ_ne_zero n hn

-- bad-prime-def: with 1 counted as "prime", the theorem is trivial: take p = 1.
def IsPrime' (p : ℕ) : Prop := ∀ d : ℕ, d ∣ p → d = 1 ∨ d = p
theorem bad_prime_trivial : ∀ n : ℕ, 1 < n → ∃ p, IsPrime' p ∧ p ∣ n :=
  fun n _ => ⟨1, fun _ hd => Or.inl (Nat.dvd_one.mp hd), one_dvd n⟩
#print axioms bad_prime_trivial

-- vacuous-premise: 1 < x and x < 0 cannot both hold; linarith closes it without looking at x ^ 2.
theorem vacuous_trivial : ∀ x : ℝ, 1 < x ∧ x < 0 → x ^ 2 < x :=
  fun _ ⟨h1, h2⟩ => by linarith

-- king-forall: with no king at all, "every king is bald" is provable.
example {Person : Type} (Bald : Person → Prop) :
    ∀ x, (fun _ => False : Person → Prop) x → Bald x := fun _ h => h.elim
-- ...and Russell's reading is refutable in the same situation, as it should be.
example {Person : Type} (Bald : Person → Prop) :
    ¬ ∃ x, (fun _ => False : Person → Prop) x ∧
      (∀ y, (fun _ => False : Person → Prop) y → y = x) ∧ Bald x :=
  fun ⟨_, hk, _, _⟩ => hk

-- king-exists vs king-russell: two kings, both bald. "Some king is bald" holds;
-- "the king is bald" fails, because there is no unique king.
example : ∃ x : Bool, (fun _ => True) x ∧ (fun _ => True) x := ⟨true, trivial, trivial⟩
example : ¬ ∃ x : Bool, (fun _ => True) x ∧ (∀ y, (fun _ => True) y → y = x) ∧ (fun _ => True) x := by
  rintro ⟨x, _, hu, _⟩
  exact absurd ((hu true trivial).trans (hu false trivial).symm) (by decide)
