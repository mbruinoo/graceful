# Referee A: Theorem N (few leaves, 0 on a named node), 2 January 2027 UTC

Page: [`notes/zero_few_leaves.md`](../../../notes/zero_few_leaves.md). Programs: [`theoremN_check/`](theoremN_check/) (`run.sh`, one thread, about 5.5 minutes), written from the page; the writer's programs were not opened. No paper was fetched or read for this report.

## Verdict

**No broken item.** I found no gap in the plan of Theorem N that cannot be closed in a few lines. Four things must be mended in the text (M1 to M4), and the example in section 1 needs "a, b ≥ 1". I relied on [reader B's text of Theorem L](../../../notes/proofs/long_stretches_number_B.md) for everything the page quotes from it; I did not re-prove L.

| item of the brief | verdict |
|---|---|
| 1. special edge | sound |
| 2. moving rounds, r² = V + C, parity | sound |
| 3. the meeting and the joining | sound |
| 4. width with 0 on v | sound; one constant wrong (M1) |
| 5. order of constants, Lemmas I, 2, C | mended (M1, M2) |
| 6. trees that fit neither start | sound; room count mended (M3) |
| 7. inner piece without v | sound |
| 8. leaf rule and the example | mended (M4) |

## What must be mended

**M1. Section 4, "Steps": 10⁵√Λ is too small.** From P₀ to T the page says t/w ≤ 10⁵√Λ and that t grows by 1 + 10⁻⁴/√Λ per layer. At t = P₀, with few hanging edges, W is about P₀ = 10¹³Λ, so t/w is about 3·10⁶√Λ. Lower down, where only W ≥ 4f² is known, it can reach about 8·10⁶√Λ. *Mend:* t/w ≤ 10⁷√Λ, growth 1 + 10⁻⁷/√Λ, at most 10⁷√Λ·ln(T/f²) layers. H is chosen against 1/γ and h₀ against powers of B₀, so nothing else changes.

**M2. Section 5.2: room for the long continuations is not argued, and L's count does not give it.** In L the continuation node goes into one band of width Em, and the bands it skips are a constant number K. Here a step is σ ≈ N/(8h), which is about B₀/(8γE) bands in regime II. L's count (10(K+4)m forbidden against Em/2 offered) then fails. *Mend:* let the node of step i lie anywhere in [T + iσ, T + iσ + σ/10]. Forbidden are: places near short-stretch nodes or continuation nodes, at most σ/(5E) + 8m of them; and sums y + y′ near a used sum, where the short-stretch edges with sums in a window of width σ/10 lie in a height window of width σ/20 + Em (at most σ/(10E) + 6m edges) and the continuation edges there are those of one step (at most 4m). In all at most 2g(3σ/(10E) + 18m), far below σ/10, as E is large against g and σ ≥ B₀m/(8γ). The short-stretch nodes of higher bands, placed later, see at most 4m more edges, which L's count allows.

**M3. Section 3, "Room": give every principal node an offset.** Only children of low nodes get the offset s. A sum between two high nodes then has a fixed value (up to the parents' offsets), while the low-child sums are off the lattice of multiples of Λ. Nothing keeps the two g apart. *Mend:* allow P₀ + q + s, 0 ≤ s ≤ Λ/8, for **every** principal node. The count is the page's: only edges whose child coordinate is within P₀ + Λ of the relevant value can meet a new sum, at most about 2·10¹³ of them, against Λ/8 ≥ B₀²/8. The window also supplies both parities for the C-even step of §5.3. Climb sums and the edge v–u lie in the same range as some of these sums and spoil only a bounded number more.

**M4. Section 1, the example.** "Two stars with a and b leaves, a + b + 2 a prime" needs a, b ≥ 1. With a = 0 the far end of the path does carry 0 (a = 0, b = 3 or 5, paths of 1 to 5 edges, by search).

Small wording, no effect: in §5.3 the number of rounds is at most N/(6k), not N/(8k) (r₀ is only known to be at least 0.86k). In §5.3, C ≥ 3k²/4 holds, which is what keeps L's final marks (1.3k to 1.6k from the top) inside the last 2r₀ places; with only C ≥ k²/2 they would not fit. In regime I, the "leaf moved up" should be L's last childless node, placed far above the others. In §3, say that x is chosen first, then the inner piece beyond it, then f: otherwise "x at most 6f² from v" looks circular.

## Item by item

**1. Special edge.** Components k+1: s₀+1 pieces and k−s₀ auxiliary paths. Marks 2s₀−1 + 2(k−s₀) = 2k−1. Edges with e–i: n₁−k, so sums 0, …, n₁−k−1. Degrees give U−V = k−1+Δ. The sum of all edge sums is 2ΣX + 2ΣY − S − (sum of marks) + y\*, and with L's (I3) this is (I4′): S − y\* = k(k−1) + C₂(Δ). The passes see marks on the last p places of X and consecutive sums, and never reach place y\*, so L's passes apply. From (I2) after T: W = S − t − min(t−e, y\*−t), which is S − 2t + e and then S − y\*, as stated. e + y\* is one prescribed sum just below 2F; it is distinct from the final-mark sums (near 2F − Ju).

**2. Rounds.** The two blocks and the shift by r give the sums 2V, …, 2V+4r+1 from state r, each once; old ends gain two edges and one path of two edges is born. Only the state is used. Counting degrees against sums gives r² = V + C with exceptions. n₂ − k = N − 2y\* + 2k − Δ is even because Δ ≡ N (mod 2), for both parities of N.

**3. Meeting.** With i on the last inner mark, y\* = V+p; the 2k−1 other inner marks take the sums n₁−k, …, n₁+k−2, and the inner lengths are 1, …, n₂−k. Connection c is: lower path to e, edge e–i, inner path from i, then packets, then the upper path. The other connections and the count of auxiliary paths (k−s₀ on both sides) check. The passes permute outer ends freely, so no closed loop need arise.

*Program* ([`sec5.py`](theoremN_check/sec5.py)): outer opening with the special edge by search, shift passes, inner opening from a solved state with two exceptions or from nothing, moving rounds, meeting. Ten graceful trees (k = 5, 0 to 2 passes, N from 89 to 144), v of degree 3 on 0. **Observation.** Not tested: trades, the permutation (redrawn until a tree), exceptions on the path that holds i.

**4. Width.** The formula with v on 0 follows from (I2). A stretch whose first edge alone straddles t adds (t−p) − min(t−p, x−t) ≥ 0. Just above P₀: two arms give 2(P₀−p) and the zigzag p, so W ≥ P₀ − p − τ; in start B, z − τ. Both are at least 6f² − τ. The count "a third of the principal nodes are high" holds because each low branch node other than v, u, x has a stretch leaving the low path. *By program* ([`low.py`](theoremN_check/low.py), toy steps, f = 7, 20, 41): starts A and B built from the page use places and sums as stated; W from its definition is at least 0.8f² from the squares to P₀; hanging edges only raise it. *By hand-sized case:* start A, d = 0, f = 10: W = 99 at the top of the squares, 971 at P₀ = 1000, and 1941 with one leaf edge from v to place 1030.

**5. Constants and L's lemmas.** Lemmas I and 2 do not involve H, D₀ or D. Lemma C uses them in three places: merging in §5.3 needs 6t/(D₀h) ≤ 0.006w in direct steps, which is t ≤ Hh·w and D₀ ≥ 1000H; path lengths in §5.5 need D ≥ 2D₀ + 8H + 20; resting needs (H4) as stated. All hold in the new order. K ≥ 20D²/δ and E large against gK have to be re-chosen, which the order allows. L's "at the start there are more, as the last gap alone has Ju places" may fail with k near 10¹¹u, but the layers only need b\* − b₀ large, and it is about N/8. Direct steps after T: t/w ≤ N/(5k), within Hh.

**6. Odd trees.** The two cases (two incomparable connections, or all on one way) cover every tree. Leaf next to v on a single way: it is u. Only one connection: it has at least N/2 edges, so the zigzag fits. Outer part with one leaf: it is then a bare path and the page's z = k(k−1) works (Δ = 0, S = z). Zigzag longer than some connections: they are used up and pieces merge, which only helps. v of huge degree: its stretches hang and add nothing negative. Path: classical, as the page says (not checked here).

**7. Inner piece.** The pieces form a tree, so some leaf piece misses v, and one lies beyond x. It may be the big one; L's inner opening does not use that it is the smaller one: it needs E(2m+1) ≤ 3k and L₁ small against k², and both hold.

**8. Leaf rule.** Used as README §15 proves it; deleting the path does not raise the number of stretches, so N − s ≥ A·m suffices.

## Own lead: which nodes of small few-leaf trees cannot carry 0

[`zero.cpp`](theoremN_check/zero.cpp): random trees with at most 5 leaves and 30 nodes, made by subdividing small trees, every non-leaf node asked to carry 0, by complete backtracking. In one run, 533,325 trees drawn (with repeats) and 5,962,979 (tree, node) pairs: none given up, and **every failure was the middle node of two stars D(a,b)** with (a,b) = (1,2), (2,3) or (1,4). **Observation**, sampled, agreeing with Van Bussel's conjecture. The nodes of the other trees all carried 0. The counts vary a little from run to run, as the program stops by the clock.

## For reader B

Decide M2 and M3 as written here; they are my mends and have had no second reader. §5 of the page is the sound part and the new idea; the places "as in L" are where the text is thin.
