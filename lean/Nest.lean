import Mathlib.Combinatorics.SimpleGraph.Acyclic
import Mathlib.Data.Set.Card
import GTCStatement

/-!
# The nest: any number of legs of 2 on one node (README §38, src/tips/WRITEUP.md §1)

`H` is a graph with a graceful labelling `f` on `0..n`.  `g` is a throat: every edge joins a label `≤ g` to a
label `> g`.  `q` is a node beside the throat (depth 0) or one slot away from it (depth 1).
`hang H q K` is `H` with `K` new paths `q - first i - second i`.  The new labelling keeps every old label `≤ g`,
raises every old label `> g` by `2K`, and puts the new nodes on `g+1..g+2K` as nested pairs.
-/

open SimpleGraph Set

namespace Nest

variable {V : Type}

/-- The length of an edge: the difference of its two labels. -/
def edgeLen (f : V → ℕ) : Sym2 V → ℕ :=
  Sym2.lift ⟨fun a b => ((f a : ℤ) - f b).natAbs, fun a b => by dsimp only; omega⟩

@[simp] theorem edgeLen_mk (f : V → ℕ) (a b : V) :
    edgeLen f s(a, b) = ((f a : ℤ) - f b).natAbs := rfl

/-- `f` is graceful on `0..n`: the labels are `0..n`, each once, and the edge lengths are `1..n`, each once. -/
structure Graceful (G : SimpleGraph V) (f : V → ℕ) (n : ℕ) : Prop where
  /-- each of `0..n` is the label of exactly one node -/
  labels : BijOn f univ (Iic n)
  /-- each of `1..n` is the length of exactly one edge -/
  lengths : BijOn (edgeLen f) G.edgeSet (Icc 1 n)

/-- `g` is a throat: every edge joins a label at most `g` to a label greater than `g`. -/
def Throat (G : SimpleGraph V) (f : V → ℕ) (g : ℕ) : Prop :=
  ∀ a b, G.Adj a b → (f a ≤ g ∧ g < f b) ∨ (f b ≤ g ∧ g < f a)

/-- `H` with `K` new paths of 2 nodes on `q`: `(i, false)` is the first node of leg `i` (joined to `q`),
`(i, true)` is the second (joined to the first). -/
def hang (H : SimpleGraph V) (q : V) (K : ℕ) : SimpleGraph (V ⊕ Fin K × Bool) where
  Adj
    | .inl a, .inl b => H.Adj a b
    | .inl a, .inr (_, c) => a = q ∧ c = false
    | .inr (_, c), .inl a => a = q ∧ c = false
    | .inr (i, c), .inr (j, d) => i = j ∧ c ≠ d
  symm := ⟨by
    rintro (a | ⟨i, c⟩) (b | ⟨j, d⟩) h
    · exact H.adj_symm h
    · exact h
    · exact h
    · exact ⟨h.1.symm, h.2.symm⟩⟩
  loopless := ⟨by
    rintro (a | ⟨i, c⟩) h
    · exact H.loopless.irrefl a h
    · exact h.2 rfl⟩

/-- Old labels: at most `g` stay, greater than `g` go up by `2K`. -/
def raise (g K x : ℕ) : ℕ := if x ≤ g then x else x + 2 * K

/-- A labelling of `hang H q K` from an old labelling and a placement `N` of the new nodes. -/
def fill (f : V → ℕ) (g K : ℕ) (N : Fin K × Bool → ℕ) : V ⊕ Fin K × Bool → ℕ
  | .inl a => raise g K (f a)
  | .inr x => N x

/-- The length of the edge that ends in a new node (the edge to `q`, or the edge inside the leg). -/
def newLen (q' : ℕ) {K : ℕ} (N : Fin K × Bool → ℕ) : Fin K × Bool → ℕ
  | (i, false) => ((q' : ℤ) - N (i, false)).natAbs
  | (i, true) => ((N (i, false) : ℤ) - N (i, true)).natAbs

/-- The edges of `hang`: old ones, and one for each new node. -/
theorem mem_edges {H : SimpleGraph V} {q : V} {K : ℕ} (e : Sym2 (V ⊕ Fin K × Bool)) :
    e ∈ (hang H q K).edgeSet ↔
      (∃ a b, H.Adj a b ∧ e = s(.inl a, .inl b)) ∨
      (∃ i, e = s(.inl q, .inr (i, false))) ∨ (∃ i, e = s(.inr (i, false), .inr (i, true))) := by
  constructor
  · induction e with | _ x y
    rcases x with a | ⟨i, _ | _⟩ <;> rcases y with b | ⟨j, _ | _⟩ <;> intro h <;>
      simp [hang] at h ⊢ <;> grind
  · rintro (⟨a, b, h, rfl⟩ | ⟨i, rfl⟩ | ⟨i, rfl⟩) <;> simp [hang]
    exact h

/-- **Any filling works.**  If the new nodes take the slots `g+1..g+2K` once each and the new edges have the
lengths `1..2K` once each, the whole labelling is graceful.  (`q` may be at any depth, on either side.) -/
theorem fill_graceful {H : SimpleGraph V} {f : V → ℕ} {n g K : ℕ} (hf : Graceful H f n)
    (hT : Throat H f g) (hg : g ≤ n) (q : V) (N : Fin K × Bool → ℕ)
    (hN : BijOn N univ (Ioc g (g + 2 * K)))
    (hL : BijOn (newLen (raise g K (f q)) N) univ (Icc 1 (2 * K))) :
    Graceful (hang H q K) (fill f g K N) (n + 2 * K) := by
  have hold : ∀ a b, H.Adj a b → edgeLen (fill f g K N) s(.inl a, .inl b) = edgeLen f s(a, b) + 2 * K := by
    intro a b h
    have := hT a b h
    simp only [edgeLen_mk, fill, raise]
    split_ifs <;> omega
  have hq : ∀ i, edgeLen (fill f g K N) s(.inl q, .inr (i, false)) = newLen (raise g K (f q)) N (i, false) :=
    fun _ => rfl
  have hi : ∀ i, edgeLen (fill f g K N) s(.inr (i, false), .inr (i, true)) =
      newLen (raise g K (f q)) N (i, true) := fun _ => rfl
  have h1 : ∀ x, 1 ≤ newLen (raise g K (f q)) N x ∧ newLen (raise g K (f q)) N x ≤ 2 * K :=
    fun x => hL.mapsTo (mem_univ x)
  have h2 : ∀ a b, H.Adj a b → 1 ≤ edgeLen f s(a, b) ∧ edgeLen f s(a, b) ≤ n :=
    fun a b h => hf.lengths.mapsTo (show s(a, b) ∈ H.edgeSet from h)
  have h3 : ∀ x, g < N x ∧ N x ≤ g + 2 * K := fun x => hN.mapsTo (mem_univ x)
  have h4 : ∀ a, f a ≤ n := fun a => hf.labels.mapsTo (mem_univ a)
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · rintro (a | x) -
    · have := h4 a
      simp only [fill, raise, mem_Iic]; split_ifs <;> omega
    · have := h3 x
      simp only [fill, mem_Iic]; omega
  · rintro (a | x) - (b | y) - h
    · have : f a = f b := by simp only [fill, raise] at h; split_ifs at h <;> omega
      rw [hf.labels.injOn (mem_univ a) (mem_univ b) this]
    · have := h3 y; simp only [fill, raise] at h; split_ifs at h <;> omega
    · have := h3 x; simp only [fill, raise] at h; split_ifs at h <;> omega
    · rw [hN.injOn (mem_univ x) (mem_univ y) h]
  · intro z hz
    simp only [mem_Iic] at hz
    by_cases c1 : z ≤ g
    · obtain ⟨a, -, ha⟩ := hf.labels.surjOn (show z ∈ Iic n by simp only [mem_Iic]; omega)
      exact ⟨.inl a, mem_univ _, by simp only [fill, raise]; split_ifs <;> omega⟩
    · by_cases c2 : z ≤ g + 2 * K
      · obtain ⟨x, -, hx⟩ := hN.surjOn (show z ∈ Ioc g (g + 2 * K) from ⟨by omega, c2⟩)
        exact ⟨.inr x, mem_univ _, hx⟩
      · obtain ⟨a, -, ha⟩ := hf.labels.surjOn (show z - 2 * K ∈ Iic n by simp only [mem_Iic]; omega)
        exact ⟨.inl a, mem_univ _, by simp only [fill, raise]; split_ifs <;> omega⟩
  · intro e he
    rcases (mem_edges e).1 he with ⟨a, b, h, rfl⟩ | ⟨i, rfl⟩ | ⟨i, rfl⟩
    · have := h2 a b h; rw [hold a b h, mem_Icc]; omega
    · have := h1 (i, false); rw [hq, mem_Icc]; omega
    · have := h1 (i, true); rw [hi, mem_Icc]; omega
  · intro e he e' he' hee
    have key : ∀ x y, newLen (raise g K (f q)) N x = newLen (raise g K (f q)) N y → x = y :=
      fun x y h => hL.injOn (mem_univ x) (mem_univ y) h
    rcases (mem_edges e).1 he with ⟨a, b, h, rfl⟩ | ⟨i, rfl⟩ | ⟨i, rfl⟩ <;>
      rcases (mem_edges e').1 he' with ⟨a', b', h', rfl⟩ | ⟨j, rfl⟩ | ⟨j, rfl⟩
    · rw [hold a b h, hold a' b' h'] at hee
      have := hf.lengths.injOn (show s(a, b) ∈ H.edgeSet from h) (show s(a', b') ∈ H.edgeSet from h')
        (by omega)
      have := congrArg (Sym2.map (Sum.inl : V → V ⊕ Fin K × Bool)) this
      simpa using this
    · rw [hold a b h, hq] at hee; have := h1 (j, false); have := h2 a b h; omega
    · rw [hold a b h, hi] at hee; have := h1 (j, true); have := h2 a b h; omega
    · rw [hold a' b' h', hq] at hee; have := h1 (i, false); have := h2 a' b' h'; omega
    · rw [hq, hq] at hee; have := key _ _ hee; simp_all
    · rw [hq, hi] at hee; have := key _ _ hee; simp_all
    · rw [hold a' b' h', hi] at hee; have := h1 (i, true); have := h2 a' b' h'; omega
    · rw [hi, hq] at hee; have := key _ _ hee; simp_all
    · rw [hi, hi] at hee; have := key _ _ hee; simp_all
  · intro z hz
    rw [mem_Icc] at hz
    by_cases c : z ≤ 2 * K
    · obtain ⟨⟨i, c⟩, -, hx⟩ := hL.surjOn (show z ∈ Icc 1 (2 * K) from ⟨hz.1, c⟩)
      cases c
      · exact ⟨_, (mem_edges _).2 (.inr (.inl ⟨i, rfl⟩)), hx⟩
      · exact ⟨_, (mem_edges _).2 (.inr (.inr ⟨i, rfl⟩)), hx⟩
    · obtain ⟨e, he, hx⟩ := hf.lengths.surjOn (show z - 2 * K ∈ Icc 1 n by rw [mem_Icc]; omega)
      induction e with | _ a b
      exact ⟨_, (mem_edges _).2 (.inl ⟨a, b, he, rfl⟩), by rw [hold a b he, hx]; omega⟩

/-- The nest, `q` on label `g - t` (below the throat, depth `t`).  Leg `i = 0..K-1`: first node at distance
`2(i+1)` from `q`; the two nodes of a leg lie at distances from `q` that add up to `2K + 2t + 1`. -/
def nestBelow (g t K : ℕ) : Fin K × Bool → ℕ
  | (i, false) => g - t + 2 * (i + 1)
  | (i, true) => g - t + (2 * K + 2 * t + 1 - 2 * (i + 1))

/-- The mirror picture, `q` on label `g + 1 + t` (above the throat, depth `t`); its new label is `g+1+t+2K`. -/
def nestAbove (g t K : ℕ) : Fin K × Bool → ℕ
  | (i, false) => g + 1 + t + 2 * K - 2 * (i + 1)
  | (i, true) => g + 1 + t + 2 * K - (2 * K + 2 * t + 1 - 2 * (i + 1))

theorem nestBelow_slots {g t K : ℕ} (ht : t ≤ 1) (htg : t ≤ g) :
    BijOn (nestBelow g t K) univ (Ioc g (g + 2 * K)) := by
  refine ⟨?_, ?_, ?_⟩
  · rintro ⟨i, _ | _⟩ - <;> simp only [nestBelow, mem_Ioc] <;> omega
  · rintro ⟨i, _ | _⟩ - ⟨j, _ | _⟩ - h <;> simp only [nestBelow] at h <;>
      first | (exfalso; omega) | (have : i = j := by omega
                                  rw [this])
  · rintro z ⟨h1, h2⟩
    by_cases c : (z - (g - t)) % 2 = 0
    · exact ⟨(⟨(z - (g - t)) / 2 - 1, by omega⟩, false), mem_univ _, by simp only [nestBelow]; omega⟩
    · exact ⟨(⟨(2 * K + 2 * t + 1 - (z - (g - t))) / 2 - 1, by omega⟩, true), mem_univ _,
        by simp only [nestBelow]; omega⟩

theorem nestBelow_lengths {g t K : ℕ} (ht : t ≤ 1) :
    BijOn (newLen (raise g K (g - t)) (nestBelow g t K)) univ (Icc 1 (2 * K)) := by
  have hr : raise g K (g - t) = g - t := by simp [raise]
  rw [hr]
  refine ⟨?_, ?_, ?_⟩
  · rintro ⟨i, _ | _⟩ - <;> simp only [newLen, nestBelow, mem_Icc] <;> omega
  · rintro ⟨i, _ | _⟩ - ⟨j, _ | _⟩ - h <;> simp only [newLen, nestBelow] at h <;>
      first | (exfalso; omega) | (have : i = j := by omega
                                  rw [this])
  · rintro z ⟨h1, h2⟩
    by_cases c : z % 2 = 0
    · exact ⟨(⟨z / 2 - 1, by omega⟩, false), mem_univ _, by simp only [newLen, nestBelow]; omega⟩
    · by_cases d : (2 * K + 2 * t + 1 + z) % 4 = 0
      · exact ⟨(⟨(2 * K + 2 * t + 1 + z) / 4 - 1, by omega⟩, true), mem_univ _,
          by simp only [newLen, nestBelow]; omega⟩
      · exact ⟨(⟨(2 * K + 2 * t + 1 - z) / 4 - 1, by omega⟩, true), mem_univ _,
          by simp only [newLen, nestBelow]; omega⟩

theorem nestAbove_slots {g t K : ℕ} (ht : t ≤ 1) :
    BijOn (nestAbove g t K) univ (Ioc g (g + 2 * K)) := by
  refine ⟨?_, ?_, ?_⟩
  · rintro ⟨i, _ | _⟩ - <;> simp only [nestAbove, mem_Ioc] <;> omega
  · rintro ⟨i, _ | _⟩ - ⟨j, _ | _⟩ - h <;> simp only [nestAbove] at h <;>
      first | (exfalso; omega) | (have : i = j := by omega
                                  rw [this])
  · rintro z ⟨h1, h2⟩
    by_cases c : (g + 1 + t + 2 * K - z) % 2 = 0
    · exact ⟨(⟨(g + 1 + t + 2 * K - z) / 2 - 1, by omega⟩, false), mem_univ _,
        by simp only [nestAbove]; omega⟩
    · exact ⟨(⟨(2 * K + 2 * t + 1 - (g + 1 + t + 2 * K - z)) / 2 - 1, by omega⟩, true), mem_univ _,
        by simp only [nestAbove]; omega⟩

theorem nestAbove_lengths {g t K : ℕ} (ht : t ≤ 1) :
    BijOn (newLen (raise g K (g + 1 + t)) (nestAbove g t K)) univ (Icc 1 (2 * K)) := by
  have hr : raise g K (g + 1 + t) = g + 1 + t + 2 * K := by
    simp only [raise]; split_ifs <;> omega
  rw [hr]
  refine ⟨?_, ?_, ?_⟩
  · rintro ⟨i, _ | _⟩ - <;> simp only [newLen, nestAbove, mem_Icc] <;> omega
  · rintro ⟨i, _ | _⟩ - ⟨j, _ | _⟩ - h <;> simp only [newLen, nestAbove] at h <;>
      first | (exfalso; omega) | (have : i = j := by omega
                                  rw [this])
  · rintro z ⟨h1, h2⟩
    by_cases c : z % 2 = 0
    · exact ⟨(⟨z / 2 - 1, by omega⟩, false), mem_univ _, by simp only [newLen, nestAbove]; omega⟩
    · by_cases d : (2 * K + 2 * t + 1 + z) % 4 = 0
      · exact ⟨(⟨(2 * K + 2 * t + 1 + z) / 4 - 1, by omega⟩, true), mem_univ _,
          by simp only [newLen, nestAbove]; omega⟩
      · exact ⟨(⟨(2 * K + 2 * t + 1 - z) / 4 - 1, by omega⟩, true), mem_univ _,
          by simp only [newLen, nestAbove]; omega⟩

/-- **The nest**, `q` at depth `t = 0` or `1` below the throat (`f q + t = g`), every `K`. -/
theorem nest_below {H : SimpleGraph V} {f : V → ℕ} {n g t : ℕ} (hf : Graceful H f n) (hT : Throat H f g)
    (hg : g ≤ n) (ht : t ≤ 1) {q : V} (hq : f q + t = g) (K : ℕ) :
    Graceful (hang H q K) (fill f g K (nestBelow g t K)) (n + 2 * K) := by
  apply fill_graceful hf hT hg q _ (nestBelow_slots ht (by omega))
  rw [show f q = g - t by omega]
  exact nestBelow_lengths ht

/-- **The nest**, `q` at depth `t = 0` or `1` above the throat (`f q = g + 1 + t`), every `K`. -/
theorem nest_above {H : SimpleGraph V} {f : V → ℕ} {n g t : ℕ} (hf : Graceful H f n) (hT : Throat H f g)
    (ht : t ≤ 1) {q : V} (hq : f q = g + 1 + t) (K : ℕ) :
    Graceful (hang H q K) (fill f g K (nestAbove g t K)) (n + 2 * K) := by
  have h4 : f q ≤ n := hf.labels.mapsTo (mem_univ q)
  apply fill_graceful hf hT (by omega) q _ (nestAbove_slots ht)
  rw [hq]
  exact nestAbove_lengths ht

/-! ### Trees -/

theorem hang_connected {H : SimpleGraph V} (hH : H.Connected) (q : V) (K : ℕ) : (hang H q K).Connected := by
  let φ : H →g hang H q K := ⟨Sum.inl, fun h => h⟩
  have h1 : ∀ i, (hang H q K).Reachable (.inl q) (.inr (i, false)) :=
    fun i => Adj.reachable (show (hang H q K).Adj _ _ from ⟨rfl, rfl⟩)
  have h2 : ∀ i, (hang H q K).Reachable (.inr (i, false)) (.inr (i, true)) :=
    fun i => Adj.reachable (show (hang H q K).Adj _ _ from ⟨rfl, by simp⟩)
  have h3 : ∀ x, (hang H q K).Reachable (.inl q) x := by
    rintro (a | ⟨i, _ | _⟩)
    · exact (hH.preconnected q a).map φ
    · exact h1 i
    · exact (h1 i).trans (h2 i)
  have : Nonempty (V ⊕ Fin K × Bool) := ⟨.inl q⟩
  exact ⟨fun x y => (h3 x).symm.trans (h3 y)⟩

theorem Graceful.card {G : SimpleGraph V} {f : V → ℕ} {n : ℕ} (h : Graceful G f n) : Nat.card V = n + 1 := by
  have := h.labels.ncard_eq
  rw [ncard_univ] at this
  rw [this, ← Finset.coe_Iic, ncard_coe_finset, Nat.card_Iic]

theorem Graceful.card_edges {G : SimpleGraph V} {f : V → ℕ} {n : ℕ} (h : Graceful G f n) :
    Nat.card G.edgeSet = n := by
  have := h.lengths.ncard_eq
  rw [← Finset.coe_Icc, ncard_coe_finset, Nat.card_Icc] at this
  rw [Nat.card_coe_set_eq]; omega

/-- A connected graph with a graceful labelling on `0..n` is a tree (`n` edges on `n+1` nodes). -/
theorem Graceful.isTree {G : SimpleGraph V} {f : V → ℕ} {n : ℕ} (h : Graceful G f n) (hc : G.Connected) :
    G.IsTree := by
  have : Finite V := Nat.finite_of_card_ne_zero (by rw [h.card]; omega)
  exact isTree_iff_connected_and_card.2 ⟨hc, by rw [h.card_edges, h.card]⟩

/-- For a tree, `Graceful` with `n` = number of nodes - 1 is the project's `IsGraceful` (GTCStatement.lean). -/
theorem isGraceful_iff [Fintype V] {G : SimpleGraph V} (hG : G.IsTree) (f : V → ℕ) :
    IsGraceful G f ↔ Graceful G f (Fintype.card V - 1) := by
  have hpos : 0 < Fintype.card V := Fintype.card_pos_iff.2 hG.1.nonempty
  constructor
  · rintro ⟨hinj, hlt, hlen⟩
    have m1 : MapsTo f univ (Iic (Fintype.card V - 1)) := fun a _ => by
      have := hlt a; simp only [mem_Iic]; omega
    have i1 : InjOn f univ := hinj.injOn
    have m2 : MapsTo (edgeLen f) G.edgeSet (Icc 1 (Fintype.card V - 1)) := by
      intro e he
      induction e with | _ a b
      have := hlt a; have := hlt b
      have : f a ≠ f b := fun h => G.ne_of_adj he (hinj h)
      simp only [edgeLen_mk, mem_Icc]; omega
    have i2 : InjOn (edgeLen f) G.edgeSet := by
      intro e he e' he' h
      induction e with | _ a b
      induction e' with | _ c d
      exact hlen a b c d he he' h
    have c2 : G.edgeSet.ncard + 1 = Fintype.card V := by
      have := (isTree_iff_connected_and_card.1 hG).2
      rwa [Nat.card_coe_set_eq, Nat.card_eq_fintype_card] at this
    refine ⟨⟨m1, i1, ?_⟩, ⟨m2, i2, ?_⟩⟩
    · apply (Set.eq_of_subset_of_ncard_le m1.image_subset ?_ (finite_Iic _)).ge
      rw [i1.ncard_image, ncard_univ, Nat.card_eq_fintype_card, ← Finset.coe_Iic, ncard_coe_finset,
        Nat.card_Iic]; omega
    · apply (Set.eq_of_subset_of_ncard_le m2.image_subset ?_ (finite_Icc _ _)).ge
      rw [i2.ncard_image, ← Finset.coe_Icc, ncard_coe_finset, Nat.card_Icc]; omega
  · intro h
    refine ⟨fun a b hab => h.labels.injOn (mem_univ a) (mem_univ b) hab, fun a => ?_, ?_⟩
    · have : f a ≤ _ := h.labels.mapsTo (mem_univ a)
      omega
    · intro a b c d hab hcd hh
      exact h.lengths.injOn (show s(a, b) ∈ G.edgeSet from hab) (show s(c, d) ∈ G.edgeSet from hcd) hh

/-- **The nest for trees, depth 0, in the project's own terms.**  `H` a tree with a graceful labelling `f`,
`g` a throat, `q` the node labelled `g`.  For every `K` the tree with `K` paths of 2 nodes hung on `q` has a
graceful labelling `F` that keeps the labels at most `g`, raises the others by `2K`, and puts leg `i` on
`g + 2(i+1)` (joined to `q`) and `g + 2K - 1 - 2i`. -/
theorem nest_tree [Fintype V] {H : SimpleGraph V} (hH : H.IsTree) {f : V → ℕ} (hf : IsGraceful H f) {g : ℕ}
    (hT : Throat H f g) {q : V} (hq : f q = g) (K : ℕ) :
    (hang H q K).IsTree ∧ ∃ F : V ⊕ Fin K × Bool → ℕ, IsGraceful (hang H q K) F ∧
      (∀ a, f a ≤ g → F (.inl a) = f a) ∧ (∀ a, g < f a → F (.inl a) = f a + 2 * K) ∧
      (∀ i : Fin K, F (.inr (i, false)) = g + 2 * (i + 1) ∧ F (.inr (i, true)) = g + (2 * K - 1 - 2 * i)) := by
  have h := (isGraceful_iff hH f).1 hf
  have h4 : f q ≤ _ := h.labels.mapsTo (mem_univ q)
  have h' := nest_below h hT (by omega) (Nat.zero_le 1) (q := q) (by omega) K
  have ht := h'.isTree (hang_connected hH.1 q K)
  refine ⟨ht, fill f g K (nestBelow g 0 K), (isGraceful_iff ht _).2 ?_, ?_, ?_, ?_⟩
  · have e : Fintype.card (V ⊕ Fin K × Bool) - 1 = Fintype.card V - 1 + 2 * K := by
      have := h'.card; rw [Nat.card_eq_fintype_card] at this; omega
    rw [e]; exact h'
  · intro a ha; simp [fill, raise, ha]
  · intro a ha; simp [fill, raise, Nat.not_le.2 ha]
  · intro i; simp only [fill, nestBelow]; omega

/-- **The nest for trees, depth 0 or 1, either side of the throat.**  `v` on label 0 stays there. -/
theorem nest_tree_depth_le_one [Fintype V] {H : SimpleGraph V} (hH : H.IsTree) {f : V → ℕ}
    (hf : IsGraceful H f) {g : ℕ} (hg : g < Fintype.card V) (hT : Throat H f g) {q : V}
    (hq : f q = g ∨ f q + 1 = g ∨ f q = g + 1 ∨ f q = g + 2) (K : ℕ) :
    (hang H q K).IsTree ∧ ∃ F : V ⊕ Fin K × Bool → ℕ, IsGraceful (hang H q K) F ∧
      (∀ a, f a ≤ g → F (.inl a) = f a) ∧ (∀ a, g < f a → F (.inl a) = f a + 2 * K) := by
  have h := (isGraceful_iff hH f).1 hf
  obtain ⟨N, h'⟩ : ∃ N, Graceful (hang H q K) (fill f g K N) (Fintype.card V - 1 + 2 * K) := by
    rcases hq with hq | hq | hq | hq
    · exact ⟨_, nest_below h hT (by omega) (Nat.zero_le 1) (q := q) (by omega) K⟩
    · exact ⟨_, nest_below h hT (by omega) (le_refl 1) (q := q) (by omega) K⟩
    · exact ⟨_, nest_above h hT (Nat.zero_le 1) (q := q) (by omega) K⟩
    · exact ⟨_, nest_above h hT (le_refl 1) (q := q) (by omega) K⟩
  have ht := h'.isTree (hang_connected hH.1 q K)
  refine ⟨ht, fill f g K N, (isGraceful_iff ht _).2 ?_, ?_, ?_⟩
  · have e : Fintype.card (V ⊕ Fin K × Bool) - 1 = Fintype.card V - 1 + 2 * K := by
      have := h'.card; rw [Nat.card_eq_fintype_card] at this; omega
    rw [e]; exact h'
  · intro a ha; simp [fill, raise, ha]
  · intro a ha; simp [fill, raise, Nat.not_le.2 ha]

/-- Small example (the hypotheses can be met): one edge with labels 0, 1, throat 0, `q` on 0.  With 3 legs of 2
hung on `q` the result is a graceful tree on `0..7`. -/
example : ∃ F, Graceful (hang (⊤ : SimpleGraph (Fin 2)) 0 3) F 7 := by
  have hf : Graceful (⊤ : SimpleGraph (Fin 2)) (fun x => x.val) 1 := by
    refine (isGraceful_iff (V := Fin 2) (f := fun x => x.val) ?_).1 ⟨Fin.val_injective, fun x => by simp; omega, by decide⟩
    refine isTree_iff_connected_and_card.2 ⟨connected_top, ?_⟩
    rw [Nat.card_eq_fintype_card, Nat.card_eq_fintype_card]; decide
  exact ⟨_, nest_below hf (g := 0) (by unfold Throat; decide) (by omega) (Nat.zero_le 1) (q := 0) rfl 3⟩

end Nest

#print axioms Nest.nest_below
#print axioms Nest.nest_above
#print axioms Nest.nest_tree
#print axioms Nest.nest_tree_depth_le_one
