import Mathlib.Combinatorics.SimpleGraph.Acyclic
import Mathlib.Combinatorics.SimpleGraph.Metric
import Mathlib.Combinatorics.SimpleGraph.Diam
import Mathlib.Combinatorics.SimpleGraph.Connectivity.Finite
import Mathlib.Combinatorics.SimpleGraph.Coloring.Constructions
import Mathlib.Data.Fintype.Card
import GTCStatement
import Nest

/-!
# Definitions for the classical library

Graceful labelling is **not** defined here: it is `IsGraceful` of `GTCStatement.lean`, and "a gap with every arc
above it" is `Nest.Throat` of `Nest.lean`.  This file adds the α-labelling in two forms, proves them equivalent
(`isAlpha_iff_exists_pos`), and defines depth, depth set, full, single-edge move, caterpillar.
How to read each definition: `lean/README.md`, "How to read the definitions of the classical library".
-/

open SimpleGraph Finset

namespace GT

variable {V : Type} [Fintype V]

/-! ## α-labelling, threshold form (Rosa 1967) -/

/-- `f` is an α-labelling: it is graceful, and some `g` separates the two ends of every edge
(one end has label at most `g`, the other more). -/
def IsAlpha (G : SimpleGraph V) (f : V → ℕ) : Prop :=
  IsGraceful G f ∧ ∃ g, Nest.Throat G f g

/-! ## The two classes, and the position form (note, §1 (1)) -/

/-- `c` splits the nodes into two classes with every edge between them. -/
def Proper (G : SimpleGraph V) (c : V → Bool) : Prop := ∀ a b, G.Adj a b → c a ≠ c b

/-- The number of nodes in class `b`. -/
def cls (c : V → Bool) (b : Bool) : ℕ := (univ.filter fun v => c v = b).card

/-- `p` gives the *positions* of an α-labelling with classes `c`: in each class the positions are
`0, …, size - 1`, once each, and the sums `p x + p y` over the edges `xy` are all different.
(They then are `0, …, n - 2`, once each: `PosAlpha.sum_lt` and counting.) -/
structure PosAlpha (G : SimpleGraph V) (c : V → Bool) (p : V → ℕ) : Prop where
  proper : Proper G c
  lt : ∀ v, p v < cls c (c v)
  inj : ∀ v w, c v = c w → p v = p w → v = w
  sums : ∀ a b a' b', G.Adj a b → G.Adj a' b' → p a + p b = p a' + p b' → s(a, b) = s(a', b')

/-- The label that goes with a position: `p v` in the low class (`c v = true`), `n - 1 - p v` in the high one. -/
def toLabel (c : V → Bool) (p : V → ℕ) (v : V) : ℕ := if c v then p v else Fintype.card V - 1 - p v

/-- Far end and near end of a class: `t ↦ size - 1 - t`. -/
def flip (c : V → Bool) (p : V → ℕ) (v : V) : ℕ := cls c (c v) - 1 - p v

theorem cls_add (c : V → Bool) : cls c true + cls c false = Fintype.card V := by
  have := Finset.card_filter_add_card_filter_not (s := (univ : Finset V)) (fun v => c v = true)
  simpa [cls] using this

theorem cls_add' (c : V → Bool) (b : Bool) : cls c b + cls c (!b) = Fintype.card V := by
  have := cls_add c
  cases b <;> simp <;> omega

theorem cls_not (c : V → Bool) (b : Bool) : cls (fun v => !c v) b = cls c (!b) := by
  unfold cls; congr 1; ext v; cases b <;> simp

theorem PosAlpha.sum_lt {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) {a b : V}
    (hab : G.Adj a b) : p a + p b + 1 < Fintype.card V := by
  have h1 := h.lt a
  have h2 := h.lt b
  have h3 := h.proper a b hab
  have h4 := cls_add' c (c a)
  have : c b = !c a := by cases h : c a <;> cases h' : c b <;> simp_all
  rw [this] at h2; omega

/-- Exchanging the names of the classes changes nothing. -/
theorem PosAlpha.swap {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) :
    PosAlpha G (fun v => !c v) p where
  proper a b hab := by have := h.proper a b hab; simpa using this
  lt v := by rw [cls_not]; simpa using h.lt v
  inj v w hc hp := h.inj v w (by simpa using hc) hp
  sums := h.sums

/-- **Reversal** (Classical, "inside out", Koh–Rogers–Tan): `t ↦ size - 1 - t` in both classes. -/
theorem PosAlpha.flip {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) :
    PosAlpha G c (flip c p) where
  proper := h.proper
  lt v := by have := h.lt v; simp only [GT.flip]; omega
  inj v w hc hp := by
    have h1 := h.lt v; have h2 := h.lt w
    simp only [GT.flip] at hp
    rw [← hc] at hp h2
    exact h.inj v w hc (by omega)
  sums a b a' b' hab hab' hs := by
    refine h.sums a b a' b' hab hab' ?_
    have e : ∀ {x y}, G.Adj x y → GT.flip c p x + GT.flip c p y + (p x + p y) + 2 = Fintype.card V := by
      intro x y hxy
      have h1 := h.lt x; have h2 := h.lt y
      have h3 : c y = !c x := by
        have := h.proper x y hxy
        cases h : c x <;> cases h' : c y <;> simp_all
      have h4 := cls_add' c (c x)
      rw [h3] at h2
      simp only [GT.flip, h3]; omega
    have := e hab; have := e hab'; omega

/-- From positions to labels. -/
theorem PosAlpha.isAlpha {G : SimpleGraph V} {c : V → Bool} {p : V → ℕ} (h : PosAlpha G c p) :
    IsAlpha G (toLabel c p) := by
  have key : ∀ v, (c v = true ∧ toLabel c p v = p v ∧ p v < cls c true) ∨
      (c v = false ∧ toLabel c p v + p v + 1 = Fintype.card V ∧ p v < cls c false) := by
    intro v
    have h1 := h.lt v
    have h2 := cls_add c
    cases hc : c v <;> rw [hc] at h1 <;> simp [toLabel, hc] <;> omega
  have h2 := cls_add c
  refine ⟨⟨?_, ?_, ?_⟩, cls c true - 1, ?_⟩
  · intro v w e
    rcases key v with ⟨a, b, d⟩ | ⟨a, b, d⟩ <;> rcases key w with ⟨a', b', d'⟩ | ⟨a', b', d'⟩
    · exact h.inj v w (by rw [a, a']) (by omega)
    · omega
    · omega
    · exact h.inj v w (by rw [a, a']) (by omega)
  · intro v; rcases key v with ⟨a, b, d⟩ | ⟨a, b, d⟩ <;> omega
  · intro a b a' b' hab hab' e
    apply h.sums a b a' b' hab hab'
    have h3 := h.sum_lt hab; have h4 := h.sum_lt hab'
    have h5 := h.proper a b hab; have h6 := h.proper a' b' hab'
    rcases key a with ⟨x1, x2, x3⟩ | ⟨x1, x2, x3⟩ <;> rcases key b with ⟨y1, y2, y3⟩ | ⟨y1, y2, y3⟩ <;>
    rcases key a' with ⟨z1, z2, z3⟩ | ⟨z1, z2, z3⟩ <;> rcases key b' with ⟨w1, w2, w3⟩ | ⟨w1, w2, w3⟩ <;>
    first
    | exact absurd (x1.trans y1.symm) h5
    | exact absurd (z1.trans w1.symm) h6
    | omega
  · intro a b hab
    have h5 := h.proper a b hab
    rcases key a with ⟨x1, x2, x3⟩ | ⟨x1, x2, x3⟩ <;> rcases key b with ⟨y1, y2, y3⟩ | ⟨y1, y2, y3⟩
    · exact absurd (x1.trans y1.symm) h5
    · omega
    · omega
    · exact absurd (x1.trans y1.symm) h5

/-- From labels to positions: with a gap `g` that every edge crosses, the low class is `{v | f v ≤ g}`. -/
theorem IsAlpha.posAlpha {G : SimpleGraph V} {f : V → ℕ} {g : ℕ} (hf : IsGraceful G f) (hg : Nest.Throat G f g) :
    PosAlpha G (fun v => decide (f v ≤ g)) (fun v => if f v ≤ g then f v else Fintype.card V - 1 - f v) := by
  obtain ⟨hinj, hlt, hlen⟩ := hf
  have hsurj : univ.image f = range (Fintype.card V) := by
    apply Finset.eq_of_subset_of_card_le
    · intro x hx; obtain ⟨v, -, rfl⟩ := mem_image.1 hx; exact mem_range.2 (hlt v)
    · rw [card_image_of_injective _ hinj, card_range, card_univ]
  have hlow : cls (fun v => decide (f v ≤ g)) true = min (g + 1) (Fintype.card V) := by
    unfold cls
    rw [← card_image_of_injective _ hinj]
    have : (univ.filter fun v => decide (f v ≤ g) = true).image f = range (min (g + 1) (Fintype.card V)) := by
      ext x
      simp only [mem_image, mem_filter, mem_univ, true_and, decide_eq_true_eq, mem_range]
      constructor
      · rintro ⟨v, hv, rfl⟩; have := hlt v; omega
      · intro hx
        have : x ∈ univ.image f := by rw [hsurj, mem_range]; omega
        obtain ⟨v, -, rfl⟩ := mem_image.1 this
        exact ⟨v, by omega, rfl⟩
    rw [this, card_range]
  have hadd := cls_add (fun v => decide (f v ≤ g))
  constructor
  · intro a b hab
    have := hg a b hab
    simp only [ne_eq, decide_eq_decide]; omega
  · intro v
    have := hlt v
    by_cases h : f v ≤ g
    · simp only [h, decide_true, ite_true, hlow]; omega
    · simp only [h, decide_false, ite_false]; omega
  · intro v w hc hp
    have := hlt v; have := hlt w
    simp only [decide_eq_decide] at hc
    apply hinj
    split_ifs at hp <;> omega
  · intro a b a' b' hab hab' hs
    apply hlen a b a' b' hab hab'
    have := hg a b hab; have := hg a' b' hab'
    have := hlt a; have := hlt b; have := hlt a'; have := hlt b'
    split_ifs at hs <;> omega

/-- **The two forms agree** (any finite graph): a graph has an α-labelling in Rosa's sense exactly when it has
positions as in the note. -/
theorem exists_isAlpha_iff {G : SimpleGraph V} : (∃ f, IsAlpha G f) ↔ ∃ c p, PosAlpha G c p :=
  ⟨fun ⟨_, hf, _, hg⟩ => ⟨_, _, IsAlpha.posAlpha hf hg⟩, fun ⟨_, _, h⟩ => ⟨_, h.isAlpha⟩⟩

/-- The sharper form, labelling by labelling: `f` is an α-labelling exactly when it comes from positions. -/
theorem isAlpha_iff_exists_pos {G : SimpleGraph V} {f : V → ℕ} :
    IsAlpha G f ↔ ∃ c p, PosAlpha G c p ∧ toLabel c p = f := by
  constructor
  · rintro ⟨hf, g, hg⟩
    refine ⟨_, _, IsAlpha.posAlpha hf hg, ?_⟩
    funext v
    have := hf.2.1 v
    by_cases h : f v ≤ g <;> simp [toLabel, h]; omega
  · rintro ⟨c, p, h, rfl⟩; exact h.isAlpha

/-! ## Depth, depth set, full -/

/-- Positive depth of a node (our reading of Cattell 2007, Def. 5, after Kotzig 1973): its position. -/
def posDepth (p : V → ℕ) (v : V) : ℕ := p v

/-- Negative depth: the position counted from the other end of the class.  The note calls this "depth".
Cattell's Definition 5 prints `m - i` (`m` the size of the class) for the node of position `i`; Example 4 uses
`m - 1 - i`.  Repaired here to `m - 1 - i`, which keeps depths inside `0, …, m - 1` and depth sets symmetric. -/
def negDepth (c : V → Bool) (p : V → ℕ) (v : V) : ℕ := flip c p v

/-- The depth set `D(v)` (Kotzig 1973, via Superdock Def. 2.6 and Cattell Def. 6): all positions of `v` over all
α-labellings. -/
def depthSet (G : SimpleGraph V) (v : V) : Set ℕ := {t | ∃ c p, PosAlpha G c p ∧ p v = t}

open Classical in
/-- Number of nodes at even distance from `v`, `v` included. -/
noncomputable def far (G : SimpleGraph V) (v : V) : ℕ := (univ.filter fun w => Even (G.dist v w)).card

/-- The rest. -/
noncomputable def near (G : SimpleGraph V) (v : V) : ℕ := Fintype.card V - far G v

/-- `(G, v)` is full (Cattell: "complete depth set"): every position of its class occurs at `v`. -/
def Full (G : SimpleGraph V) (v : V) : Prop := ∀ t < far G v, t ∈ depthSet G v

omit [Fintype V] in
theorem Proper.iff_even {G : SimpleGraph V} {c : V → Bool} (hc : Proper G c) (hG : G.Connected) (v w : V) :
    c w = c v ↔ Even (G.dist v w) := by
  obtain ⟨p, hp⟩ := hG.exists_walk_length_eq_dist v w
  rw [← hp]
  have := (Coloring.mk c (fun {a b} h => hc a b h)).even_length_iff_congr p
  rw [this]
  change c w = c v ↔ (c v = true ↔ c w = true)
  cases c v <;> cases c w <;> simp

/-- In a connected graph the class of `v` has `far G v` nodes, whatever the two classes are called. -/
theorem Proper.far_eq {G : SimpleGraph V} {c : V → Bool} (hc : Proper G c) (hG : G.Connected) (v : V) :
    far G v = cls c (c v) := by
  classical
  unfold far cls
  congr 1; ext w; simp [hc.iff_even hG v w]

theorem Proper.near_eq {G : SimpleGraph V} {c : V → Bool} (hc : Proper G c) (hG : G.Connected) (v : V) :
    near G v = cls c (!c v) := by
  have := cls_add' c (c v)
  rw [near, hc.far_eq hG]; omega

/-- `D(v)` lies in `{0, …, far - 1}`. -/
theorem depthSet_lt {G : SimpleGraph V} (hG : G.Connected) {v : V} {t : ℕ} (h : t ∈ depthSet G v) :
    t < far G v := by
  obtain ⟨c, p, h, rfl⟩ := h
  rw [h.proper.far_eq hG]; exact h.lt v

/-- `D(v)` is symmetric (Classical). -/
theorem depthSet_symm {G : SimpleGraph V} (hG : G.Connected) {v : V} {t : ℕ} (h : t ∈ depthSet G v) :
    far G v - 1 - t ∈ depthSet G v := by
  obtain ⟨c, p, h, rfl⟩ := h
  exact ⟨c, flip c p, h.flip, by rw [h.proper.far_eq hG]; rfl⟩

/-- Labels and positions: if `t ∈ D(v)`, some α-labelling gives `v` the label `t`, and one the label `n - 1 - t`. -/
theorem exists_label_of_mem_depthSet {G : SimpleGraph V} {v : V} {t : ℕ} (h : t ∈ depthSet G v) :
    (∃ f, IsAlpha G f ∧ f v = t) ∧ ∃ f, IsAlpha G f ∧ f v = Fintype.card V - 1 - t := by
  obtain ⟨c, p, h, rfl⟩ := h
  cases hc : c v
  · exact ⟨⟨_, h.swap.isAlpha, by simp [toLabel, hc]⟩, _, h.isAlpha, by simp [toLabel, hc]⟩
  · exact ⟨⟨_, h.isAlpha, by simp [toLabel, hc]⟩, _, h.swap.isAlpha, by simp [toLabel, hc]⟩

/-! ## Shapes -/

/-- A caterpillar: a tree with a path such that every node is on the path or joined to a node of it. -/
def IsCaterpillar (G : SimpleGraph V) : Prop :=
  G.IsTree ∧ ∃ (u v : V) (p : G.Walk u v), p.IsPath ∧ ∀ w, w ∈ p.support ∨ ∃ x ∈ p.support, G.Adj w x

/-- `v` can carry `k` in a graceful labelling. -/
def CanCarry (G : SimpleGraph V) (v : V) (k : ℕ) : Prop := ∃ f, IsGraceful G f ∧ f v = k

/-! ## The single-edge move (Kotzig 1984) -/

/-- A gracefully labelled tree on `n` nodes; a node is its label. -/
def LabTree {n : ℕ} (G : SimpleGraph (Fin n)) : Prop := G.IsTree ∧ IsGraceful G Fin.val

/-- One single-edge move (Kotzig's σ-transformation): both are gracefully labelled trees on the same labels, and
`H` is `G` with one edge taken out and one other edge put in.  (The two edges then have the same length.) -/
def Move {n : ℕ} (G H : SimpleGraph (Fin n)) : Prop :=
  LabTree G ∧ LabTree H ∧ ∃ e e', e ∈ G.edgeSet ∧ e' ∉ G.edgeSet ∧ H.edgeSet = insert e' (G.edgeSet \ {e})

/-! ## Computable versions: everything finite is decidable, so small cases go through `decide` -/

section Computable
variable [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]

instance (f : V → ℕ) : Decidable (IsGraceful G f) := by
  unfold IsGraceful Function.Injective; infer_instance

instance (f : V → ℕ) (g : ℕ) : Decidable (Nest.Throat G f g) := by unfold Nest.Throat; infer_instance

omit [DecidableEq V] [DecidableRel G.Adj] in
/-- It is enough to look for the gap below `n`. -/
theorem isAlpha_iff_bounded (f : V → ℕ) :
    IsAlpha G f ↔ IsGraceful G f ∧ ∃ g < Fintype.card V + 1, Nest.Throat G f g := by
  constructor
  · rintro ⟨h, g, hg⟩
    refine ⟨h, min g (Fintype.card V), by omega, fun a b hab => ?_⟩
    have := hg a b hab; have := h.2.1 a; have := h.2.1 b; omega
  · rintro ⟨h, g, -, hg⟩; exact ⟨h, g, hg⟩

instance (f : V → ℕ) : Decidable (IsAlpha G f) := decidable_of_iff' _ (isAlpha_iff_bounded G f)

instance (c : V → Bool) : Decidable (Proper G c) := by unfold Proper; infer_instance

instance (c : V → Bool) (p : V → ℕ) : Decidable (PosAlpha G c p) :=
  decidable_of_iff (Proper G c ∧ (∀ v, p v < cls c (c v)) ∧ (∀ v w, c v = c w → p v = p w → v = w) ∧
    ∀ a b a' b', G.Adj a b → G.Adj a' b' → p a + p b = p a' + p b' → s(a, b) = s(a', b'))
    ⟨fun ⟨a, b, c, d⟩ => ⟨a, b, c, d⟩, fun h => ⟨h.proper, h.lt, h.inj, h.sums⟩⟩

instance : Decidable G.IsTree := decidable_of_iff' _ (by
  rw [isTree_iff_connected_and_card, Nat.card_eq_fintype_card (α := V), Nat.card_eq_fintype_card])

end Computable

/-- The graph on the labels `0..n-1` with a given edge list. -/
def ofList (n : ℕ) (E : List (ℕ × ℕ)) : SimpleGraph (Fin n) where
  Adj a b := a ≠ b ∧ ((a.1, b.1) ∈ E ∨ (b.1, a.1) ∈ E)
  symm := ⟨fun _ _ h => ⟨h.1.symm, h.2.symm⟩⟩
  loopless := ⟨fun _ h => h.1 rfl⟩

instance (n : ℕ) (E : List (ℕ × ℕ)) : DecidableRel (ofList n E).Adj := fun a b => by
  unfold ofList; infer_instance

end GT
