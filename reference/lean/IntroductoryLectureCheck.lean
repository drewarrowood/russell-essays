import Mathlib

-- block 0 (lean)
namespace B0
example (p q : Prop) (hp : p) (hq : q) : p ∧ q := ⟨hp, hq⟩

example (p q : Prop) (hpq : p → q) (hp : p) : q := hpq hp
end B0

-- block 1 (lean)
namespace B1
example (α : Type) (Man Mortal : α → Prop)
    (h : ∀ x, Man x → Mortal x) (socrates : α) (hs : Man socrates) :
    Mortal socrates :=
  h socrates hs
end B1

-- block 2 (lean)
namespace B2
theorem no_russell_class {α : Type} (mem : α → α → Prop) :
    ¬ ∃ r, ∀ x, mem x r ↔ ¬ mem x x := by
  rintro ⟨r, hr⟩
  exact iff_not_self (hr r)
end B2

-- block 3 (lean)
namespace B3
example {α : Type} (mem : α → α → Prop)
    (comprehension : ∀ P : α → Prop, ∃ r, ∀ x, mem x r ↔ P x) : False := by
  obtain ⟨r, hr⟩ := comprehension (fun x => ¬ mem x x)
  exact iff_not_self (hr r)
end B3

-- block 4 (lean)
namespace B4
theorem no_barber {Person : Type} (shaves : Person → Person → Prop) :
    ¬ ∃ b, ∀ x, shaves b x ↔ ¬ shaves x x := by
  rintro ⟨b, hb⟩
  exact iff_not_self (hb b)
end B4

-- block 5 (lean)
namespace B5
inductive Villager
  | alf
  | barbara

open Villager

def IsMan : Villager → Prop
  | alf => True
  | barbara => False

def Shaves : Villager → Villager → Prop
  | barbara, alf => True
  | _, _ => False

example : ∃ b, ∀ x, IsMan x → (Shaves b x ↔ ¬ Shaves x x) := by
  refine ⟨barbara, ?_⟩
  intro x hx
  cases x <;> simp_all [Shaves, IsMan]
end B5

-- block 6 (lean)
namespace B6
def TheIs {α : Type} (F G : α → Prop) : Prop :=
  ∃ x, (F x ∧ ∀ y, F y → y = x) ∧ G x

example {α : Type} (King Bald : α → Prop) (h : ¬ ∃ x, King x) :
    ¬ TheIs King Bald := by
  rintro ⟨x, ⟨hx, _⟩, _⟩
  exact h ⟨x, hx⟩
end B6

