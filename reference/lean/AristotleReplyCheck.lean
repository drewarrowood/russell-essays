-- Extracted from lecture.md: every Lean block, in order.

example {Person : Type} (Man Mortal : Person → Prop) (socrates : Person)
    (all_men_mortal : ∀ x, Man x → Mortal x) (socrates_is_a_man : Man socrates) :
    Mortal socrates :=
  all_men_mortal socrates socrates_is_a_man

theorem barbara {α : Type} (M P S : α → Prop)
    (major : ∀ x, M x → P x) (minor : ∀ x, S x → M x) :
    ∀ x, S x → P x :=
  fun x hs => major x (minor x hs)

#check @barbara
#print axioms barbara

def Unicorn {α : Type} : α → Prop := fun _ => False

theorem all_unicorns_are_horned {α : Type} (Horned : α → Prop) :
    ∀ x, Unicorn x → Horned x :=
  fun _ h => False.elim h

example : ∀ x : Empty, x = x := fun x => nomatch x
example : ¬ ∃ x : Empty, x = x := fun ⟨x, _⟩ => nomatch x

def A {α : Type} (S P : α → Prop) : Prop := ∀ x, S x → P x
def E {α : Type} (S P : α → Prop) : Prop := ∀ x, S x → ¬ P x
def I {α : Type} (S P : α → Prop) : Prop := ∃ x, S x ∧ P x
def O {α : Type} (S P : α → Prop) : Prop := ∃ x, S x ∧ ¬ P x

example {α : Type} (Horned : α → Prop) : A Unicorn Horned ∧ E Unicorn Horned :=
  ⟨fun _ h => False.elim h, fun _ h => False.elim h⟩

example {α : Type} (Horned : α → Prop) : ¬ I Unicorn Horned ∧ ¬ O Unicorn Horned :=
  ⟨fun ⟨_, h, _⟩ => False.elim h, fun ⟨_, h, _⟩ => False.elim h⟩

example : ¬ (∀ (S P : Unit → Prop), A S P → I S P) :=
  fun h =>
    let ⟨_, hs, _⟩ := h (fun _ => False) (fun _ => False) (fun _ hf => hf)
    hs

theorem o_denies_a {α : Type} (S P : α → Prop) : O S P → ¬ A S P :=
  fun ⟨x, hs, hnp⟩ all => hnp (all x hs)

theorem subalternation {α : Type} (S P : α → Prop)
    (all : A S P) (some_S : ∃ x, S x) : I S P :=
  let ⟨x, hs⟩ := some_S
  ⟨x, hs, all x hs⟩

theorem subalternation' {α : Type} (S P : α → Prop)
    (all : A S P) (ne : Nonempty {x // S x}) : I S P :=
  let ⟨⟨x, hs⟩⟩ := ne
  ⟨x, hs, all x hs⟩

def Every {α : Type} (S P : α → Prop) : Prop := A S P ∧ ∃ x, S x

theorem darapti {α : Type} (M P S : α → Prop)
    (h1 : Every M P) (h2 : Every M S) : I S P :=
  let ⟨all_P, x, hm⟩ := h1
  let ⟨all_S, _⟩ := h2
  ⟨x, all_S x hm, all_P x hm⟩

theorem e_to_o {α : Type} (S P : α → Prop)
    (none : E S P) (some_S : ∃ x, S x) : O S P :=
  let ⟨x, hs⟩ := some_S
  ⟨x, hs, none x hs⟩

theorem not_both (p : Prop) : ¬ (p ∧ ¬ p) :=
  fun ⟨hp, hnp⟩ => hnp hp

theorem a_fails_gives_o {α : Type} (S P : α → Prop)
    (h : ¬ A S P) : O S P :=
  Classical.byContradiction fun no_witness =>
    h fun x hs => Classical.byContradiction fun hnp =>
      no_witness ⟨x, hs, hnp⟩

#print axioms a_fails_gives_o
#print axioms o_denies_a

example {Thing : Type} (Banana Mortal : Thing → Prop) (socrates : Thing)
    (h1 : ∀ x, Banana x → Mortal x) (h2 : Banana socrates) : Mortal socrates :=
  h1 socrates h2

example {α : Type} (Horned : α → Prop) : ¬ ∃ x, Unicorn x ∧ Horned x :=
  sorry

example {α : Type} (S P : α → Prop) (h : Every S P) : ∃ x, S x :=
  sorry

example {α : Type} (S P : α → Prop) (none : E S P) (some_S : ∃ x, S x) : ¬ A S P :=
  sorry

theorem ex1_answer {α : Type} (Horned : α → Prop) : ¬ ∃ x, Unicorn x ∧ Horned x :=
  fun ⟨_, h, _⟩ => False.elim h

theorem ex2_answer {α : Type} (S P : α → Prop) (h : Every S P) : ∃ x, S x :=
  h.2

theorem ex3_answer {α : Type} (S P : α → Prop) (none : E S P) (some_S : ∃ x, S x) :
    ¬ A S P :=
  fun all =>
    let ⟨x, hs⟩ := some_S
    none x hs (all x hs)

