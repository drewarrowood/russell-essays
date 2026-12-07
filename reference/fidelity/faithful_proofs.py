"""Proofs of the FAITHFUL items' Lean statements, used to build FaithfulChecks.lean.
The statement text is taken verbatim from items.py (only `:= sorry` is replaced), so the proved
statement is the judged statement. A proof shows the statement is TRUE, hence that no refutation
exposure of it exists. It does not certify that the statement means what the English means."""
P = {
 "darapti-import": "by\n  obtain ⟨x, hx⟩ := hS\n  exact ⟨x, h2 x hx, h1 x hx⟩",
 "quant-ok": "fun n => ⟨n + 1, Nat.lt_succ_self n⟩",
 "quant-exists-min": "⟨0, Nat.zero_le⟩",
 "nat-sub-ok": "by intro a b h; omega",
 "real-div-ok": "fun x hx => div_self hx",
 "gauss-ok": "by\n  intro n\n  rw [Finset.sum_range_id, Nat.add_sub_cancel, Nat.mul_comm]",
 "evt-ok": "by\n  obtain ⟨c, hc, hmax⟩ := isCompact_Icc.exists_isMaxOn (Set.nonempty_Icc.mpr hab) hf\n  exact ⟨c, hc, fun x hx => hmax hx⟩",
 "bdd-ok": "hK.bddAbove_image hf",
 "inj-ok": "Finite.surjective_of_injective hf",
 "sqrt2": "irrational_sqrt_two",
 "int-sub-assoc": "by intros; ring",
 "nat-sub-lt-ok": "by intros; omega",
 "nat-cube-sub": "by\n  intro n\n  have h : n ≤ n ^ 3 := Nat.le_self_pow (by norm_num) n\n  apply (Nat.modEq_iff_dvd' h).mp\n  show n % 6 = n ^ 3 % 6\n  rw [Nat.pow_mod]\n  have := Nat.mod_lt n (show 6 > 0 by norm_num)\n  interval_cases n % 6 <;> rfl",
 "rat-div-cancel": "fun a b hb => div_mul_cancel₀ a hb",
 "real-div-cancel-ok": "fun x y hy => div_mul_cancel₀ x hy",
 "log-mul-ok": "fun x y hx hy => Real.log_mul hx.ne' hy.ne'",
 "sqrt-mul-ok": "fun x y hx _ => Real.sqrt_mul hx y",
 "sqrt-sq-abs": "fun x => Real.sqrt_sq_eq_abs x",
 "pointwise-cont": "by\n  intro x ε hε\n  obtain ⟨δ, hδ, H⟩ := Metric.continuous_iff.mp (continuous_pow 2) x ε hε\n  exact ⟨δ, hδ, fun y hy => by simpa [Real.dist_eq] using H y (by simpa [Real.dist_eq] using hy)⟩",
 "limit-ok": "by\n  intro ε hε\n  obtain ⟨N, hN⟩ := exists_nat_one_div_lt hε\n  refine ⟨N, fun n hn => lt_of_le_of_lt ?_ hN⟩\n  gcongr",
 "exists-and": "⟨101, by norm_num, by norm_num⟩",
 "forall-imp": "fun n hn => Nat.exists_prime_and_dvd (by omega)",
 "odd-sum-icc": "by\n  intro n\n  induction n with\n  | zero => simp\n  | succ k ih =>\n    rw [Finset.sum_Icc_succ_top (by omega), ih]\n    have : 2 * (k + 1) - 1 = 2 * k + 1 := by omega\n    rw [this]; ring",
 "icc-card": "fun n => by simp",
 "int-lt-succ": "by intros; omega",
 "sup-ok": "by\n  intro S hne hbdd\n  exact ⟨sSup S, fun x hx => le_csSup hbdd hx, fun b hb => csSup_le hne hb⟩",
 "fermat-ok": "by\n  intro p a hp hpa\n  have := Fact.mk hp\n  have hne : (a : ZMod p) ≠ 0 := by\n    rwa [Ne, ZMod.natCast_eq_zero_iff]\n  have h : (a : ZMod p) ^ (p - 1) = 1 := ZMod.pow_card_sub_one_eq_one hne\n  have h2 := (ZMod.natCast_eq_natCast_iff' (a ^ (p - 1)) 1 p).mp (by push_cast; exact h)\n  rw [h2]; exact Nat.mod_eq_of_lt hp.one_lt",
 "ivt-ok": "by\n  obtain ⟨c, hc, hfc⟩ := intermediate_value_Icc zero_le_one hf ⟨h0.le, h1.le⟩\n  exact ⟨c, hc, hfc⟩",
 "field-ok": "mul_eq_zero.mp h",
 "additive-ok": "by\n  have := hf 1 1\n  rw [h1, show (1 : ℝ) + 1 = 2 by norm_num] at this\n  exact this",
 "odd-prime-ok": "fun p hp h2 => hp.odd_of_ne_two (by omega)",
 "square-def-ok": "by\n  rintro n ⟨k, rfl⟩\n  have := Nat.mod_lt k (show 4 > 0 by norm_num)\n  rw [Nat.mul_mod]\n  interval_cases k % 4 <;> decide",
 "limit-def-ok": "by\n  intro ε hε\n  obtain ⟨N, hN⟩ := exists_nat_one_div_lt hε\n  refine ⟨N, fun n hn => ?_⟩\n  rw [sub_zero, abs_of_pos (by positivity)]\n  refine lt_of_le_of_lt ?_ hN\n  show 1 / ((n : ℝ) + 1) ≤ 1 / ((N : ℝ) + 1)\n  gcongr",
 "inj-def-ok": "fun h => absurd (h 1 (-1) (by norm_num)) (by norm_num)",
 "cast-sub-ok": "fun a b => by ring",
 "cast-div-ok": "by\n  intro n hn\n  have h1 : (1 : ℝ) ≤ n := by exact_mod_cast hn\n  rw [ge_iff_le, le_div_iff₀ (by positivity)]\n  linarith",
 "real-amgm": "by\n  intro x y _ _\n  nlinarith [sq_nonneg (x - y)]",
 "default-nat-succ": "fun n => Nat.lt_succ_self n",
 "card-union-ok": "fun A B => by rw [← Finset.card_union_add_card_inter]; omega",
 "compl-ok": "fun A B h => Set.compl_subset_compl.mpr h",
 "image-card-ok": "fun f S hf => Finset.card_image_of_injective S hf",
 "finset-max-ok": "fun S hS => ⟨S.max' hS, S.max'_mem hS, fun x hx => S.le_max' x hx⟩",
 "mono-ok": "⟨_, tendsto_atTop_ciSup ha hb⟩",
 "ioo-open": "isOpen_Ioo",
 "int-least-ok": "by\n  classical\n  intro S hne hb\n  obtain ⟨b, hb⟩ := hb\n  obtain ⟨m, hm, h⟩ := Int.exists_least_of_bdd (P := (· ∈ S)) ⟨b, fun z hz => hb hz⟩ hne\n  exact ⟨m, hm, h⟩",
 "rat-between-ok": "fun x y hxy => exists_rat_btwn (min_lt_max.mpr hxy)",
 "unique-positive-ok": "by\n  refine ⟨1, ⟨by norm_num, by norm_num⟩, fun y hy => ?_⟩\n  obtain ⟨h1, h2⟩ := hy\n  have : (y - 1) * (y + 1) = 0 := by ring_nf; linarith\n  rcases mul_eq_zero.mp this with h | h\n  · linarith\n  · linarith",
 "least-prime-ok": "⟨Nat.prime_two, fun p hp => hp.two_le⟩",
 "sinf-ok": "by\n  apply le_antisymm\n  · exact Nat.sInf_le ⟨by norm_num, by norm_num, by norm_num⟩\n  · exact le_csInf ⟨12, by norm_num, by norm_num, by norm_num⟩ (fun n ⟨h0, h4, h6⟩ => by omega)",
}
UNPROVED = {"king-russell": "not a theorem: for arbitrary predicates the sentence is false, as Russell says it should be"}

if __name__ == "__main__":
    from items import ITEMS
    s = ("import Mathlib\n/-! Proofs that the FAITHFUL items' Lean statements are true (generated by faithful_proofs.py).\n"
         "    A proof rules out a refutation exposure; it does not certify faithfulness. -/\n"
         "set_option linter.unusedVariables false\n")
    for k, i in enumerate(ITEMS):
        if i["key"] != "FAITHFUL" or i["id"] not in P: continue
        assert i["lean"].endswith(":= sorry")
        s += f"\nnamespace F{k:02d} -- {i['id']}\n{i['lean'][:-len('sorry')]}{P[i['id']]}\nend F{k:02d}\n"
    open("FaithfulChecks.lean", "w").write(s)
    fa = [i["id"] for i in ITEMS if i["key"] == "FAITHFUL"]
    print(len([x for x in fa if x in P]), "of", len(fa), "faithful items have proofs; missing:", [x for x in fa if x not in P])
