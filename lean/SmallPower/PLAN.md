# Lean plan: every tree, error below every power of n

Page: [`small_power_B_31dec.md`](../../notes/proofs/small_power_B_31dec.md), with the repairs of the
[fresh reader](../../notes/proofs/small_power_fresh_31dec.md). Brief:
[`2026-12-31_lean_every_tree.md`](../../notes/briefs/2026-12-31_lean_every_tree.md).

## The final statement

`len f d` is `Nearly.len` (the distance between the numbers at the two ends of the edge `d`).

```lean
def lam (n : ℕ) : ℝ := Real.logb 2 n
def expo (D : ℕ) : ℕ := (2 * D + 2) * (2 ^ (D + 2) + 1)

/-- Theorem 1. -/
def SmallPowerStatement : Prop :=
  ∃ K : ℝ, 0 < K ∧ ∀ (V : Type) [Fintype V] (G : SimpleGraph V), G.IsTree → 2 ≤ Fintype.card V →
    ∀ D : ℕ, 1 ≤ D → ∃ f : V ≃ Fin (Fintype.card V),
      let l := (G.edgeSet.toFinite.toFinset.val.map (len f)).sort (· ≤ ·)
      ∀ (i : ℕ) (hi : i < l.length),
        |(l[i] : ℝ) - (i + 1)| ≤ (Fintype.card V : ℝ) ^ ((1 : ℝ) / D) * (K * D * lam (Fintype.card V)) ^ expo D
```

Theorem 2 is the same with a non-empty `U : Finset V` such that every component of `G` without `U` has a node `x`, joined to
`U`, within `D - 1` steps of all its nodes; the bound is `2 * U.card + (K * D * lam n) ^ expo D`. The ε form and the rate
follow from Theorem 1 by real-number calculus and are left to the end.

Inside the proof **`λ` is `Nat.clog 2 n`**, not `logb`: then `R, r, L, ρ, E, Λ, M_h, N₀` of section 4 are all natural
numbers. `Nat.clog 2 n ≤ 2 · logb 2 n` for `n ≥ 2`, absorbed into `K`. The only half-integer power, `ζ = Λ^(-(D+1)/2)`,
stays a real number inside section 6.

## The interface: an arrangement

Sections 4 to 7 never see the graph. They see this (nodes `V`, sets `ι`, both finite):

```lean
structure Arrangement (V ι : Type) [Fintype V] [Fintype ι] where
  set : V → ι                       -- which set a node is in
  top : ι                           -- U
  par : ι → ι                       -- parent set
  ht : ι → ℕ                        -- ht w < ht (par w) when par w ≠ top
  col : V → Bool                    -- the two colours
  edges : Finset (Sym2 V)           -- all edges; card = card V - 1; ends of different colours
  kept : Finset (Sym2 V)            -- ⊆ edges; inside a set ≠ top, or joining w to par w
  nonempty : ∀ w, ∃ v, set v = w
  -- c w = number of kept edges from w to par w,  e w = kept edges inside w,  s w = nodes of w
  c12 : ∀ w ≠ top, c w = 1 ∨ c w = 2
  ident : ∀ v ≠ top, ∑ w in children v, (c w - 1) + e v + 1 = s v
  topsum : ∑ w in children top, (c w - 1) ≤ s top
```

Theorem 3: for an arrangement with all `ht w < D` (w ≠ top) and all `s w ≤ S` (w ≠ top) there is a numbering with
`|N(t) - t| ≤ 2 · s top + S · Λ^(2D+2)` for all `t ≤ n-1`. The counting lemma turns this into the sorted form.

## Lemmas, in order

Sizes are guesses in lines of Lean.

### Stage 1 (parts that stand alone)

| # | Page | Lean form | Needs | Lines | File |
|---|---|---|---|---|---|
| a | §1 Counting | `count_sorted`: `s : Multiset ℕ`; `|#{x∈s, x≤t} - t| ≤ Δ` for all `t < n`, all `x ∈ s` in `1..n-1`, gives `|s.sort[i] - (i+1)| ≤ Δ` | lists | 60 | `Count.lean` |
| b | §1 Choice | `choice`: items `α`, options `β a`, chances `p ≥ 0` summing to 1, rows `ρ`, `∑ρ |A| ≤ b`; a choice with positive chances and every row within `2b` | kernel of a wide matrix | 180 | `Choice.lean` |
| b' | §1 along a line | `prefix_choice`: options carry a cell in `Fin (2^m)`; every prefix sum of every row within `(m+1) · 2b` of expected | b | 80 | `Choice.lean` |
| c1 | §2 Lemma 1 | `cut1`: connected `C`, `Q ⊆ C`, `card ≤ 2`, `k ≥ 2`: a set `S`, `Q ⊆ S ⊆ C`, `card ≤ 2k+1`, parts of `C \ S` of `≤ card C / k` nodes with 1 or 2 edges to `S` | rooted tree, lowest common ancestor | 250 | `Cut.lean` |
| c2 | §2 identity, depth | every tree has an `Arrangement` with `ht < D`, `s ≤ 2k+1` when `n ≤ k^D` | c1, edges of a subtree = nodes - 1 | 200 | `Arrange.lean` |
| d | §4 Lemma 2, the determinant | `regular`: whole-number vectors `v i : Fin d → ℤ`, `i ∈ P`, entries `≤ B`; `F ⊆ P` with `#(P∖F) ≤ d + #P · d · log(#P · B²) / L` and `(α·v i)² ≤ L/#P · ∑_F (α·v w)²` for `i ∈ F`, all real `α` | determinant lemma, ℤ-bases, AM–GM | 220 | `Regular.lean` |

**Rooted form for (c).** As in [`Nearly/EveryCut.lean`](../Nearly/EveryCut.lean): a root `r`, a parent map and a depth.
Then a "part" is a set closed under paths upward to its own highest node; no connectivity of induced graphs is needed.

**A shortcut in (d), to be checked by the compiler.** The page takes a basis of *all* whole-number points in the span.
The ℤ-span of the vectors themselves is enough and easier: if `v` is not in the span of the others, a basis of the others'
span plus `v` is a basis, so the determinant is unchanged (no `q²`, no completion of a basis). When the span keeps its
dimension, passing to the smaller ℤ-span only divides the determinant by a square.

### Stage 2 (for its own brief)

| # | Page | Lean form | Needs | Lines |
|---|---|---|---|---|
| e | §1 stretches (a), (b) | "evenly spread" as a measure on `[0, n']`: images of uniform measure under `T ↦ (p+T)/2`, `T ↦ n' - |T-p|/2` | — | 80 |
| f | §4 constants, (0) | the table in ℕ; the eight inequalities of (0) for `K₀` large; `Λ ≤ (K D λ)^(2^(D+2)+1)` | — | 150 |
| g | §4 Lemma 2, induction | families by height; `V` indexed by a recursive finite type `Coord h`; `r_h ≤ (5R)^(2^(h+1)-1)`, entry bound | d | 250 |
| h | §4 `U*`, (2) | at least `n' - z*` kept edges | arrangement only | 70 |
| i | §4 words, (3), (4), order | coordinates `u` (orthonormal for the average of `uuᵀ`), errors in units; `τ`, parents before children | g | 200 |
| j | §5 drafts | options = (cell, orientation); (5), (5′) | b', i | 250 |
| k | §5 moments, groups, shares, (6)–(8) | lists of moments; telescoping as finite sums | j | 250 |
| l | §5 clock, (9) | clock = piecewise linear increasing map; (9) by induction on levels | k | 300 |
| m | §6 (a), (b), (c), shares exist | one induction on the level | k, l | 500 |
| n | §7 places, (10), (11) | model measure; monotone order within a lane | e, m | 500 |
| o | §7 numbers, final count | numbering by planned time; `N(t)` | n, h, a | 200 |

The largest risk is l to n: "densities" in the clock. Plan: keep every quantity as a finite list of (interval, amount)
spread evenly, with `before y` a piecewise linear function, and never use general measure theory.

## Order

a, b, b', c1, c2, d. Then stage 2 as listed.

## Stage 1: done (31 Dec 2026)

`lake build SmallPower`: no `sorry`; `#print axioms` ([`Axioms.lean`](Axioms.lean)) shows only `propext`, `Classical.choice`,
`Quot.sound`. Theorem 1 itself is **stated, not proved** ([`Statement.lean`](Statement.lean)).

| # | Theorem | File |
|---|---|---|
| a | `count_sorted` | [`Count.lean`](Count.lean) |
| b, b' | `choice`, `prefix_choice` (error `2(m+1)²b` on every beginning of `2^m` cells) | [`Choice.lean`](Choice.lean) |
| c1 | `Rooted.cut1` | [`Cut.lean`](Cut.lean) |
| c2 | `exists_arrangement` (every tree with `n ≤ k^D`, `k ≥ 2`: layers `< D`, sets `≤ 2k+1`, conditions 1 to 3) | [`Arrange.lean`](Arrange.lean), [`Tree.lean`](Tree.lean) |
| d | `regular` (all but `d + (#P/L)·d·log(#P·B²)` vectors) | [`Regular.lean`](Regular.lean) |

**What differs from the page** (none of it an error in the page):
* Lemma 1: the part is not re-rooted at a node of `Q` and its highest node is not marked. The bound `2k+1` is the same.
* Determinant step: the basis is of the ℤ-span of the vectors themselves. When the dimension drops the determinant is
  unchanged, so no `q²` and no basis of all whole-number points in the span.

**The structure as built** differs from the sketch above: `Arrangement` carries `kept`, `near`, `proper`; conditions 1
to 3 are the separate `Arrangement.Good`; layers are bounded by `ht w < D` for `w ≠ top`.

## Where the page needs a word for Lean

No wrong step found in sections 1 to 4 (as far as formalised) nor in reading 5 to 7. To be made explicit in stage 2:
drafts are over finitely many cells (fresh reader, repair 1); (5) between cell borders (repair 2); `R+1 ≤ 2R` in (0)
(repair 4).

## Stage 2: done (31 Dec 2026), in the ε form

`SmallPower.theorem3`, `SmallPower.small_power_layers` and `SmallPower.small_power` ([`Main.lean`](Main.lean)) compile
with no `sorry` and only `propext`, `Classical.choice`, `Quot.sound` ([`Axioms.lean`](Axioms.lean)). `lake build SmallPower`.

```lean
theorem small_power_layers : SmallPowerLayers  -- every D: error ≤ n^(1/D) · C · (clog 2 n)^E, C and E from D
theorem small_power : SmallPowerEps            -- every ε > 0: error ≤ K · n^ε
```

**Not proved in Lean:** the page's explicit form `SmallPowerStatement` (one `K` for all `D`, exponent `expo D`). The
constants of the Lean proof are larger than the page's (`r = (5R)^(2^(D+1))`, `L` with a factor `r`, `Q` with `r²L²`,
and `N₀ = 4·Q^(3D+10)`), so it does not follow. Theorem 2 of the page is not formalised.

| Page | File |
|---|---|
| Theorem 3 assumed, everything else derived | [`Outer.lean`](Outer.lean) |
| §5, §6 drafts, moments, clock, the induction | `PlanDefs`, `PlanBasic`, `Clock`, `Induction`, `Drafts`, `Step`, `Shares`, `Moves`, `Induct` |
| §7 places and numbers | `Rows`, `Place`, `Count7`, `Transfer`, `Slots`, `Times`, `Edges`, `Total`, `Number` |
| §4 Lemma 2, families | [`Sorting.lean`](Sorting.lean) |
| §4 coordinates, order, constants; Theorem 3 | [`Main.lean`](Main.lean) |

No wrong step was found in the page. What differs: the constants; the coordinates are an orthonormal basis of the span
of the family's vectors; families are ordered by sorting on (has children, time unit).
