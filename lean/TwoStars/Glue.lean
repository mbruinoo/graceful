import TwoStars.Finish
import TwoStars.Graceful

/-!
# From a partial labelling and a finish to a graceful tree; the parity (★)

`W` are the leaves still without a number, `p w` the neighbour of `w`, `f0` the numbers of the other nodes.
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- the length of an edge -/
def elen (f : V → ℤ) : Sym2 V → ℤ := Sym2.lift ⟨fun a b => |f a - f b|, fun _ _ => abs_sub_comm _ _⟩

@[simp] theorem elen_mk (f : V → ℤ) (a b : V) : elen f s(a, b) = |f a - f b| := rfl

/-- the edges both of whose ends have numbers -/
def placed (W : Finset V) : Finset (Sym2 V) := G.edgeFinset.filter fun d => ∀ x ∈ d, x ∉ W

/-- a partial labelling: the nodes outside `W` -/
structure Partial (W : Finset V) (p : V → V) (f0 : V → ℤ) : Prop where
  leaf : ∀ w ∈ W, ∀ x, G.Adj w x ↔ x = p w
  par : ∀ w ∈ W, p w ∉ W
  range : ∀ x ∉ W, 0 ≤ f0 x ∧ f0 x < Fintype.card V
  inj : Set.InjOn f0 (↑W)ᶜ
  lens : Set.InjOn (elen f0) (placed G W)

def freeNums (W : Finset V) (f0 : V → ℤ) : Finset ℤ := Ico 0 (Fintype.card V : ℤ) \ Wᶜ.image f0
def freeLens (W : Finset V) (f0 : V → ℤ) : Finset ℤ :=
  Ico 1 (Fintype.card V : ℤ) \ (placed G W).image (elen f0)

/-- the leaves of a multiset of pairs can be handed to the nodes of `W` -/
theorem hand_out {α : Type} [DecidableEq α] (s : Finset α) (q : α → ℤ) (F : Multiset (ℤ × ℤ))
    (h : F.map Prod.fst = s.val.map q) : ∃ g : α → ℤ, s.val.map (fun w => (q w, g w)) = F := by
  induction s using Finset.induction_on generalizing F with
  | empty =>
    refine ⟨fun _ => 0, ?_⟩
    rw [Finset.empty_val, Multiset.map_zero] at h ⊢
    exact (Multiset.map_eq_zero.1 h).symm
  | @insert a s as ih =>
    rw [Finset.insert_val_of_notMem as, Multiset.map_cons] at h
    obtain ⟨e, eF, ea, rest⟩ : ∃ e ∈ F, e.1 = q a ∧ (F.erase e).map Prod.fst = s.val.map q := by
      have : q a ∈ F.map Prod.fst := by rw [h]; exact Multiset.mem_cons_self _ _
      obtain ⟨e, eF, ea⟩ := Multiset.mem_map.1 this
      refine ⟨e, eF, ea, ?_⟩
      have := congrArg (fun m => m.erase (q a)) h
      simp only [Multiset.erase_cons_head] at this
      rw [← this, ← ea, Multiset.map_erase_of_mem _ _ eF]
    obtain ⟨g, hg⟩ := ih (F.erase e) rest
    refine ⟨Function.update g a e.2, ?_⟩
    have same : s.val.map (fun w => (q w, Function.update g a e.2 w)) = s.val.map (fun w => (q w, g w)) := by
      refine Multiset.map_congr rfl fun w hw => ?_
      have : w ≠ a := fun c => as (c ▸ hw)
      rw [Function.update_of_ne this]
    rw [Finset.insert_val_of_notMem as, Multiset.map_cons, same, hg, Function.update_self, ← ea,
      show (e.1, e.2) = e from rfl, Multiset.cons_erase eF]

/-- **the finish gives a graceful labelling** -/
theorem graceful_of_finish {W : Finset V} {p : V → V} {f0 : V → ℤ} (P : Partial G W p f0)
    (F : Multiset (ℤ × ℤ)) (Fn : nums F = (freeNums W f0).val) (Fl : lens F = (freeLens G W f0).val)
    (Fp : F.map Prod.fst = W.val.map fun w => f0 (p w)) : ∃ f : V → ℕ, IsGraceful G f := by
  obtain ⟨g, hg⟩ := hand_out W (fun w => f0 (p w)) F Fp
  have gn : W.val.map g = (freeNums W f0).val := by
    rw [← Fn, ← hg, nums, Multiset.map_map]; rfl
  have gl : W.val.map (fun w => |g w - f0 (p w)|) = (freeLens G W f0).val := by
    rw [← Fl, ← hg, lens, Multiset.map_map]; rfl
  have ginj : Set.InjOn g W := Multiset.inj_on_of_nodup_map (gn ▸ (freeNums W f0).nodup)
  have linj : Set.InjOn (fun w => |g w - f0 (p w)|) W :=
    Multiset.inj_on_of_nodup_map (f := fun w => |g w - f0 (p w)|) (gl ▸ (freeLens G W f0).nodup)
  have gmem : ∀ w ∈ W, g w ∈ freeNums W f0 := fun w hw => by
    rw [← Finset.mem_val, ← gn]; exact Multiset.mem_map_of_mem _ hw
  have lmem : ∀ w ∈ W, |g w - f0 (p w)| ∈ freeLens G W f0 := fun w hw => by
    rw [← Finset.mem_val, ← gl]; exact Multiset.mem_map_of_mem (fun w => |g w - f0 (p w)|) hw
  set f : V → ℤ := fun x => if x ∈ W then g x else f0 x with hf
  have frange : ∀ x, 0 ≤ f x ∧ f x < Fintype.card V := by
    intro x
    simp only [hf]
    split
    · next h =>
      have := (mem_sdiff.1 (gmem x h)).1
      rwa [mem_Ico] at this
    · next h => exact P.range x h
  have finj : Function.Injective f := by
    intro x y e
    simp only [hf] at e
    by_cases hx : x ∈ W <;> by_cases hy : y ∈ W <;> simp only [hx, hy, if_true, if_false] at e
    · exact ginj hx hy e
    · exact absurd (mem_image.2 ⟨y, mem_compl.2 hy, e.symm⟩) (mem_sdiff.1 (gmem x hx)).2
    · exact absurd (mem_image.2 ⟨x, mem_compl.2 hx, e⟩) (mem_sdiff.1 (gmem y hy)).2
    · exact P.inj (by simpa using hx) (by simpa using hy) e
  -- an edge is placed, or hangs a node of `W`
  have kind : ∀ a b, G.Adj a b → s(a, b) ∈ placed G W ∧ elen f s(a, b) = elen f0 s(a, b)
      ∨ ∃ w ∈ W, s(a, b) = s(w, p w) ∧ elen f s(a, b) = |g w - f0 (p w)| := by
    intro a b ab
    have hang : ∀ w ∈ W, ∀ x, G.Adj w x → elen f s(w, x) = |g w - f0 (p w)| ∧ x = p w := by
      intro w hw x h
      have e := (P.leaf w hw x).1 h
      refine ⟨?_, e⟩
      rw [elen_mk, e]
      simp only [hf, if_pos hw, if_neg (P.par w hw)]
    by_cases ha : a ∈ W
    · obtain ⟨h, e⟩ := hang a ha b ab
      exact Or.inr ⟨a, ha, by rw [e], h⟩
    by_cases hb : b ∈ W
    · obtain ⟨h, e⟩ := hang b hb a ab.symm
      refine Or.inr ⟨b, hb, by rw [e, Sym2.eq_swap], ?_⟩
      rw [Sym2.eq_swap]; exact h
    refine Or.inl ⟨mem_filter.2 ⟨mem_edgeFinset.2 ab, fun x hx => ?_⟩, ?_⟩
    · rcases Sym2.mem_iff.1 hx with rfl | rfl
      exacts [ha, hb]
    · simp only [elen_mk, hf, if_neg ha, if_neg hb]
  have edges : ∀ a b c d, G.Adj a b → G.Adj c d → elen f s(a, b) = elen f s(c, d) → s(a, b) = s(c, d) := by
    intro a b c d ab cd e
    rcases kind a b ab with ⟨m1, e1⟩ | ⟨w1, h1, s1, e1⟩ <;>
      rcases kind c d cd with ⟨m2, e2⟩ | ⟨w2, h2, s2, e2⟩
    · exact P.lens m1 m2 (by rw [← e1, ← e2, e])
    · exfalso
      refine (mem_sdiff.1 (lmem w2 h2)).2 (mem_image.2 ⟨_, m1, ?_⟩)
      rw [← e1, e, e2]
    · exfalso
      refine (mem_sdiff.1 (lmem w1 h1)).2 (mem_image.2 ⟨_, m2, ?_⟩)
      rw [← e2, ← e, e1]
    · have : w1 = w2 := linj h1 h2 (by simp only; rw [← e1, ← e2, e])
      rw [s1, s2, this]
  refine ⟨fun x => (f x).toNat, ?_, ?_, ?_⟩
  · intro x y e
    apply finj
    have := (frange x).1
    have := (frange y).1
    simp only at e
    omega
  · intro x
    have := frange x
    simp only
    omega
  · intro a b c d ab cd e
    refine edges a b c d ab cd ?_
    have := (frange a).1
    have := (frange b).1
    have := (frange c).1
    have := (frange d).1
    simp only [elen_mk]
    rw [Int.toNat_of_nonneg ‹0 ≤ f a›, Int.toNat_of_nonneg ‹0 ≤ f b›, Int.toNat_of_nonneg ‹0 ≤ f c›,
      Int.toNat_of_nonneg ‹0 ≤ f d›] at e
    rw [Int.abs_eq_natAbs, Int.abs_eq_natAbs, e]

/-! ## (★) -/

theorem abs_two (x : ℤ) : ((|x| : ℤ) : ZMod 2) = (x : ZMod 2) := by
  rcases abs_choice x with h | h <;> rw [h]
  rw [Int.cast_neg, ZMod.neg_eq_self_mod_two]

theorem two_sum (n : ℕ) : ((∑ x ∈ Ico 0 (n:ℤ), x : ℤ) : ZMod 2) = ((∑ x ∈ Ico 1 (n:ℤ), x : ℤ) : ZMod 2) := by
  congr 1
  refine (sum_subset (fun x hx => ?_) fun x hx nx => ?_).symm
  · rw [mem_Ico] at *; omega
  · rw [mem_Ico] at *; omega

/-- **(★)** in its general form: `R` is the rest; every other node is a leaf, and the neighbours with an odd number
have an even number of leaves in `W` and none with a number outside `R`. -/
theorem star {W R : Finset V} {p : V → V} {f0 : V → ℤ} (P : Partial G W p f0) (RW : Disjoint R W)
    (out : ∀ l, l ∉ R → l ∉ W → (∀ x, G.Adj l x ↔ x = p l) ∧ p l ∈ R ∧ ((f0 (p l) : ZMod 2) = 0))
    (odd : ∀ s ∈ R, (f0 s : ZMod 2) ≠ 0 → Even (W.filter fun w => p w = s).card) :
    ((∑ y ∈ freeNums W f0, y + ∑ d ∈ freeLens G W f0, d : ℤ) : ZMod 2)
      = ∑ s ∈ R, (1 + (G.degree s : ZMod 2)) * (f0 s : ZMod 2) := by
  have two : ∀ a : ZMod 2, a + a = 0 := fun a => CharTwo.add_self_eq_zero a
  have nsub : Wᶜ.image f0 ⊆ Ico 0 (Fintype.card V : ℤ) := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.1 hy
    exact mem_Ico.2 (P.range x (mem_compl.1 hx))
  have lsub : (placed G W).image (elen f0) ⊆ Ico 1 (Fintype.card V : ℤ) := by
    intro y hy
    obtain ⟨d, hd, rfl⟩ := mem_image.1 hy
    induction d using Sym2.ind with
    | _ a b =>
      obtain ⟨he, nW⟩ := mem_filter.1 hd
      have ne : a ≠ b := (mem_edgeFinset.1 he).ne
      have na := nW a (Sym2.mem_mk_left _ _)
      have nb := nW b (Sym2.mem_mk_right _ _)
      have ra := P.range a na
      have rb := P.range b nb
      have : f0 a ≠ f0 b := fun c => ne (P.inj (by simpa using na) (by simpa using nb) c)
      rw [elen_mk, mem_Ico]
      have := abs_pos.2 (sub_ne_zero.2 this)
      have : |f0 a - f0 b| < Fintype.card V := by rw [abs_lt]; omega
      omega
  -- the free ones are what is not used
  have s1 := sum_sdiff (f := fun x : ℤ => x) nsub
  have s2 := sum_sdiff (f := fun x : ℤ => x) lsub
  have i1 : ∑ x ∈ Wᶜ.image f0, x = ∑ x ∈ Wᶜ, f0 x :=
    sum_image fun a ha b hb e => P.inj (by simpa using ha) (by simpa using hb) e
  have i2 : ∑ x ∈ (placed G W).image (elen f0), x = ∑ d ∈ placed G W, elen f0 d :=
    sum_image fun a ha b hb e => P.lens ha hb e
  -- the lengths of the placed edges, mod 2, by degrees
  set dg : V → ℕ := fun s => (Wᶜ.filter fun t => G.Adj s t).card with hdg
  have hand : ((∑ d ∈ placed G W, elen f0 d : ℤ) : ZMod 2) = ∑ s ∈ Wᶜ, (dg s : ZMod 2) * (f0 s : ZMod 2) := by
    rw [Int.cast_sum]
    have each : ∀ d ∈ placed G W, ((elen f0 d : ℤ) : ZMod 2) = ∑ s ∈ Wᶜ.filter (fun s => s ∈ d), (f0 s : ZMod 2) := by
      intro d hd
      induction d using Sym2.ind with
      | _ a b =>
        obtain ⟨he, nW⟩ := mem_filter.1 hd
        have ne : a ≠ b := (mem_edgeFinset.1 he).ne
        have na := nW a (Sym2.mem_mk_left _ _)
        have nb := nW b (Sym2.mem_mk_right _ _)
        have : Wᶜ.filter (fun s => s ∈ s(a, b)) = {a, b} := by
          ext s
          simp only [mem_filter, mem_compl, Sym2.mem_iff, mem_insert, mem_singleton]
          constructor
          · exact fun h => h.2
          · rintro (rfl | rfl)
            exacts [⟨na, Or.inl rfl⟩, ⟨nb, Or.inr rfl⟩]
        rw [this, sum_pair ne, elen_mk, abs_two, Int.cast_sub, CharTwo.sub_eq_add]
    rw [sum_congr rfl each]
    simp only [sum_filter]
    rw [sum_comm]
    refine sum_congr rfl fun s hs => ?_
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    congr 2
    refine (card_bij (fun t _ => s(s, t)) (fun t ht => ?_) (fun a _ b _ e => Sym2.congr_right.1 e)
      (fun d hd => ?_)).symm
    · obtain ⟨tW, a⟩ := mem_filter.1 ht
      refine mem_filter.2 ⟨mem_filter.2 ⟨mem_edgeFinset.2 a, fun x hx => ?_⟩, Sym2.mem_mk_left _ _⟩
      rcases Sym2.mem_iff.1 hx with rfl | rfl
      exacts [mem_compl.1 hs, mem_compl.1 tW]
    · obtain ⟨hp, sd⟩ := mem_filter.1 hd
      obtain ⟨he, nW⟩ := mem_filter.1 hp
      obtain ⟨t, rfl⟩ := Sym2.mem_iff_exists.1 sd
      exact ⟨t, mem_filter.2 ⟨mem_compl.2 (nW t (Sym2.mem_mk_right _ _)), mem_edgeFinset.1 he⟩, rfl⟩
  have total : ((∑ y ∈ freeNums W f0, y + ∑ d ∈ freeLens G W f0, d : ℤ) : ZMod 2)
      = ∑ s ∈ Wᶜ, (1 + (dg s : ZMod 2)) * (f0 s : ZMod 2) := by
    have h := two_sum (Fintype.card V)
    rw [← s1, ← s2, i1, i2] at h
    simp only [Int.cast_add] at h
    unfold freeNums freeLens
    simp only [add_mul, one_mul, sum_add_distrib]
    rw [← hand, Int.cast_add, ← Int.cast_sum (s := Wᶜ)]
    linear_combination h
      + two (((∑ x ∈ Ico 1 (Fintype.card V : ℤ) \ (placed G W).image (elen f0), x : ℤ)) : ZMod 2)
      - two (((∑ x ∈ Wᶜ, f0 x : ℤ)) : ZMod 2)
  rw [total]
  have Rsub : R ⊆ Wᶜ := fun s hs => mem_compl.2 (disjoint_left.1 RW hs)
  rw [← sum_subset Rsub]
  · refine sum_congr rfl fun s hs => ?_
    by_cases z : (f0 s : ZMod 2) = 0
    · rw [z, mul_zero, mul_zero]
    congr 2
    have split : G.degree s = dg s + (W.filter fun w => p w = s).card := by
      rw [← card_neighborFinset_eq_degree]
      have e : G.neighborFinset s = (Wᶜ.filter fun t => G.Adj s t) ∪ (W.filter fun w => p w = s) := by
        ext t
        simp only [mem_neighborFinset, mem_union, mem_filter, mem_compl]
        constructor
        · intro a
          by_cases c : t ∈ W
          · exact Or.inr ⟨c, ((P.leaf t c s).1 a.symm).symm⟩
          · exact Or.inl ⟨c, a⟩
        · rintro (⟨_, a⟩ | ⟨c, e⟩)
          · exact a
          · exact ((P.leaf t c s).2 e.symm).symm
      rw [e, card_union_of_disjoint]
      exact disjoint_left.2 fun t a b => (mem_compl.1 (mem_filter.1 a).1) (mem_filter.1 b).1
    obtain ⟨k, hk⟩ := odd s hs z
    rw [split, hk, Nat.cast_add, Nat.cast_add, two, add_zero]
  · intro l lW lR
    obtain ⟨leaf, pR, pe⟩ := out l lR (mem_compl.1 lW)
    have d1 : dg l = 1 := by
      have : Wᶜ.filter (fun t => G.Adj l t) = {p l} := by
        ext t
        rw [mem_filter, leaf, mem_singleton]
        exact ⟨fun h => h.2, fun h => ⟨h ▸ Rsub pR, h⟩⟩
      simp only [hdg, this, card_singleton]
    rw [d1, Nat.cast_one, two, zero_mul]

end TwoStars
