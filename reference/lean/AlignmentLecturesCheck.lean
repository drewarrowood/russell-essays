/-
  Russell, "Lectures on the Aaronson Alignment Readings" (6 December 2026).
  Core Lean 4 only, no Mathlib. Every block in the lectures is in this file.
  Moral content (judge, reward distribution, provability predicate, payoffs)
  appears only as parameters or hypotheses. The checker sees types, not intentions.
-/

namespace Debate

/-! ## 1. Irving, Christiano and Amodei (2018), Theorem 1, finite skeleton.
  A debate of `n` one-bit moves. Alice (turn = true) wants the judge to say `true`;
  Bob (turn = false) wants `false`. `H` is the judge: a fixed predicate on the
  transcript. The paper's proof (p. 6) uses exactly such an `H`, taken from Sipser. -/

/-- Value of the game under optimal play by both sides. -/
def val (H : List Bool → Bool) : Nat → Bool → List Bool → Bool
  | 0,     _,     xs => H xs
  | n + 1, true,  xs => val H n false (xs ++ [true]) || val H n false (xs ++ [false])
  | n + 1, false, xs => val H n true (xs ++ [true]) && val H n true (xs ++ [false])

/-- The alternating-quantifier statement `∃ x₀ ∀ x₁ ∃ x₂ … H(x₀, x₁, …)`. -/
def Holds (H : List Bool → Bool) : Nat → Bool → List Bool → Prop
  | 0,     _,     xs => H xs = true
  | n + 1, true,  xs => ∃ b, Holds H n false (xs ++ [b])
  | n + 1, false, xs => ∀ b, Holds H n true (xs ++ [b])

/-- Optimal play makes Alice win exactly when the quantified formula holds.
    The judge `H` is an arbitrary parameter: nothing here says `H` is honest,
    human, or right about anything outside the formula. -/
theorem optimal_play_decides (H : List Bool → Bool) :
    ∀ n t xs, val H n t xs = true ↔ Holds H n t xs := by
  intro n
  induction n with
  | zero => intro t xs; cases t <;> rfl
  | succ n ih =>
    intro t xs
    cases t with
    | true =>
      simp only [val, Holds, Bool.or_eq_true, ih]
      constructor
      · intro h
        cases h with
        | inl h => exact ⟨true, h⟩
        | inr h => exact ⟨false, h⟩
      · intro ⟨b, hb⟩
        cases b with
        | true => exact Or.inl hb
        | false => exact Or.inr hb
    | false =>
      simp only [val, Holds, Bool.and_eq_true, ih]
      constructor
      · intro ⟨h1, h2⟩ b
        cases b with
        | true => exact h1
        | false => exact h2
      · intro h
        exact ⟨h true, h false⟩

/-! ### The same theorem, saying the wrong thing.
  A judge who always rules for Alice. The theorem still holds, because it is
  about agreement with `H`, not about truth. -/

def flatteredJudge : List Bool → Bool := fun _ => true

example : val flatteredJudge 7 true [] = true := by decide

/-- This name claims safety. Its type claims only agreement with the judge.
    Lean checks the type; it does not read the name. -/
theorem debate_is_safe (H : List Bool → Bool) (n : Nat) :
    val H n true [] = true → Holds H n true [] :=
  (optimal_play_decides H n true []).mp

end Debate

namespace PowerSeeking

/-! ## 2. Turner et al. (NeurIPS 2021, arXiv 1912.01683 v10), Proposition 6.9, one-step core.
  Option sets are predicates on outcomes. `φ` is an involution that copies the
  smaller set `A'` into the larger set `A`. The counting argument: every reward
  function that strictly prefers `A'` is sent by `r ↦ r ∘ φ` (an injection) to
  one that strictly prefers `A`. "Most" means: under a distribution over reward
  functions that is invariant under such permutations. That distribution is an
  assumption, and so is the decision to call "more reachable outcomes" power. -/

/-- Some option in `T` beats every option in `S` under reward `r`. -/
def Better {α : Type} (r : α → Nat) (S T : α → Prop) : Prop :=
  ∃ t, T t ∧ ∀ s, S s → r s < r t

theorem copy_flips_preference {α : Type} (φ : α → α) (hφ : ∀ x, φ (φ x) = x)
    (A A' : α → Prop) (hcopy : ∀ a, A' a → A (φ a)) (r : α → Nat) :
    Better r A A' → Better (r ∘ φ) A' A := by
  intro ⟨t, ht, hbeat⟩
  refine ⟨φ t, hcopy t ht, ?_⟩
  intro s hs
  show r (φ s) < r (φ (φ t))
  rw [hφ t]
  exact hbeat (φ s) (hcopy s hs)

/-- The re-labelling of reward functions is injective, which is what lets one count. -/
theorem relabel_injective {α : Type} (φ : α → α) (hφ : ∀ x, φ (φ x) = x)
    (r₁ r₂ : α → Nat) (h : r₁ ∘ φ = r₂ ∘ φ) : r₁ = r₂ := by
  funext x
  have := congrFun h (φ x)
  simp only [Function.comp, hφ] at this
  exact this

/-! ### Saying the wrong thing.
  Let the "larger" set be the outcomes in which the people affected can no longer
  switch the system off. The theorem is unchanged: it counts outcomes and has no
  parameter for whose outcomes they are. -/

inductive World | humansCanStop | humansCannotStop₁ | humansCannotStop₂
  deriving DecidableEq

def swap : World → World
  | .humansCanStop => .humansCannotStop₁
  | .humansCannotStop₁ => .humansCanStop
  | .humansCannotStop₂ => .humansCannotStop₂

theorem swap_invol : ∀ x, swap (swap x) = x := by intro x; cases x <;> rfl

def stoppable : World → Prop := fun w => w = .humansCanStop
def unstoppable : World → Prop := fun w => w ≠ .humansCanStop

theorem unstoppable_copies : ∀ a, stoppable a → unstoppable (swap a) := by
  intro a h; subst h; intro h'; cases h'

-- The checker accepts this exactly as it accepts the abstract version.
example (r : World → Nat) :
    Better r unstoppable stoppable → Better (r ∘ swap) stoppable unstoppable :=
  copy_flips_preference swap swap_invol unstoppable stoppable unstoppable_copies r

end PowerSeeking

namespace FairBot

/-! ## 3. Barasz et al. (arXiv 1401.5577 v2), Theorem 3.1, "real version" (p. 8).
  An abstract theory: sentences `S`, a provability predicate `Pr` (the theory's
  `⊢`), and the box `□` (the theory's own provability sentence). Löb's theorem
  (their Theorem 1.1, p. 3) is a hypothesis here, not proved: it needs the
  diagonal lemma and the derivability conditions, which this file does not build.
  Soundness of PA, on which unexploitability rests (p. 7), is not represented. -/

variable {S : Type} (Pr : S → Prop) (box : S → S) (and_ : S → S → S) (imp : S → S → S)

theorem fairbots_cooperate
    -- Löb: if ⊢ □φ → φ then ⊢ φ.
    (lob : ∀ φ, Pr (imp (box φ) φ) → Pr φ)
    -- The bits of propositional and modal reasoning the proof uses.
    (and_elim₁ : ∀ a b, Pr (and_ a b) → Pr a)
    (and_elim₂ : ∀ a b, Pr (and_ a b) → Pr b)
    (combine : ∀ a b, Pr (imp (box a) b) → Pr (imp (box b) a) →
        Pr (imp (box (and_ a b)) (and_ a b)))
    -- "By inspection" of the two programs (p. 8):
    (A B : S) (hA : Pr (imp (box B) A)) (hB : Pr (imp (box A) B)) :
    Pr A ∧ Pr B := by
  -- `combine A B` needs ⊢ □A → B and ⊢ □B → A; Löb then gives ⊢ A ∧ B.
  have h : Pr (and_ A B) := lob _ (combine A B hB hA)
  exact ⟨and_elim₁ _ _ h, and_elim₂ _ _ h⟩

/-! ### Saying the wrong thing.
  Take a "theory" that proves everything. Every hypothesis holds, so the bots
  "cooperate". Mutual cooperation proved this way says nothing about soundness,
  and nothing about the payoffs of anyone outside the game. -/

example : True ∧ True :=
  fairbots_cooperate (S := Unit) (fun _ => True) (fun _ => ()) (fun _ _ => ()) (fun _ _ => ())
    (fun _ _ => trivial) (fun _ _ _ => trivial) (fun _ _ _ => trivial)
    (fun _ _ _ _ => trivial) () () trivial trivial

end FairBot

#print axioms Debate.optimal_play_decides
#print axioms Debate.debate_is_safe
#print axioms PowerSeeking.copy_flips_preference
#print axioms PowerSeeking.relabel_injective
#print axioms FairBot.fairbots_cooperate
