import Graceful.Shapes

/-!
# Koh–Tan–Rogers 1979, Chen–Lu–Yeh 1997, Huang–Kotzig–Rosa 1982

* K. M. Koh, T. Tan, D. G. Rogers, *Interlaced trees: a class of graceful trees*, Springer LNM 748 (1979) 65–78.
  Read: original (`notes/papers_read_5.md`).  Labels there are `1..n`, ours are one less; "interlaced" is α-labelled,
  and their size `s` of the class of the base is our `g + 1`.
* Chen, Lu, Yeh, *Operations of interlaced trees and graceful trees*, Southeast Asian Bull. Math. (1997) 337–348.
  Read: OCR text layer, formulas garbled (ledger row 181).
* C. Huang, A. Kotzig, A. Rosa, *Further results on tree labellings*, Utilitas Math. 21C (1982) 31–48.
  Read: library scan, pp. 31–42 and 44–47 as page images (ledger row 204).
-/

open SimpleGraph

namespace GT.Classical

/-- Koh–Tan–Rogers 1979, **Theorem 7** (pp. 70–71): lay the node of `C` with label 0 on the node of `X` with label
`g`, the last label of the low class.  [P] `Graceful/Gluing.lean`. -/
def KohTanRogers1979_Theorem7 : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] [DecidableEq W] (X : SimpleGraph V) (C : SimpleGraph W) (b : V) (c : W)
    (f : V → ℕ) (h : W → ℕ) (g : ℕ), IsGraceful X f → Nest.Throat X f g → g < Fintype.card V → f b = g →
    IsGraceful C h → h c = 0 →
    (∃ F, IsGraceful (glue X b C c) F) ∧ (IsAlpha C h → ∃ F, IsAlpha (glue X b C c) F)

/-- Koh–Tan–Rogers 1979, **Theorem 8** (p. 71).  Printed, labels from 1: (i) `θ₁(u₁) − θ₂(u₂) = s₁ < θ₁(u₁)` or
(ii) `n₂ + θ₁(u₁) − θ₂(u₂) = s₁ ≥ θ₁(u₁)`; then the join is graceful, and interlaced if `θ₂(u₂) ≤ s₂` in case (i),
`θ₂(u₂) > s₂` in case (ii).  `g < card` pins `g` down for a tree of one node; a normal reading of "size".  [P] `Graceful/Joining.lean`. -/
def KohTanRogers1979_Theorem8 : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (X : SimpleGraph V) (C : SimpleGraph W) (b : V) (c : W)
    (f : V → ℕ) (h : W → ℕ) (g k : ℕ),
    IsGraceful X f → Nest.Throat X f g → g < Fintype.card V →
    IsGraceful C h → Nest.Throat C h k → k < Fintype.card W →
    (f b = h c + (g + 1) → (∃ F, IsGraceful (join X b C c) F) ∧ (h c ≤ k → ∃ F, IsAlpha (join X b C c) F)) ∧
    (Fintype.card W + f b = h c + (g + 1) → f b ≤ g →
      (∃ F, IsGraceful (join X b C c) F) ∧ (k < h c → ∃ F, IsAlpha (join X b C c) F))

/-- Chen–Lu–Yeh 1997, **Theorem 1** (Construction J), in the note's words: `X` has an α-labelling in which `b` is `d`
steps from the gap that every edge crosses, `C` has a graceful labelling with `d` on `c`; then `X`, `C` and the edge
`b – c` are graceful.  The displayed formulas of the paper are garbled in our copy: wording ours.
[P] `Graceful/Joining.lean`. -/
def ChenLuYeh1997_Theorem1 : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (X : SimpleGraph V) (C : SimpleGraph W) (b : V) (c : W)
    (f : V → ℕ) (h : W → ℕ) (g : ℕ), IsGraceful X f → Nest.Throat X f g → g < Fintype.card V → IsGraceful C h →
    (f b + h c = g ∨ f b = g + 1 + h c) → ∃ F, IsGraceful (join X b C c) F

/-- Huang–Kotzig–Rosa 1982, **Lemma 2.1** (p. 32): glue at two nodes that both have 0.  α with graceful gives
graceful, α with α gives α.  [P] `Graceful/Gluing.lean`. -/
def HuangKotzigRosa1982_Lemma21 : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] [DecidableEq W] (X : SimpleGraph V) (C : SimpleGraph W) (b : V) (c : W)
    (f : V → ℕ) (h : W → ℕ), IsAlpha X f → f b = 0 → h c = 0 →
    (IsGraceful C h → ∃ F, IsGraceful (glue X b C c) F) ∧ (IsAlpha C h → ∃ F, IsAlpha (glue X b C c) F)

/-- Huang–Kotzig–Rosa 1982, **Theorem 2.5**: a tree with fewer than five leaves is graceful. -/
def HuangKotzigRosa1982_Theorem25 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → leaves T < 5 → ∃ f, IsGraceful T f

/-- Huang–Kotzig–Rosa 1982, **Theorem 3.2**: the double star with `r` and `s` leaves, every edge subdivided, has an
α-labelling exactly when `|r − s| ≤ 1`. -/
def HuangKotzigRosa1982_Theorem32 : Prop :=
  ∀ (r s : ℕ) [Fintype (doubleStar r s).edgeSet], 1 ≤ r → 1 ≤ s →
    ((∃ f, IsAlpha (subdivide (doubleStar r s)) f) ↔ r ≤ s + 1 ∧ s ≤ r + 1)

/-- Huang–Kotzig–Rosa 1982, **Theorem 3.3**: all degrees odd, number of nodes divisible by 4; put a node on every
edge: no α-labelling. -/
def HuangKotzigRosa1982_Theorem33 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) [Fintype T.edgeSet], T.IsTree → (∀ v, Odd (deg T v)) →
    4 ∣ Fintype.card V → ¬ ∃ f, IsAlpha (subdivide T) f

/-- Huang–Kotzig–Rosa 1982, **Theorem 4.1** (pp. 40–41): the same statement as Rosa 1967, Theorem 3; here first with
a printed proof.  [P] `Graceful/Diameter4.lean`. -/
def HuangKotzigRosa1982_Theorem41 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V), T.IsTree → T.diam = 4 → ¬ IsCaterpillar T → ¬ ∃ f, IsAlpha T f

/-- A centre `none` with `m` neighbours; neighbour `i` has `q i` leaves. -/
def leafStars {m : ℕ} (q : Fin m → ℕ) : SimpleGraph (Option (Σ i : Fin m, Option (Fin (q i)))) where
  Adj
    | none, some ⟨_, x⟩ => x = none
    | some ⟨_, x⟩, none => x = none
    | some ⟨i, x⟩, some ⟨j, y⟩ => i = j ∧ x.isNone ≠ y.isNone
    | none, none => False
  symm := ⟨by rintro (_ | ⟨i, x⟩) (_ | ⟨j, y⟩) h; exacts [h, h, h, ⟨h.1.symm, h.2.symm⟩]⟩
  loopless := ⟨by rintro (_ | ⟨i, x⟩) h; exacts [h, h.2 rfl]⟩

/-- Huang–Kotzig–Rosa 1982, **Theorem 4.2** (pp. 42–43).  Printed: "For any q1,q2,q3 at least 1 there exists a
beta-labelling of T(q1,q2,q3;0) with f(x) = 0."  WORDING TO CONFIRM: our notes lack the definition of `T(q1,q2,q3;0)`;
read here as centre `x` with three neighbours carrying `q1`, `q2`, `q3` leaves, and no leaf at `x`. -/
def HuangKotzigRosa1982_Theorem42 : Prop :=
  ∀ q : Fin 3 → ℕ, (∀ i, 1 ≤ q i) → CanCarry (leafStars q) none 0

/-- Huang–Kotzig–Rosa 1982, **Theorem 5.4** (p. 47) = Superdock Theorem 2.71.  Printed: "A tree T with at most four
vertices of one color has a beta-labelling." -/
def HuangKotzigRosa1982_Theorem54 : Prop :=
  ∀ (V : Type) [Fintype V] (T : SimpleGraph V) (c : V → Bool), T.IsTree → Proper T c → cls c true ≤ 4 →
    ∃ f, IsGraceful T f

end GT.Classical
