import Graceful.Joining
import Graceful.Balance

/-!
# Theorem J, Corollary V and Lemma 4 of `notes/note_root_positions/note.md`

`far`, `near`, `depthSet`, `Full` are defined in `Graceful/Defs.lean`; the root of the joined tree is `.inl b`.
-/

open SimpleGraph Finset

namespace GT

variable {V W : Type} [Fintype V] [Fintype W]

/-- In the joined tree the class of `b` gains the nodes of `C` at odd distance from `c`. -/
theorem far_join {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} (hX : X.Connected) (hC : C.Connected)
    {cX : V → Bool} {cC : W → Bool} (h1 : Proper X cX) (h2 : Proper C cC)
    (h3 : Proper (join X b C c) (joinClass cX b cC c)) :
    far (join X b C c) (.inl b) = far X b + near C c := by
  rw [h3.far_eq (join_connected hX hC b c), h1.far_eq hX, h2.near_eq hC, cls_sum]
  congr 1
  unfold cls; congr 1; ext w
  rw [mem_filter, mem_filter]
  refine and_congr_right fun _ => ?_
  change (if cC w = cC c then !cX b else cX b) = cX b ↔ _
  split_ifs with h
  · exact iff_of_false (by simp) (by rw [h]; simp)
  · exact iff_of_true rfl (Bool.eq_not.2 h)

/-- **Corollary 1.**  A common element `d` of the two depth sets gives two positions of `b` in the joined tree. -/
theorem corollary1 {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} (hX : X.Connected) (hC : C.Connected)
    {d : ℕ} (hd : d ∈ depthSet X b) (hd' : d ∈ depthSet C c) :
    far X b - 1 - d ∈ depthSet (join X b C c) (.inl b) ∧ near C c + d ∈ depthSet (join X b C c) (.inl b) ∧
      far (join X b C c) (.inl b) = far X b + near C c := by
  have hlt := depthSet_lt hX hd
  obtain ⟨cX, pX, h1, e1⟩ := depthSet_symm hX hd
  obtain ⟨cC, pC, h2, e2⟩ := hd'
  have hf := h1.proper.far_eq hX b
  have J := join_pos (b := b) (c := c) h1 h2 (by omega)
  have F := far_join (b := b) (c := c) hX hC h1.proper h2.proper J.proper
  have m : far X b - 1 - d ∈ depthSet (join X b C c) (.inl b) := ⟨_, _, J, e1⟩
  refine ⟨m, ?_, F⟩
  have := depthSet_symm (join_connected hX hC b c) m
  rwa [F, show far X b + near C c - 1 - (far X b - 1 - d) = near C c + d by omega] at this

/-- The root counts itself. -/
theorem far_pos_of {G : SimpleGraph V} (v : V) : 0 < far G v :=
  card_pos.2 ⟨v, by simp⟩

/-- **Theorem J**, wider form.  If `(X, b)` is full, `c` takes every position `0, …, far X - 1` in `C`, and
`near C ≤ far X`, then `X` with `C` hung on its root is full. -/
theorem theoremJ {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} (hX : X.Connected) (hC : C.Connected)
    (hfull : Full X b) (hc : ∀ d < far X b, d ∈ depthSet C c) (hn : near C c ≤ far X b) :
    Full (join X b C c) (.inl b) := by
  intro t ht
  by_cases h : t < far X b
  · have := (corollary1 hX hC (hfull (far X b - 1 - t) (by omega)) (hc _ (by omega))).1
    rwa [show far X b - 1 - (far X b - 1 - t) = t by omega] at this
  · have h0 : 0 < far X b := far_pos_of b
    have F := (corollary1 hX hC (hfull 0 h0) (hc 0 h0)).2.2
    have := (corollary1 hX hC (hfull (t - near C c) (by omega)) (hc _ (by omega))).2.1
    rwa [show near C c + (t - near C c) = t by omega] at this

/-- Theorem J when both trees are full. -/
theorem theoremJ_full {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} (hX : X.Connected) (hC : C.Connected)
    (h1 : Full X b) (h2 : Full C c) (hn : near C c ≤ far X b) (hf : far X b ≤ far C c) :
    Full (join X b C c) (.inl b) :=
  theoremJ hX hC h1 (fun d hd => h2 d (by omega)) hn

/-! ## Corollary V: many branches at one node -/

/-- A rooted graph. -/
structure Rooted where
  /-- the nodes -/
  N : Type
  /-- finitely many -/
  fin : Fintype N
  /-- the graph -/
  G : SimpleGraph N
  /-- the root -/
  root : N

attribute [instance] Rooted.fin

/-- One node `v`, with the branches of the list hung on it; the head of the list is hung last. -/
def hang : List Rooted → Rooted
  | [] => ⟨Unit, inferInstance, ⊥, ()⟩
  | C :: l => ⟨(hang l).N ⊕ C.N, inferInstance, join (hang l).G (hang l).root C.G C.root, .inl (hang l).root⟩

/-- `t = near(C₁) + near(C₂) + …` over the branches hung so far. -/
noncomputable def nearSum : List Rooted → ℕ
  | [] => 0
  | C :: l => nearSum l + near C.G C.root

/-- Condition (i): every branch is connected, and its root takes position `t`, the sum of the `near`s before it. -/
def Fits : List Rooted → Prop
  | [] => True
  | C :: l => Fits l ∧ C.G.Connected ∧ nearSum l ∈ depthSet C.G C.root

theorem unit_posAlpha : PosAlpha (⊥ : SimpleGraph Unit) (fun _ => true) (fun _ => 0) :=
  ⟨fun _ _ h => h.elim, fun _ => by simp [cls], fun _ _ _ _ => rfl, fun _ _ _ _ h => h.elim⟩

theorem unit_connected : (⊥ : SimpleGraph Unit).Connected :=
  (connected_iff_exists_forall_reachable _).2 ⟨(), fun _ => Reachable.refl _⟩

/-- The induction: `v` can be at position 0, and its class has `1 + t` nodes. -/
theorem hang_alpha : ∀ l, Fits l → (hang l).G.Connected ∧ 0 ∈ depthSet (hang l).G (hang l).root ∧
    far (hang l).G (hang l).root = 1 + nearSum l
  | [], _ => ⟨unit_connected, ⟨_, _, unit_posAlpha, rfl⟩, by
      change far (⊥ : SimpleGraph Unit) () = 1
      rw [unit_posAlpha.proper.far_eq unit_connected]; simp [cls]⟩
  | C :: l, ⟨h, hC, hd⟩ => by
      obtain ⟨i1, i2, i3⟩ := hang_alpha l h
      have h1 := depthSet_symm i1 i2
      rw [i3, show 1 + nearSum l - 1 - 0 = nearSum l by omega] at h1
      obtain ⟨m, -, F⟩ := corollary1 i1 hC h1 hd
      refine ⟨join_connected i1 hC _ _, ?_, ?_⟩
      · rw [i3, show 1 + nearSum l - 1 - nearSum l = 0 by omega] at m; exact m
      · exact F.trans (by rw [i3]; simp only [nearSum]; omega)

/-- **Corollary V**, α form: the whole tree has an α-labelling with `v` on 0. -/
theorem corollaryV_alpha (l : List Rooted) (h : Fits l) :
    ∃ f, IsAlpha (hang l).G f ∧ f (hang l).root = 0 := by
  obtain ⟨-, ⟨c, p, hp, e⟩, -⟩ := hang_alpha l h
  cases hc : c (hang l).root
  · exact ⟨_, hp.swap.isAlpha, by simp [toLabel, hc, e]⟩
  · exact ⟨_, hp.isAlpha, by simp [toLabel, hc, e]⟩

/-- **Corollary V**: the last branch `C` need only have a graceful labelling with its root on `t`. -/
theorem corollaryV (l : List Rooted) (h : Fits l) (C : Rooted) (k : C.N → ℕ) (hk : IsGraceful C.G k)
    (hr : k C.root = nearSum l) : ∃ f, IsGraceful (hang (C :: l)).G f ∧ f (hang (C :: l)).root = 0 := by
  obtain ⟨hcon, ⟨c, p, hp, e⟩, hf⟩ := hang_alpha l h
  -- choose colours so that `v` is in the low class
  obtain ⟨c, hp, hc⟩ : ∃ c, PosAlpha (hang l).G c p ∧ c (hang l).root = true := by
    cases hc : c (hang l).root
    · exact ⟨_, hp.swap, by simp [hc]⟩
    · exact ⟨c, hp, hc⟩
  have hcl : cls c true = 1 + nearSum l := by rw [← hc, ← hp.proper.far_eq hcon, hf]
  have hle := cls_add c
  have hthr : Nest.Throat (hang l).G (toLabel c p) (cls c true - 1) := by
    intro x y hxy
    have := hp.proper x y hxy; have := hp.lt x; have := hp.lt y
    simp only [toLabel]
    cases hx : c x <;> cases hy : c y <;> simp_all <;> omega
  have hroot : toLabel c p (hang l).root = 0 := by simp [toLabel, hc, e]
  obtain ⟨F, hF, h0⟩ := join_graceful (b := (hang l).root) (c := C.root) hp.isAlpha.1 hthr (by omega) hk
    (Or.inl (by omega))
  exact ⟨F, hF, (h0 (by omega)).trans hroot⟩

/-! ## Lemma 4: a leaf at an end position -/

/-- **Lemma 4.**  Hang a leaf `v` on the node `c` of `C`.  Then `v` can take position 0 exactly when `c` can take
position 0 in `C`. -/
theorem lemma4 {C : SimpleGraph W} {c : W} (hC : C.Connected) :
    0 ∈ depthSet (join (⊥ : SimpleGraph Unit) () C c) (.inl ()) ↔ 0 ∈ depthSet C c := by
  constructor
  · rintro ⟨k, p, h, h0⟩
    have hv : (join (⊥ : SimpleGraph Unit) () C c).Adj (.inl ()) (.inr c) := ⟨rfl, rfl⟩
    have hT := join_connected unit_connected hC () c
    have hcard : Fintype.card (Unit ⊕ W) = 1 + Fintype.card W := by rw [Fintype.card_sum, Fintype.card_unit]
    have hW : 0 < Fintype.card W := Fintype.card_pos_iff.2 ⟨c⟩
    -- a node in the class of `v` at position 0 is `v`
    have only : ∀ w, k (.inr w) = k (.inl ()) → 0 < p (.inr w) := by
      intro w hw
      rcases Nat.eq_zero_or_pos (p (.inr w)) with e | e
      · exact absurd (h.inj _ _ hw (e.trans h0.symm)) (by simp)
      · exact e
    -- the edge with sum 0 is `v c`
    have hc0 : p (.inr c) = 0 := by
      obtain ⟨x, y, hxy, e⟩ := h.sum_surj hT (t := 0) (by omega)
      have hne := h.proper x y hxy
      rcases x with x | x <;> rcases y with y | y
      · exact hxy.elim
      · obtain ⟨-, rfl⟩ := hxy; omega
      · obtain ⟨-, rfl⟩ := hxy; omega
      · have a := only x; have b := only y
        exfalso
        cases h1 : k (.inr x) <;> cases h2 : k (.inr y) <;> cases h3 : k (.inl ()) <;> simp_all
    let β := k (.inl ())
    let k' : W → Bool := fun w => k (.inr w)
    let p' : W → ℕ := fun w => if k (.inr w) = β then p (.inr w) - 1 else p (.inr w)
    have hcls : ∀ γ, cls k γ = (if γ = β then 1 else 0) + cls k' γ := by
      intro γ
      rw [cls_sum]; congr 1
      by_cases e : γ = β
      · subst e; simp [cls, β]
      · simp [cls, β, e, Ne.symm e]
    have hsum : ∀ x y, C.Adj x y → p' x + p' y + 1 = p (.inr x) + p (.inr y) := by
      intro x y hxy
      have hne := h.proper (.inr x) (.inr y) hxy
      have a := only x; have b := only y
      simp only [p', β]
      split_ifs with u v v
      · exact absurd (u.trans v.symm) hne
      · have := a u; omega
      · have := b v; omega
      · exact absurd ((Bool.eq_not.2 u).trans (Bool.eq_not.2 v).symm) hne
    refine ⟨k', p', ⟨fun x y hxy => h.proper (.inr x) (.inr y) hxy, fun w => ?_, fun x y hxy e => ?_, ?_⟩, ?_⟩
    · have := h.lt (.inr w); rw [hcls] at this
      have a := only w
      change (if k (.inr w) = β then p (.inr w) - 1 else p (.inr w)) < cls k' (k (.inr w))
      by_cases q : k (.inr w) = β
      · have := a q; rw [ite_eq_left q] at *; omega
      · rw [ite_eq_right q] at *; omega
    · have a := only x; have b := only y
      have : p (.inr x) = p (.inr y) := by
        simp only [p', k', β] at *
        rw [hxy] at e a
        split_ifs at e with q
        · have := a q; have := b q; omega
        · exact e
      exact Sum.inr_injective (h.inj _ _ hxy this)
    · intro x y x' y' hxy hxy' e
      have := h.sums (.inr x) (.inr y) (.inr x') (.inr y') hxy hxy'
        (by have := hsum x y hxy; have := hsum x' y' hxy'; omega)
      exact Sym2.map.injective Sum.inr_injective this
    · have := h.proper _ _ hv
      simp only [p', β, hc0]; split_ifs <;> rfl
  · intro h
    have := (corollary1 (b := ()) unit_connected hC ⟨_, _, unit_posAlpha, rfl⟩ h).1
    rwa [unit_posAlpha.proper.far_eq unit_connected, show cls (fun _ : Unit => true) true - 1 - 0 = 0 by
      simp [cls]] at this

end GT

#print axioms GT.corollary1
#print axioms GT.theoremJ
#print axioms GT.corollaryV_alpha
#print axioms GT.corollaryV
#print axioms GT.lemma4
#print axioms GT.theoremJ_full
