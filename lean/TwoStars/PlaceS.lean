import TwoStars.Place
import TwoStars.Exist
import TwoStars.Glue

/-!
# §3: placing the nodes of `S` one after another
-/

open Finset SimpleGraph

namespace TwoStars

variable {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

/-- the edges inside `W` -/
def inside (W : Finset V) : Finset (Sym2 V) := G.edgeFinset.filter fun d => ∀ x ∈ d, x ∈ W

/-- the numbers on `W` are different and so are the lengths of its edges -/
structure Proper (W : Finset V) (f : V → ℤ) : Prop where
  inj : Set.InjOn f W
  lens : Set.InjOn (elen f) (inside G W)

theorem Proper.insert {W : Finset V} {f : V → ℤ} {x : V} {y : ℤ} (P : Proper G W f) (xW : x ∉ W)
    (ynew : y ∉ W.image f) (lnew : ∀ t ∈ W, G.Adj x t → ∀ d ∈ inside G W, elen f d ≠ |y - f t|)
    (lnd : ∀ t ∈ W, ∀ t' ∈ W, G.Adj x t → G.Adj x t' → |y - f t| = |y - f t'| → t = t') :
    Proper G (insert x W) (Function.update f x y) := by
  set f' := Function.update f x y with hf'
  have same : ∀ t ∈ W, f' t = f t := fun t ht => Function.update_of_ne (fun c => xW (by rw [← c]; exact ht)) _ _
  have at_x : f' x = y := Function.update_self _ _ _
  have old : ∀ d ∈ inside G W, elen f' d = elen f d := by
    intro d hd
    induction d using Sym2.ind with
    | _ a b =>
      have h := (mem_filter.1 hd).2
      rw [elen_mk, elen_mk, same a (h a (Sym2.mem_mk_left _ _)), same b (h b (Sym2.mem_mk_right _ _))]
  -- an edge of the bigger set is old, or goes from `x` into `W`
  have cases : ∀ d ∈ inside G (Insert.insert x W), d ∈ inside G W ∨ ∃ t ∈ W, G.Adj x t ∧ d = s(x, t) := by
    intro d hd
    obtain ⟨de, h⟩ := mem_filter.1 hd
    by_cases xd : x ∈ d
    · obtain ⟨t, rfl⟩ := Sym2.mem_iff_exists.1 xd
      have a : G.Adj x t := mem_edgeFinset.1 de
      have tW : t ∈ W := (mem_insert.1 (h t (Sym2.mem_mk_right _ _))).resolve_left a.ne'
      exact Or.inr ⟨t, tW, a, rfl⟩
    · refine Or.inl (mem_filter.2 ⟨de, fun z hz => ?_⟩)
      exact (mem_insert.1 (h z hz)).resolve_left fun c => xd (c ▸ hz)
  have new : ∀ t ∈ W, elen f' s(x, t) = |y - f t| := fun t ht => by rw [elen_mk, at_x, same t ht]
  constructor
  · intro a ha b hb e
    rw [coe_insert, Set.mem_insert_iff] at ha hb
    rcases ha with ha | ha <;> rcases hb with hb | hb
    · rw [ha, hb]
    · rw [ha, at_x, same b hb] at e
      exact absurd (mem_image.2 ⟨b, hb, e.symm⟩) ynew
    · rw [hb, at_x, same a ha] at e
      exact absurd (mem_image.2 ⟨a, ha, e⟩) ynew
    · rw [same a ha, same b hb] at e
      exact P.inj ha hb e
  · intro d hd d' hd' e
    rcases cases d hd with c | ⟨t, tW, a, rfl⟩ <;> rcases cases d' hd' with c' | ⟨t', tW', a', rfl⟩
    · rw [old d c, old d' c'] at e
      exact P.lens c c' e
    · rw [old d c, new t' tW'] at e
      exact absurd e (lnew t' tW' a' d c)
    · rw [old d' c', new t tW] at e
      exact absurd e.symm (lnew t tW a d' c')
    · rw [new t tW, new t' tW'] at e
      rw [lnd t tW t' tW' a a' e]

/-- the earlier neighbours of `x` -/
def nbrIn (W : Finset V) (x : V) : Finset V := W.filter (G.Adj x)

/-- **placing a list of nodes** -/
theorem place_list (F : Finset V) (f0 : V → ℤ) (P0 : Proper G F f0) (l : List V) (nd : l.Nodup)
    (dis : ∀ x ∈ l, x ∉ F) (few : ∀ x s, (x :: s) <:+ l → (nbrIn G (F ∪ s.toFinset) x).card ≤ 5)
    (Y : V → Finset ℤ) (Gs : Finset ℤ) (GF : ∀ t ∈ F, f0 t ∈ Gs) (GY : ∀ x ∈ l, Y x ⊆ Gs)
    (C : V → List ℤ → Finset ℤ) (CY : ∀ x gs, C x gs ⊆ Y x)
    (big : ∀ x ∈ l, ∀ gs : List ℤ, gs.Nodup → gs.length ≤ 5 → (∀ g ∈ gs, g ∈ Gs) →
      F.card + l.length + 10 * (inside G (F ∪ l.toFinset)).card + 25 < (C x gs).card) :
    ∃ f : V → ℤ, Proper G (F ∪ l.toFinset) f ∧ (∀ t, t ∉ l → f t = f0 t) ∧
      ∀ x ∈ l, ∃ gs : List ℤ, gs.length ≤ 5 ∧ (∀ g ∈ gs, g ∈ Gs) ∧ f x ∈ C x gs ∧
        (∀ t ∈ nbrIn G F x, f t ∈ gs) ∧ ∃ s, (x :: s) <:+ l ∧ gs = ((nbrIn G (F ∪ s.toFinset) x).toList.map f) := by
  classical
  set Q : (V → ℤ) → List V → Prop := fun f s => s <:+ l →
    Proper G (F ∪ s.toFinset) f ∧ (∀ t ∈ F, f t = f0 t) ∧ (∀ x ∈ s, ∃ s', (x :: s') <:+ s ∧
      f x ∈ C x ((nbrIn G (F ∪ s'.toFinset) x).toList.map f) ∧
      ((nbrIn G (F ∪ s'.toFinset) x).toList.map f).length ≤ 5 ∧
      ∀ g ∈ (nbrIn G (F ∪ s'.toFinset) x).toList.map f, g ∈ Gs) with hQ
  have nil : ∀ f, (∀ t ∈ F, f t = f0 t) → Proper G F f := by
    intro f h
    refine ⟨fun a ha b hb e => ?_, fun d hd d' hd' e => ?_⟩
    · rw [h a ha, h b hb] at e
      exact P0.inj ha hb e
    · have cg : ∀ d ∈ inside G F, elen f d = elen f0 d := by
        intro d hd
        induction d using Sym2.ind with
        | _ a b =>
          have q := (mem_filter.1 hd).2
          rw [elen_mk, elen_mk, h a (q a (Sym2.mem_mk_left _ _)), h b (q b (Sym2.mem_mk_right _ _))]
      rw [cg d hd, cg d' hd'] at e
      exact P0.lens hd hd' e
  have main : ∀ s : List V, s <:+ l → ∃ f, Q f s ∧ ∀ t, t ∉ s → f t = f0 t := by
    intro s
    induction s with
    | nil =>
      intro _
      refine ⟨f0, fun _ => ⟨?_, fun _ _ => rfl, fun x hx => absurd hx List.not_mem_nil⟩, fun _ _ => rfl⟩
      simpa using nil f0 fun _ _ => rfl
    | cons x s ih =>
      intro xs
      have sl : s <:+ l := (List.suffix_cons x s).trans xs
      obtain ⟨f, qf, out⟩ := ih sl
      obtain ⟨prop, fF, each⟩ := qf sl
      have xl : x ∈ l := xs.subset List.mem_cons_self
      have xF : x ∉ F := dis x xl
      have xs' : x ∉ s := (List.nodup_cons.1 (xs.sublist.nodup nd)).1
      set W := F ∪ s.toFinset with hW
      have xW : x ∉ W := by
        rw [hW, mem_union, List.mem_toFinset, not_or]; exact ⟨xF, xs'⟩
      set N := nbrIn G W x with hN
      set gs := N.toList.map f with hgs
      have NW : ∀ t ∈ N, t ∈ W := fun t ht => (mem_filter.1 ht).1
      have gnd : gs.Nodup :=
        N.nodup_toList.map_on fun a ha b hb e => prop.inj (NW a (mem_toList.1 ha)) (NW b (mem_toList.1 hb)) e
      have glen : gs.length ≤ 5 := by
        rw [hgs, List.length_map, length_toList]
        exact few x s xs
      have inGs : ∀ t ∈ W, f t ∈ Gs := by
        intro t ht
        rcases mem_union.1 ht with h | h
        · rw [fF t h]; exact GF t h
        · obtain ⟨s', suf, m, _⟩ := each t (List.mem_toFinset.1 h)
          have tl : t ∈ l := sl.subset (List.mem_toFinset.1 h)
          exact GY t tl (CY _ _ m)
      have gG : ∀ g ∈ gs, g ∈ Gs := by
        intro g hg
        obtain ⟨t, ht, rfl⟩ := List.mem_map.1 hg
        exact inGs t (NW t (mem_toList.1 ht))
      have Wl : W ⊆ F ∪ l.toFinset := by
        refine union_subset_union (Subset.refl _) fun t ht => ?_
        exact List.mem_toFinset.2 (sl.subset (List.mem_toFinset.1 ht))
      set U := W.image f with hU
      set Lu := (inside G W).image (elen f) with hLu
      have cU : U.card ≤ F.card + l.length := by
        refine card_image_le.trans ((card_le_card Wl).trans ((card_union_le _ _).trans ?_))
        exact Nat.add_le_add_left (List.toFinset_card_le _) _
      have cL : Lu.card ≤ (inside G (F ∪ l.toFinset)).card := by
        refine card_image_le.trans (card_le_card fun d hd => ?_)
        obtain ⟨a, q⟩ := mem_filter.1 hd
        exact mem_filter.2 ⟨a, fun z hz => Wl (q z hz)⟩
      have enough : U.card + 2 * gs.length * Lu.card + gs.length * gs.length < (C x gs).card := by
        refine lt_of_le_of_lt ?_ (big x xl gs gnd glen gG)
        have a : 2 * gs.length * Lu.card ≤ 10 * (inside G (F ∪ l.toFinset)).card :=
          Nat.mul_le_mul (by omega) cL
        have c : gs.length * gs.length ≤ 25 := Nat.mul_le_mul glen glen
        omega
      obtain ⟨y, yC, yU, yL, ynd⟩ := pick_y (C x gs) U Lu gs gnd enough
      refine ⟨Function.update f x y, fun _ => ?_, fun t ht => ?_⟩
      swap
      · rw [List.mem_cons, not_or] at ht
        rw [Function.update_of_ne ht.1]
        exact out t ht.2
      have same : ∀ t ∈ W, Function.update f x y t = f t := fun t ht =>
        Function.update_of_ne (fun c => xW (by rw [← c]; exact ht)) _ _
      have eqW : F ∪ (x :: s).toFinset = Insert.insert x W := by
        rw [List.toFinset_cons, union_insert]
      have gsame : ∀ s' : List V, s' <:+ s → ∀ z, (nbrIn G (F ∪ s'.toFinset) z).toList.map (Function.update f x y)
          = (nbrIn G (F ∪ s'.toFinset) z).toList.map f := by
        intro s' h z
        refine List.map_congr_left fun t ht => same t ?_
        have := (mem_filter.1 (mem_toList.1 ht)).1
        refine union_subset_union (Subset.refl _) (fun a ha => ?_) this
        exact List.mem_toFinset.2 (h.subset (List.mem_toFinset.1 ha))
      refine ⟨?_, fun t ht => ?_, fun z hz => ?_⟩
      · rw [eqW]
        refine prop.insert G xW yU (fun t tW a d hd e => ?_) (fun t tW t' tW' a a' e => ?_)
        · have tg : f t ∈ gs := List.mem_map.2 ⟨t, mem_toList.2 (mem_filter.2 ⟨tW, a⟩), rfl⟩
          exact yL (f t) tg (mem_image.2 ⟨d, hd, e⟩)
        · have m : t ∈ N.toList := mem_toList.2 (mem_filter.2 ⟨tW, a⟩)
          have m' : t' ∈ N.toList := mem_toList.2 (mem_filter.2 ⟨tW', a'⟩)
          have e2 : (N.toList.map fun t => |y - f t|).Nodup := by
            have : (gs.map fun g => |y - g|) = N.toList.map fun t => |y - f t| := by
              rw [hgs, List.map_map]; rfl
            rwa [this] at ynd
          exact List.inj_on_of_nodup_map e2 m m' e
      · rw [same t (mem_union_left _ ht)]; exact fF t ht
      · rcases List.mem_cons.1 hz with rfl | hz
        · refine ⟨s, List.suffix_refl _, ?_⟩
          rw [Function.update_self, gsame s (List.suffix_refl _)]
          exact ⟨yC, glen, gG⟩
        · obtain ⟨s', suf, m, len, g⟩ := each z hz
          have s's : s' <:+ s := (List.suffix_cons z s').trans suf
          have zW : z ∈ W := mem_union_right _ (List.mem_toFinset.2 hz)
          refine ⟨s', suf.trans (List.suffix_cons x s), ?_⟩
          rw [same z zW, gsame s' s's]
          exact ⟨m, len, g⟩
  obtain ⟨f, qf, out⟩ := main l (List.suffix_refl _)
  obtain ⟨prop, fF, each⟩ := qf (List.suffix_refl _)
  refine ⟨f, prop, out, fun x xl => ?_⟩
  obtain ⟨s', suf, m, len, g⟩ := each x xl
  refine ⟨_, len, g, m, fun t ht => ?_, s', suf, rfl⟩
  have tN : t ∈ nbrIn G (F ∪ s'.toFinset) x := by
    obtain ⟨tF, a⟩ := mem_filter.1 ht
    exact mem_filter.2 ⟨mem_union_left _ tF, a⟩
  exact List.mem_map.2 ⟨t, mem_toList.2 tN, rfl⟩

end TwoStars
