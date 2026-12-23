import Graceful.Classical.Kotzig
import Graceful.Classical.Gluing

/-!
# The joining rule: two trees and a new edge between nodes of equal depth

* `join_pos`: α + α (note, §2 (a); Kotzig 1973 via Cattell 2007, Lemma 3);
* `join_graceful`: α + graceful (note, §2 (b); Chen–Lu–Yeh 1997, Theorem 1);
* `kohTanRogers8`: the older form with labels.
No tree is needed: the graphs are arbitrary finite graphs.  `join_isTree`: two trees joined are a tree.
-/

open SimpleGraph Finset

namespace GT

variable {V W : Type} [Fintype V] [Fintype W]

/-! ## α + α, in positions -/

/-- Classes of the joined graph: `c` goes into the class opposite to `b`. -/
def joinClass (cX : V → Bool) (b : V) (cC : W → Bool) (c : W) : V ⊕ W → Bool
  | .inl v => cX v
  | .inr w => if cC w = cC c then !cX b else cX b

/-- Positions of the joined graph: `X` keeps its positions, those of `C` go up by the size of the class of `X` they
join. -/
def joinPos (cX : V → Bool) (pX : V → ℕ) (b : V) (cC : W → Bool) (pC : W → ℕ) (c : W) : V ⊕ W → ℕ
  | .inl v => pX v
  | .inr w => pC w + cls cX (joinClass cX b cC c (.inr w))

omit [Fintype V] [Fintype W] in
theorem joinClass_inr_iff (cX : V → Bool) (b : V) (cC : W → Bool) (c w w' : W) :
    joinClass cX b cC c (.inr w') = joinClass cX b cC c (.inr w) ↔ cC w' = cC w := by
  simp only [joinClass]
  cases cC w <;> cases cC w' <;> cases cC c <;> cases cX b <;> simp

theorem cls_sum (k : V ⊕ W → Bool) (β : Bool) :
    cls k β = cls (fun v => k (.inl v)) β + cls (fun w => k (.inr w)) β := by
  simp only [cls, card_filter, Fintype.sum_sum_type]

theorem cls_joinClass (cX : V → Bool) (b : V) (cC : W → Bool) (c w : W) :
    cls (joinClass cX b cC c) (joinClass cX b cC c (.inr w)) =
      cls cX (joinClass cX b cC c (.inr w)) + cls cC (cC w) := by
  rw [cls_sum]
  congr 1
  unfold cls; congr 1; ext w'
  simp only [mem_filter, mem_univ, true_and]
  exact joinClass_inr_iff cX b cC c w w'

/-- **Joining rule, α + α.**  If the depth of `b` in `X` (counted from the gap) is the position of `c` in `C`, the
joined graph has positions, and `b` keeps its own. -/
theorem join_pos {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} {cX : V → Bool} {pX : V → ℕ}
    {cC : W → Bool} {pC : W → ℕ} (hX : PosAlpha X cX pX) (hC : PosAlpha C cC pC)
    (hd : pX b + pC c + 1 = cls cX (cX b)) :
    PosAlpha (join X b C c) (joinClass cX b cC c) (joinPos cX pX b cC pC c) := by
  have hX' := cls_add' cX (cX b)
  have kc : joinClass cX b cC c (.inr c) = !cX b := by simp [joinClass]
  have opp : ∀ {x y}, C.Adj x y → joinClass cX b cC c (.inr y) = !joinClass cX b cC c (.inr x) := by
    intro x y h
    have := (joinClass_inr_iff cX b cC c x y).not.2 (hC.proper x y h).symm
    revert this
    generalize joinClass cX b cC c (.inr y) = u
    generalize joinClass cX b cC c (.inr x) = v
    cases u <;> cases v <;> simp
  have sC : ∀ {x y}, C.Adj x y → joinPos cX pX b cC pC c (.inr x) + joinPos cX pX b cC pC c (.inr y) =
      pC x + pC y + Fintype.card V := by
    intro x y h
    simp only [joinPos, opp h]
    have := cls_add' cX (joinClass cX b cC c (.inr x)); omega
  have sb : joinPos cX pX b cC pC c (.inl b) + joinPos cX pX b cC pC c (.inr c) + 1 = Fintype.card V := by
    simp only [joinPos, kc]; omega
  constructor
  · rintro (x | x) (y | y) h
    · exact hX.proper x y h
    · obtain ⟨rfl, rfl⟩ := h
      rw [kc]; simp [joinClass]
    · obtain ⟨rfl, rfl⟩ := h
      rw [kc]; simp [joinClass]
    · rw [opp h]; simp
  · rintro (v | w)
    · have := hX.lt v
      rw [cls_sum]; exact Nat.lt_add_right _ this
    · have := hC.lt w
      rw [cls_joinClass]; simp only [joinPos]; omega
  · have mixed : ∀ v w, joinClass cX b cC c (.inl v) = joinClass cX b cC c (.inr w) →
        joinPos cX pX b cC pC c (.inl v) ≠ joinPos cX pX b cC pC c (.inr w) := by
      intro v w h h'
      have := hX.lt v
      simp only [joinPos, ← h] at h'
      change pX v = pC w + cls cX (cX v) at h'
      omega
    rintro (v | v) (w | w) h h'
    · rw [hX.inj v w h h']
    · exact absurd h' (mixed v w h)
    · exact absurd h'.symm (mixed w v h.symm)
    · have e := (joinClass_inr_iff cX b cC c w v).1 h
      simp only [joinPos, h] at h'
      rw [hC.inj v w e (by omega)]
  · -- sums of `X` are below `|X| - 1`, the new edge has `|X| - 1`, those of `C` are at least `|X|`
    have cl : ∀ x y, (join X b C c).Adj x y →
        (∃ u v, X.Adj u v ∧ s(x, y) = s(.inl u, .inl v) ∧
          joinPos cX pX b cC pC c x + joinPos cX pX b cC pC c y = pX u + pX v ∧ pX u + pX v + 1 < Fintype.card V) ∨
        (s(x, y) = s(.inl b, .inr c) ∧
          joinPos cX pX b cC pC c x + joinPos cX pX b cC pC c y + 1 = Fintype.card V) ∨
        (∃ u v, C.Adj u v ∧ s(x, y) = s(.inr u, .inr v) ∧
          joinPos cX pX b cC pC c x + joinPos cX pX b cC pC c y = pC u + pC v + Fintype.card V) := by
      rintro (x | x) (y | y) h
      · exact .inl ⟨x, y, h, rfl, rfl, hX.sum_lt h⟩
      · obtain ⟨rfl, rfl⟩ := h; exact .inr (.inl ⟨rfl, sb⟩)
      · obtain ⟨rfl, rfl⟩ := h; exact .inr (.inl ⟨Sym2.eq_swap, by omega⟩)
      · exact .inr (.inr ⟨x, y, h, rfl, sC h⟩)
    intro x y x' y' h h' hs
    rcases cl x y h with ⟨u, v, a, e, s1, s2⟩ | ⟨e, s1⟩ | ⟨u, v, a, e, s1⟩ <;>
    rcases cl x' y' h' with ⟨u', v', a', e', s1', s2'⟩ | ⟨e', s1'⟩ | ⟨u', v', a', e', s1'⟩ <;>
    first
    | omega
    | (rw [e, e'])
    · have := hX.sums u v u' v' a a' (by omega)
      exact congrArg (Sym2.map Sum.inl) this
    · have := hC.sums u v u' v' a a' (by omega)
      exact congrArg (Sym2.map Sum.inr) this

/-- Kotzig 1973, via Cattell 2007, Lemma 3. -/
theorem kotzig_joining : Classical.Kotzig1973_joining := by
  intro V W _ _ X C b c cX pX cC pC hX hC hd
  have := hX.lt b
  exact ⟨_, _, join_pos hX hC (by simp only [negDepth, posDepth, flip] at hd; omega), rfl⟩

/-! ## α + graceful, in labels -/

/-- Open a gap of `m` labels after `g`. -/
def lift (g m x : ℕ) : ℕ := if x ≤ g then x else x + m

/-- The common construction.  `X` crosses the gap after `g`; put `C`, labelled by `h`, into the opened gap; the new
edge has length `|C|`. -/
theorem join_block {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} {f : V → ℕ} {h : W → ℕ} {g : ℕ}
    (hX : IsGraceful X f) (hg : Nest.Throat X f g) (hgn : g < Fintype.card V) (hC : IsGraceful C h)
    (hbc : ((lift g (Fintype.card W) (f b) : ℤ) - (g + 1 + h c : ℕ)).natAbs = Fintype.card W) :
    IsGraceful (join X b C c) (Sum.elim (fun v => lift g (Fintype.card W) (f v)) (fun w => g + 1 + h w)) := by
  obtain ⟨i1, l1, e1⟩ := hX
  obtain ⟨i2, l2, e2⟩ := hC
  refine ⟨?_, ?_, ?_⟩
  · rintro (x | x) (y | y) e
    · simp only [Sum.elim_inl, lift] at e
      rw [i1 (show f x = f y by split_ifs at e <;> omega)]
    · have := l2 y; simp only [Sum.elim_inl, Sum.elim_inr, lift] at e; split_ifs at e <;> omega
    · have := l2 x; simp only [Sum.elim_inl, Sum.elim_inr, lift] at e; split_ifs at e <;> omega
    · simp only [Sum.elim_inr] at e; rw [i2 (show h x = h y by omega)]
  · rw [Fintype.card_sum]
    rintro (x | x)
    · have := l1 x; simp only [Sum.elim_inl, lift]; split_ifs <;> omega
    · have := l2 x; simp only [Sum.elim_inr]; omega
  · have cl : ∀ x y, (join X b C c).Adj x y → ∀ F : V ⊕ W → ℕ,
        F = Sum.elim (fun v => lift g (Fintype.card W) (f v)) (fun w => g + 1 + h w) →
        (∃ u v, X.Adj u v ∧ s(x, y) = s(.inl u, .inl v) ∧
          ((F x : ℤ) - F y).natAbs = ((f u : ℤ) - f v).natAbs + Fintype.card W ∧ 0 < ((f u : ℤ) - f v).natAbs) ∨
        (s(x, y) = s(.inl b, .inr c) ∧ ((F x : ℤ) - F y).natAbs = Fintype.card W) ∨
        (∃ u v, C.Adj u v ∧ s(x, y) = s(.inr u, .inr v) ∧
          ((F x : ℤ) - F y).natAbs = ((h u : ℤ) - h v).natAbs ∧ ((h u : ℤ) - h v).natAbs < Fintype.card W) := by
      rintro (x | x) (y | y) a F rfl
      · refine .inl ⟨x, y, a, rfl, ?_⟩
        have := hg x y a
        simp only [Sum.elim_inl, lift]; split_ifs <;> omega
      · obtain ⟨rfl, rfl⟩ := a; exact .inr (.inl ⟨rfl, hbc⟩)
      · obtain ⟨rfl, rfl⟩ := a
        refine .inr (.inl ⟨Sym2.eq_swap, ?_⟩)
        simp only [Sum.elim_inl, Sum.elim_inr]; omega
      · refine .inr (.inr ⟨x, y, a, rfl, ?_⟩)
        have := l2 x; have := l2 y
        simp only [Sum.elim_inr]; omega
    intro x y x' y' a a' hs
    rcases cl x y a _ rfl with ⟨u, v, a, e, s1, s2⟩ | ⟨e, s1⟩ | ⟨u, v, a, e, s1, s2⟩ <;>
    rcases cl x' y' a' _ rfl with ⟨u', v', a', e', s1', s2'⟩ | ⟨e', s1'⟩ | ⟨u', v', a', e', s1', s2'⟩ <;>
    first
    | omega
    | (rw [e, e'])
    · have := e1 u v u' v' a a' (by omega)
      exact congrArg (Sym2.map Sum.inl) this
    · have := e2 u v u' v' a a' (by omega)
      exact congrArg (Sym2.map Sum.inr) this

/-- The complement `n - 1 - h` of a graceful labelling is graceful (Classical). -/
theorem IsGraceful.compl {G : SimpleGraph W} {h : W → ℕ} (hh : IsGraceful G h) :
    IsGraceful G (fun w => Fintype.card W - 1 - h w) := by
  obtain ⟨i, l, e⟩ := hh
  refine ⟨fun x y hxy => i ?_, fun x => ?_, fun a b c d hab hcd hs => e a b c d hab hcd ?_⟩
  · have := l x; have := l y; dsimp only at hxy; omega
  · have := l x; dsimp only; omega
  · have := l a; have := l b; have := l c; have := l d; dsimp only at hs; omega

/-- **Joining rule, α + graceful** (note, §2 (b)).  `b` is `d` steps from the gap in `X` (on either side), `c` has
label `d` in `C`.  If `b` is on the low side it keeps its label. -/
theorem join_graceful {X : SimpleGraph V} {C : SimpleGraph W} {b : V} {c : W} {f : V → ℕ} {h : W → ℕ} {g : ℕ}
    (hX : IsGraceful X f) (hg : Nest.Throat X f g) (hgn : g < Fintype.card V) (hC : IsGraceful C h)
    (hd : f b + h c = g ∨ f b = g + 1 + h c) :
    ∃ F, IsGraceful (join X b C c) F ∧ (f b ≤ g → F (.inl b) = f b) := by
  have := hC.2.1 c
  rcases hd with hd | hd
  · refine ⟨_, join_block hX hg hgn (IsGraceful.compl hC) ?_, fun hb => by simp [lift, hb]⟩
    simp only [lift]; split_ifs <;> omega
  · refine ⟨_, join_block hX hg hgn hC ?_, fun hb => by simp [lift, hb]⟩
    simp only [lift]; split_ifs <;> omega

/-- Chen–Lu–Yeh 1997, Theorem 1. -/
theorem chenLuYeh1 : Classical.ChenLuYeh1997_Theorem1 := by
  intro V W _ _ X C b c f h g hX hg hgn hC hd
  obtain ⟨F, hF, -⟩ := join_graceful hX hg hgn hC hd
  exact ⟨F, hF⟩

/-- Koh–Tan–Rogers 1979, Theorem 8. -/
theorem kohTanRogers8 : Classical.KohTanRogers1979_Theorem8 := by
  intro V W _ _ X C b c f h g k hX hg hgn hC hk hkn
  have hc := hC.2.1 c
  have thr : ∀ (_ : (lift g (Fintype.card W) (f b) ≤ g + 1 + k ∧ g + 1 + k < g + 1 + h c) ∨
      (g + 1 + h c ≤ g + 1 + k ∧ g + 1 + k < lift g (Fintype.card W) (f b))),
      Nest.Throat (join X b C c)
        (Sum.elim (fun v => lift g (Fintype.card W) (f v)) (fun w => g + 1 + h w)) (g + 1 + k) := by
    rintro hb (x | x) (y | y) a
    · have := hg x y a; simp only [Sum.elim_inl, lift]; split_ifs <;> omega
    · obtain ⟨rfl, rfl⟩ := a; exact hb
    · obtain ⟨rfl, rfl⟩ := a; exact hb.symm
    · have := hk x y a; simp only [Sum.elim_inr]; omega
  constructor
  · intro hd
    have G := join_block (b := b) (c := c) hX hg hgn hC (by simp only [lift]; split_ifs <;> omega)
    exact ⟨⟨_, G⟩, fun hh => ⟨_, G, _, thr (by simp only [lift]; split_ifs <;> omega)⟩⟩
  · intro hd hb
    have G := join_block (b := b) (c := c) hX hg hgn hC (by simp only [lift]; split_ifs; omega)
    exact ⟨⟨_, G⟩, fun hh => ⟨_, G, _, thr (by simp only [lift]; split_ifs; omega)⟩⟩

/-! ## The joined graph is a tree -/

omit [Fintype V] [Fintype W] in
theorem join_connected {X : SimpleGraph V} {C : SimpleGraph W} (hX : X.Connected) (hC : C.Connected) (b : V) (c : W) :
    (join X b C c).Connected := by
  let φ : X →g join X b C c := ⟨Sum.inl, fun h => h⟩
  let ψ : C →g join X b C c := ⟨Sum.inr, fun h => h⟩
  refine (connected_iff_exists_forall_reachable _).2 ⟨.inl b, ?_⟩
  rintro (v | w)
  · exact (hX.preconnected b v).map φ
  · have : (join X b C c).Adj (.inl b) (.inr c) := ⟨rfl, rfl⟩
    exact this.reachable.trans ((hC.preconnected c w).map ψ)

/-- Two trees joined by an edge are a tree. -/
theorem join_isTree {X : SimpleGraph V} {C : SimpleGraph W} (hX : X.IsTree) (hC : C.IsTree) (b : V) (c : W) :
    (join X b C c).IsTree := by
  classical
  have hcon := join_connected hX.1 hC.1 b c
  rw [isTree_iff_connected_and_card] at hX hC ⊢
  refine ⟨hcon, ?_⟩
  have h1 := hcon.card_vert_le_card_edgeSet_add_one
  have hsub : (join X b C c).edgeSet ⊆
      Sym2.map Sum.inl '' X.edgeSet ∪ Sym2.map Sum.inr '' C.edgeSet ∪ {s(.inl b, .inr c)} := by
    intro e he
    induction e with | _ x y
    rcases x with x | x <;> rcases y with y | y
    · exact .inl (.inl ⟨s(x, y), he, rfl⟩)
    · obtain ⟨rfl, rfl⟩ := he; exact .inr rfl
    · obtain ⟨rfl, rfl⟩ := he; exact .inr Sym2.eq_swap
    · exact .inl (.inr ⟨s(x, y), he, rfl⟩)
  have h2 := Set.ncard_le_ncard hsub (Set.toFinite _)
  have h3 := Set.ncard_union_le (Sym2.map Sum.inl '' X.edgeSet ∪ Sym2.map Sum.inr '' C.edgeSet)
    {(s(.inl b, .inr c) : Sym2 (V ⊕ W))}
  have h4 := Set.ncard_union_le (Sym2.map (Sum.inl : V → V ⊕ W) '' X.edgeSet) (Sym2.map Sum.inr '' C.edgeSet)
  have h5 := Set.ncard_image_le (f := Sym2.map (Sum.inl : V → V ⊕ W)) (Set.toFinite X.edgeSet)
  have h6 := Set.ncard_image_le (f := Sym2.map (Sum.inr : W → V ⊕ W)) (Set.toFinite C.edgeSet)
  rw [Set.ncard_singleton] at h3
  have h7 := hX.2
  have h8 := hC.2
  rw [Nat.card_coe_set_eq] at h1 h7 h8 ⊢
  rw [Nat.card_sum] at *
  omega

end GT

#print axioms GT.kotzig_joining
#print axioms GT.chenLuYeh1
#print axioms GT.kohTanRogers8
#print axioms GT.join_isTree
#print axioms GT.join_pos
#print axioms GT.join_graceful
