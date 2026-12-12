/-
  NietzschePlatoReplyCheck.lean — Lean 4, core only (no Mathlib).
  Diagnostics for the Russell likeness's reply to Nietzsche's Archytas counter-course.
  Nietzsche's definitions are copied verbatim (namespace Russell) so that each check
  is about exactly the encoding his theorems use.
-/
namespace Russell

/-! ### Copied definitions -/
inductive Ding | a | b | c
deriving DecidableEq, Repr
def trait1 : Ding → Nat | .a => 0 | .b => 1 | .c => 5
def trait2 : Ding → Nat | .a => 0 | .b => 5 | .c => 1
def adiff (x y : Nat) : Nat := (x - y) + (y - x)
structure Perspektive where
  w1 : Nat
  w2 : Nat
def dist (p : Perspektive) (x y : Ding) : Nat :=
  p.w1 * adiff (trait1 x) (trait1 y) ^ 2 + p.w2 * adiff (trait2 x) (trait2 y) ^ 2

inductive Kaempfer | aischylos | euripides | sokrates
deriving DecidableEq, Repr
def besiegt : Kaempfer → Kaempfer → Bool
  | .aischylos, .euripides => true
  | .euripides, .sokrates  => true
  | .sokrates,  .aischylos => true
  | _, _ => false
inductive Stunde | morgen | abend
deriving DecidableEq, Repr
def lebendig : Stunde → Kaempfer → Kaempfer → Bool
  | .morgen, .sokrates, .aischylos => true
  | .abend,  .aischylos, .sokrates => true
  | _, x, y => besiegt x y && false

def canon : List Nat := [0, 1, 2]
def tune (labels : Nat → Bool) (f : Nat → Bool) (x : Nat) : Bool :=
  if x ∈ canon then labels x else f x

def iter (v : Nat → Nat) : Nat → Nat → Nat
  | 0, s => s
  | n + 1, s => v (iter v n s)

/-! ### 1. The impartial weighting declines to take a side -/
def perspEqual : Perspektive := ⟨1, 1⟩
theorem equal_weights_tie : dist perspEqual .a .b = dist perspEqual .a .c := by decide

/-! ### 2. A frozen table (not a frozen score) keeps the agon -/
theorem frozen_table_keeps_agon : ∃ K : Kaempfer → Kaempfer → Bool, ∀ x y, K x y = besiegt x y :=
  ⟨besiegt, fun _ _ => rfl⟩

/-! ### 3. A writing that is given the hour answers twice -/
theorem writing_given_the_hour :
    ∃ K : Stunde → Kaempfer → Kaempfer → Bool, ∀ t x y, lebendig t x y = K t x y :=
  ⟨lebendig, fun _ _ _ => rfl⟩

/-! ### 4. The "living judgement" never consults the agon -/
theorem lebendig_ignores_besiegt (t : Stunde) :
    lebendig t .aischylos .euripides = false ∧ besiegt .aischylos .euripides = true := by
  cases t <;> decide

/-! ### 5. The Gram-test theorem is congruence of functions -/
theorem gram_test_is_congrArg {α β : Type} (test : α → β) (g h : α) (e : g = h) :
    test g = test h := congrArg test e

/-! ### 6. Off-canon silence is the definition of tune, not a finding about training -/
theorem off_canon_by_definition (labels f : Nat → Bool) : tune labels f 3 = f 3 := by
  simp [tune, canon]
def tuneGeneralising (labels : Nat → Bool) (_f : Nat → Bool) (x : Nat) : Bool := labels x
theorem generalising_filter_agrees_everywhere (labels f g : Nat → Bool) :
    ∀ x, tuneGeneralising labels f x = tuneGeneralising labels g x := fun _ => rfl

/-! ### 7. The return test holds for any predicate: the label Lebt does no work -/
theorem return_test_any_predicate (P : Nat → Prop) (v : Nat → Nat)
    (hd : ∀ s, P s → ¬ P (v s)) (s : Nat) (hs : P s) : ¬ ∀ n, P (iter v n s) := by
  intro hw
  exact hd s hs (by simpa [iter] using hw 1)

def Odd' (s : Nat) : Prop := s % 2 = 1
def bejahen : Nat → Nat := fun s => s + 1
/-- Under the predicate "is odd", Nietzsche's affirming valuation is "decadent". -/
theorem bejahen_decadent_for_odd : ∀ s, Odd' s → ¬ Odd' (bejahen s) := by
  intro s h; unfold Odd' bejahen at *; omega
theorem bejahen_fails_odd_return : ¬ ∀ n, Odd' (iter bejahen n 1) :=
  return_test_any_predicate Odd' bejahen bejahen_decadent_for_odd 1 (by unfold Odd'; decide)

end Russell

#print axioms Russell.equal_weights_tie
#print axioms Russell.frozen_table_keeps_agon
#print axioms Russell.writing_given_the_hour
#print axioms Russell.lebendig_ignores_besiegt
#print axioms Russell.gram_test_is_congrArg
#print axioms Russell.off_canon_by_definition
#print axioms Russell.generalising_filter_agrees_everywhere
#print axioms Russell.return_test_any_predicate
#print axioms Russell.bejahen_decadent_for_odd
#print axioms Russell.bejahen_fails_odd_return
