import Std.Data.HashSet
import Std.Data.HashSet.Lemmas
import ThreeSteps.Join

/-!
# Checking rows and the automaton made from them

`verify L s` accepts a labelled stretch and returns what it is, `(p, w, q)`; `verify_sound` says that it is then a
block (and, if it starts with the cap, a built word).  The automaton `Auto` is *not* trusted however it was made:
`autoOK` enumerates every `(word, place)` it accepts from each start and looks each one up among the verified rows.
-/

namespace ThreeSteps

open List

def verify (L : Letters) (s : Stretch) : Option (Nat × List Nat × Nat) :=
  let w := s.map fun v => L.findIdx fun b => (shape v).isPerm b
  match s.getLast? with
  | none => none
  | some v =>
    let q := size (lastCol s) s - (v.x + 1)
    if IsSum s ∧ Spells L s w ∧ v.x + q + 1 = size (lastCol s) s then some (headX s, w, q) else none

theorem verify_sound {L s p w q} (h : verify L s = some (p, w, q)) :
    Blk L p w q ∧ ∀ w', w = 0 :: w' → Done L w' q := by
  unfold verify at h
  split at h
  · simp at h
  · rename_i v hv
    simp only at h
    split at h
    · rename_i hc
      obtain ⟨h1, h2, h3⟩ := hc
      simp only [Option.some.injEq, Prod.mk.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      refine ⟨⟨s, h1, h2, rfl, v, hv, h3⟩, fun w' hw => ?_⟩
      exact ⟨s, h1, hw ▸ h2, v, hv, h3⟩
    · simp at h

/-! ## The automaton -/

structure ANode where
  /-- places on which a word may end here (bit mask) -/
  fin : Nat
  /-- `ch[l]` is the next node on letter `l`, plus one; `0` for none -/
  ch : Array Nat
deriving Inhabited

structure Auto where
  nodes : Array ANode
  /-- `roots[p]`: the start node of the blocks whose first spine node has number `p` -/
  roots : Array Nat
  /-- the start node of the capped stretches -/
  troot : Nat

def fin (D : Array ANode) (n : Nat) : Nat := D[n]!.fin

def child (D : Array ANode) (n l : Nat) : Option Nat :=
  let c := D[n]!.ch.getD l 0
  if c = 0 then none else some (c - 1)

def Accepts (D : Array ANode) : Nat → List Nat → Nat → Prop
  | n, [], q => (fin D n).testBit q = true
  | n, l :: z, q => ∃ c, child D n l = some c ∧ Accepts D c z q

/-- The places in a bit mask (places are below 32). -/
def bits (Q : Nat) : List Nat := (range 32).filter fun q => Q.testBit q

theorem mem_bits {Q q : Nat} : q ∈ bits Q ↔ q < 32 ∧ Q.testBit q = true := by
  simp [bits]

def enum (D : Array ANode) (k : Nat) : Nat → Nat → List (List Nat × Nat)
  | 0, n => (bits (fin D n)).map fun q => ([], q)
  | fuel + 1, n =>
    ((bits (fin D n)).map fun q => ([], q)) ++
      (range k).flatMap fun l =>
        match child D n l with
        | none => []
        | some c => (enum D k fuel c).map fun e => (l :: e.1, e.2)

/-- Every node has at most `k` letters, its children come before it, its places are below 32. -/
def shapeOK (D : Array ANode) (k : Nat) : Bool :=
  (range D.size).all fun n =>
    decide (D[n]!.ch.size ≤ k) && decide (fin D n < 2 ^ 32) &&
    (range k).all fun l => match child D n l with | none => true | some c => decide (c < n)

theorem default_fin : (default : ANode).fin = 0 := rfl
theorem default_ch : (default : ANode).ch = #[] := rfl

theorem node_oob (D : Array ANode) (n : Nat) (h : ¬ n < D.size) : D[n]! = default := by
  simp [Array.getElem!_eq_getD, Array.getD, h]

theorem shape_at {D k n} (h : shapeOK D k = true) :
    D[n]!.ch.size ≤ k ∧ fin D n < 2 ^ 32 ∧ ∀ l c, child D n l = some c → c < n := by
  by_cases hn : n < D.size
  · simp only [shapeOK, all_eq_true, mem_range, Bool.and_eq_true, decide_eq_true_eq] at h
    obtain ⟨⟨h1, h2⟩, h3⟩ := h n hn
    refine ⟨h1, h2, fun l c hc => ?_⟩
    have hl : l < k := by
      apply Classical.byContradiction; intro hl
      have : D[n]!.ch.getD l 0 = 0 := by
        rw [Array.getD]; simp only [dif_neg (show ¬ l < D[n]!.ch.size by omega)]
      simp [child, this] at hc
    have := h3 l hl
    rw [hc] at this; simpa using this
  · have := node_oob D n hn
    refine ⟨by simp [this, default_ch], by simp [fin, this, default_fin], fun l c hc => ?_⟩
    simp [child, this, default_ch] at hc

theorem accepts_enum {D k} (h : shapeOK D k = true) :
    ∀ fuel n z q, n ≤ fuel → Accepts D n z q → (z, q) ∈ enum D k fuel n := by
  intro fuel
  have base : ∀ n q, (fin D n).testBit q = true → q < 32 := by
    intro n q hq
    have h2 := (shape_at (n := n) h).2.1
    apply Classical.byContradiction; intro hq'
    have : fin D n < 2 ^ q := Nat.lt_of_lt_of_le h2 (Nat.pow_le_pow_right (by omega) (by omega))
    rw [Nat.testBit_lt_two_pow this] at hq; cases hq
  induction fuel with
  | zero =>
    intro n z q hn ha
    cases z with
    | nil => simp only [enum, mem_map]; exact ⟨q, mem_bits.2 ⟨base n q ha, ha⟩, rfl⟩
    | cons l z =>
      obtain ⟨c, hc, -⟩ := ha
      have := (shape_at (n := n) h).2.2 l c hc; omega
  | succ fuel ih =>
    intro n z q hn ha
    cases z with
    | nil =>
      simp only [enum, mem_append, mem_map]
      exact Or.inl ⟨q, mem_bits.2 ⟨base n q ha, ha⟩, rfl⟩
    | cons l z =>
      obtain ⟨c, hc, ha⟩ := ha
      have h3 := (shape_at (n := n) h).2.2 l c hc
      have hl : l < k := by
        apply Classical.byContradiction; intro hl
        have h1 := (shape_at (n := n) h).1
        have : D[n]!.ch.getD l 0 = 0 := by
          rw [Array.getD]; simp only [dif_neg (show ¬ l < D[n]!.ch.size by omega)]
        simp [child, this] at hc
      simp only [enum, mem_append, mem_flatMap, mem_range]
      refine Or.inr ⟨l, hl, ?_⟩
      rw [hc]
      simp only [mem_map]
      exact ⟨(z, q), ih c z q (by omega) ha, rfl⟩

/-- The rows: labelled stretches, `true` for the capped ones. -/
abbrev Rows := List (Bool × Stretch)

/-- All blocks the rows give: each stretch that is not capped as it is, and every stretch turned round. -/
def blkList (L : Letters) (turn : Stretch → Stretch) (rows : Rows) : List (Nat × List Nat × Nat) :=
  rows.filterMap (fun r => if r.1 then none else verify L r.2) ++
  rows.filterMap (fun r => verify L (turn r.2))

def doneList (L : Letters) (rows : Rows) : List (List Nat × Nat) :=
  rows.filterMap fun r =>
    if r.1 then
      match verify L r.2 with
      | some (_, 0 :: w, q) => some (w, q)
      | _ => none
    else none

theorem blkList_sound {L turn rows p w q} (h : (p, w, q) ∈ blkList L turn rows) : Blk L p w q := by
  simp only [blkList, mem_append, mem_filterMap] at h
  rcases h with ⟨r, -, hr⟩ | ⟨r, -, hr⟩
  · split at hr
    · simp at hr
    · exact (verify_sound hr).1
  · exact (verify_sound hr).1

theorem doneList_sound {L rows w q} (h : (w, q) ∈ doneList L rows) : Done L w q := by
  simp only [doneList, mem_filterMap] at h
  obtain ⟨r, -, hr⟩ := h
  split at hr
  · split at hr
    · rename_i p w' q' hv
      simp only [Option.some.injEq, Prod.mk.injEq] at hr
      obtain ⟨rfl, rfl⟩ := hr
      exact (verify_sound hv).2 _ rfl
    · simp at hr
  · simp at hr

def autoOK (L : Letters) (turn : Stretch → Stretch) (rows : Rows) (A : Auto) : Bool :=
  let blks := Std.HashSet.ofList (blkList L turn rows)
  let dones := Std.HashSet.ofList (doneList L rows)
  shapeOK A.nodes L.length &&
  ((range A.roots.size).all fun p =>
    (enum A.nodes L.length A.roots[p]! A.roots[p]!).all fun e => blks.contains (p, e.1, e.2)) &&
  ((enum A.nodes L.length A.troot A.troot).all fun e => dones.contains e)

/-- What the walk needs to know about the automaton. -/
structure Sound (L : Letters) (A : Auto) : Prop where
  blk : ∀ p z q, p < A.roots.size → Accepts A.nodes A.roots[p]! z q → Blk L p z q
  done : ∀ z q, Accepts A.nodes A.troot z q → Done L z q

theorem autoOK_sound {L turn rows A} (h : autoOK L turn rows A = true) : Sound L A := by
  simp only [autoOK, Bool.and_eq_true, all_eq_true, mem_range] at h
  obtain ⟨⟨hs, hr⟩, ht⟩ := h
  constructor
  · intro p z q hp ha
    have := hr p hp _ (accepts_enum hs _ _ _ _ (Nat.le_refl _) ha)
    rw [Std.HashSet.contains_ofList, contains_iff_mem] at this
    exact blkList_sound this
  · intro z q ha
    have := ht _ (accepts_enum hs _ _ _ _ (Nat.le_refl _) ha)
    rw [Std.HashSet.contains_ofList, contains_iff_mem] at this
    exact doneList_sound this

end ThreeSteps
