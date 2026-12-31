# Lean plan: trees with two leafy nodes are graceful

**Done (31 Dec 2026): the theorem is checked in Lean.** `two_leafy_nodes_graceful` in [`Main.lean`](Main.lean), with the
project's `IsGraceful`; `lake build TwoStars` has no `sorry`, and the theorem uses only `propext`, `Classical.choice`,
`Quot.sound`. The constant proved is `c = γ/10^8`; `n₀` is not computed. The corollary of the page's §0 (hang leaves on
two nodes) is `TwoStars.hang_graceful` in [`Hang.lean`](Hang.lean). No step of the page was found unjustified. The rest of this file is the record of the
plan; the stages below are in the order they were built.

Page: [`two_stars_B_31dec.md`](../../notes/proofs/two_stars_B_31dec.md). Brief:
[`2026-12-31_lean_two_stars.md`](../../notes/briefs/2026-12-31_lean_two_stars.md).

## The theorem

`IsGraceful` is the one in [`GTCStatement.lean`](../GTCStatement.lean). `n` is the number of nodes, `leaves G v` the
number of neighbours of `v` of degree 1, `inner G v = degree v - leaves G v`.

```lean
def TwoStarsStatement : Prop :=
  ∀ γ : ℝ, 0 < γ → γ ≤ 1/10 → ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ,
    ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj], G.IsTree →
      n₀ ≤ Fintype.card V → ∀ u v : V, u ≠ v →
      (n : ℝ) ^ (1 - c) ≤ leaves G u → (n : ℝ) ^ (1 - c) ≤ leaves G v →
      (n : ℝ) ^ (1 - c) ≤ #{w | w ≠ u ∧ w ≠ v ∧ 2 ≤ leaves G w} →
      (∀ w, w ≠ u → w ≠ v → (G.degree w : ℝ) ≤ n ^ (1/2 - 2*γ)) →
      (inner G u : ℝ) ≤ n ^ (1/2 - 2*γ) → (inner G v : ℝ) ≤ n ^ (1/2 - 2*γ) →
      ∃ f : V → ℕ, IsGraceful G f
```

## Where chance ends

Everything after §6 of the page sees only this: a placement of the rest, described by

* `M` even, `u` on `0`, `v` on `M`; the zone `Z` (whole fold pairs);
* the free numbers left over `Y0` and free lengths left over `D0`, `|Y0| = |D0| ≠ 1`, `ΣY0 + ΣD0` even (★);
* the numbers `C` of the cherries, the numbers `α`, `β` of leaves of `u`, `v` still to place (`α` even);
* **enough candidates**: for every `y0 ∈ Y0`, `d0 ∈ D0`, more than `200·#{d ∈ D0 : d ≥ d0} + 100` values of `t`
  for the repair, and for every cherry more than `100·|C| + 100` values of `y`.

That is the structure `Ready` in [`Greedy.lean`](Greedy.lean). The tests of §5 give it: at the end of the placing
a repair test *is* `#candidates / n`, `D_z` bounds `#{d ∈ D0 : M - d ≤ z}`, and `R` bounds `|Y0|`.

## No measure theory

Every chance in §§3–6 is a finite product or a finite sequence of draws.

* §3–5 (independent fold pairs): weights `p(ω) = Π_i p_i(ω_i)` on `Π_i Fin 3`. McDiarmid is proved from
  Hoeffding's lemma for a finite law, by induction over the coordinates: `E exp(t(f - E f)) ≤ exp(t² Σc_i²/8)`.
* §6 (one piece after another): a finite tree of choices. `E[exp(λ X_k)]` is bounded by backward induction with the
  same lemma for the law of one piece; `X` is stopped at the first bad time.
* Azuma in the page's maximal form is not needed: a union over the at most `n` times costs a factor `n`.

Mathlib has Azuma–Hoeffding for sub-Gaussian martingales (`Probability.Moments.SubGaussian`), not McDiarmid. The
finite version is shorter than setting up the measure spaces. Hall's theorem is in Mathlib and is used.

## Lemmas

| Page | Lean | File | Size | State |
|---|---|---|---|---|
| §1 the moves | `cherry_hi`, `cherry_lo`, `repair_even`, `repair_odd` | `Finish` | 100 | done |
| §1 Lemma 1 | `fill` | `Finish` | 200 | done |
| §1 Lemma 2 | `even_apart`, `odd_apart`, `nodup_of_not_clash` | `Coincide` | 140 | done |
| §1 (★), the tree | parity of `Y0`, `D0`; partial labelling + finish → `IsGraceful` | `Glue` | 280 | done |
| §2 Lemma 3 | `b_count`, `h_count`, `h_vs_b`, `sum_h_eq_sum_b`, bounds | `Strip` | 380 | done |
| §7 choice | `pick`, `repairs`, the cherries, Hall | `Pick`, `Greedy`, `Seven` | 900 | done |
| §7 numbers | tests → `Ready` | `Tests` | 150 | done, except the floors `Φ°` |
| §3 special nodes, `S`, pieces | the cutting with parent maps (as in `SmallPower/Cut`) | | 500 | stage 2 |
| §3–4 finite McDiarmid, Lemma 4 | | | 500 | stage 2 |
| §4 free draw, §6.1 spread | the draw on a piece as a product over its nodes in order | | 500 | stage 2 |
| §6.2–6.4 laws and mean change | the heart; symmetric kernel `W`, averaging | | 1200 | stage 2 |
| §6.5–6.6 stopping, Gronwall, the last piece | | | 400 | stage 2 |

## Stage 1: done (31 Dec 2026)

`lake build TwoStars`: no `sorry`; [`Axioms.lean`](Axioms.lean) shows only `propext`, `Classical.choice`, `Quot.sound`.
The theorem is **stated, not proved** ([`Statement.lean`](Statement.lean)).

* `graceful_of_ready` ([`Tests.lean`](Tests.lean)): the interface. A labelling of the rest whose left-overs have
  enough candidates (`Ready`) completes to a graceful labelling of the tree.
* `star` ([`Glue.lean`](Glue.lean)): the parity (★).
* `left_nums`, `left_lens`, `enough`: what the tests `R` and `D_z` and a repair test give.

**Left to stage 2 from §7:** the floors `Φ° ≥ ε^10·z/(2000 n)` of the repair tests and the `ε²n/5` candidates of each
cherry. Both are facts about the random start, so they belong with §3 and §5.

No wrong step was found in §§1, 2, 7.

## Stage 2, block 1: the outside is closed

[`Good.lean`](Good.lean): `twoStars_of_good : GoodExists → TwoStarsStatement`. `GoodExists` says that every large tree of
the theorem has a placement of the rest with (★) and all tests within `n^(-γ/2)` of their floors, each repair test
already read as a count. It is the only open hypothesis.

## Stage 2, block 2: one piece (§6.1 to §6.4)

For the free draw on one piece: [`Spread.lean`](Spread.lean) (§6.1), [`Law.lean`](Law.lean) (§6.2, §6.3),
[`Drift.lean`](Drift.lean) (a number or a length is used at the expected rate), [`Mean.lean`](Mean.lean) (core tests:
largest change `core_step`, mean change `core_free`), [`Follow.lean`](Follow.lean) (the same for tests with `V`
factors, `tst_step`, `tst_free`; conditioning on no collision, `cond_near`), [`Named.lean`](Named.lean) (`R`, `F_x`,
`H_ℓ`, `D_z` as tests, with values equal to the normalisers of the draw).

Still to do from §6.4: join `core_free`, `core_step` and `cond_near` into display (G) with `ω(C)`; the parity, special
and repair tests are stated only when §3 to §5 supply their sets.

## Stage 2, block 3: all the pieces (§6.5, §6.6)

[`Stop.lean`](Stop.lean): the outcomes are chosen one piece at a time so that `Σ exp(±λ·deviation − λ²c²/2)` never
grows, which replaces the martingale, the stopping time and Azuma of the page; then discrete Gronwall.
[`Run.lean`](Run.lean): `lemma5`, for the actual pieces and tests, given `Facts` at good times (what §3 to §5 have
to supply) and four numerical inequalities. [`Last.lean`](Last.lean): `last_choice`, the outcome of the last piece in
`G` with one node on the wanted side.

## Where the page needs a word for Lean

* §2: the `O(1/w)` are explicit: `w·b(ℓ)` is within 1 of `min(M−ℓ, w)`, `w·2h(x)` within 2 of
  `w + min(t,w) − max(0,z₀−t)`; `h ≤ 1` holds exactly. `n − 2w ≤ n′` uses `M ≥ n − 4` and `w` large.
* §2: `sum_h_ge` gives `n′ ≥ M − 1 − (w + z₀ + 1 + M/w)`, enough for `n − 2w ≤ n′`.
* §7: "O(βz + …) are spoiled" becomes the counts `200·i + 100`. The forbidden set holds the cherries' fold pairs
  as well as the numbers', which is stricter than needed and costs nothing.

**Stage 2, block 4 (§3–5), in part** (31 Dec). Built, no `sorry`: `McD.lean` (McDiarmid for independent choices),
`Start.lean` (the random start and the chance that elements of different fold pairs are all available), `Lemma4.lean`
(a test at the start: deviation and mean), `Core.lean` (the core tests as one family; their closeness gives everything
Lemma 5 needs about them), `Tree.lean` (cutting the rest into pieces: `S`, its size, one or two edges
down), `Place.lean`, `Exist.lean` (many good numbers for each choice of neighbours; one step of placing `S`; union bound).

Two hypotheses of blocks 2 and 3 could never have been met and are now repaired (both were slips in the Lean
statements, not in the page): the child normaliser `F_x(g)` was asked to be near `2h(x)` also at `x = g`, where it
vanishes; and `lemma5` asked for its facts at every state, not only at states a run reaches (it now takes an
invariant).

Then `Initial.lean` (the state after the start, and what removing `S` costs), `Bad.lean` (the values where two
elements of a term meet), `StartClose.lean`, `StartRF.lean`, `StartHD.lean` (**Lemma 4 for `R`, `F_x`, `H_ℓ`,
`D_z`**: one deviation event each, and then the test is near its ideal value).

Since then: `Lemma 5` covers special pieces (`Floor`, `Crude`; `not_on_S`, `collide` need only floors), the
invariant along a run (`RunInv`), and the follower tests: `Local` and `Low` (concentration; the events of one fold
pair form a chain), `Fol` (special and parity tests, their floors), `Rep`, `RepTests` (the three repair families,
their floor), `FolRun` (their bounds along a run, and the cost of removing `S`).

Then: `Counts` (cherry pairs, corner), `Step`, `Walk` (Lemma 5 for the page's tests as one theorem; `lemma5` now
hands the facts `4e` for core errors `e`), `Base0`, `Numeric` (all numbers of the run for large `n`, with
`P ≈ ε^-26`, `H` a small power of `n`, `P^50000 ≤ H`; this needs `c ≤ γ/10^8` or so), `Unpack` (what a path
places), `Rooting`, `Order` (a tree as parent map; a piece in parents-first order), `PlaceS` (placing `S`).

## Stage 2, block 5: one tree, and the theorem

`Params`, `Setup2`, `Pieces`, `PieceList`, `PlaceCount`, `StartOne`, `StartAll`, `StartUnion` (one outcome of the start with
all the floors), `TreeData` (special nodes, cherries, `S`, pieces), `Walk1` to `Walk13` (the run, then the left-over
numbers and lengths, the parity (★), the placed labelling), `Walk14` to `Walk16` (the tests of the finished placement and
the record `Good`), [`Final.lean`](Final.lean) (`goodExists`, `twoStars`).

Changes from the plan: `Good` is asked with `γ/16` in place of `γ` (the final core error is `2·n^(-γ/16)`), and `c` is
the smaller of the two constants, so `γ/10^8`.
