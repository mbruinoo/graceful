# Sorting strands quickly, and what the weave gains

31 Dec 2026 · [brief](../../notes/briefs/2026-12-31_weave_sorting.md) · builds on [`WEAVE.md`](WEAVE.md) (W§) and [`WEAVE_POWER.md`](WEAVE_POWER.md) · program [`sorting.py`](sorting.py) ([output](sorting.out)) · picture [`sorting_fig.py`](../figs/sorting_fig.py) · one writer; [referee A](../../tools/meet/referee/sorting_A.md): Lemmas 12, 13 stand, Theorem 10 stands with words (finding 1); **unrefereed** until a reader B has checked it; the plan of Lemma 12 is the helm's sketch, which stands

## 0. The results

> **Lemma 12 (unrefereed).** *Every even permutation of w = 3^k strands can be carried out in every number of plain stages from 20k²+2 on.* (W§1, Lemma 2 needed about w·log w.)

> **Theorem 10 (unrefereed; stands on WEAVE.md).** *For every Δ there is C such that a tree with L ≥ 3 leaves and n nodes, all degrees at most Δ, has an α-labelling (so is graceful) if every [stretch](../../GLOSSARY.md#rows-a-tree-built-in-rows) has length at least C·L² and n ≥ C·L⁵.*

So L may grow like n^(1/5); [the page of ideas](WEAVE_POWER.md) had hoped for n^(1/7) after this step. *Example of use:* it is enough that all stretches are at least C·L⁴. Lemma 12 gives part of the gain. The rest: the lengths can be planned exactly from the start, so the large error bound B of W§10 is not needed; and N mod w can be fixed with about log w rows in place of w.

![one parallel step for 9 strands; the same as two stages; collecting odd blocks](../../figures/sorting.png)

| word | meaning |
|---|---|
| line, digit j | three positions that differ only in digit j |
| step | one digit j; every line in direction j turns by 0, 1 or 2 places, each as it likes |
| block | nine positions that differ only in two given digits |

## 1. Lemma 12

**A step is two plain stages.** First stage: digit j goes up by d₁ ∈ {1, 2}, all other digits by 1. Second stage: digit j by d₂ ∈ {1, 2}, all others by −1. d₁ and d₂ depend on the line. d₁+d₂ is 0, 1 or 2 mod 3 for (1,2), (2,2), (1,1). In each stage the sums are q, …, 3q once each: the other digits of the sum give the other digits of the position, these the direction, this digit j (Lemma 1). ∎

**Blocks of 9.** *Eight steps, by turns in the two directions, give any even permutation of a block; different blocks can be treated at the same time.* (Machine: the numbers of permutations reached after 0, 1, …, 8 steps are 1, 27, 729, 5913, 36612, 119718, 176580, 181197, 181440 = 9!/2.)

**Layers (Hall).** Write the 3^k positions as a table with 9 rows (two digits) and M columns (the other digits). Any permutation is one inside the columns, then one inside the rows, then one inside the columns: colour the M·9 strands with 9 colours so that each column, and each set of strands that go to one column, has each colour once (Hall's theorem, as in Beneš networks). Do the same inside the rows, all rows at the same time. This gives at most k *layers*; a layer has two digits and permutes inside each block of these two digits, by any element of S₉. (If one digit is left over, use it together with another one.)

**Odd blocks in a layer.** Let t be the swap of two fixed neighbouring places in a block. In each odd block do s·t in place of s; that is even: 8 steps. Now t is still to be done in the odd blocks. Take another digit i. Three blocks that differ only in digit i: let e₀, e₁, e₂ ∈ {0,1} say in which of them t is still to be done. Do t in block 0 if e₀ = 1, in block 1 if e₁ = 1, and also in block 2 if e₀+e₁ = 1. The number of swaps is even, and all these places lie in one block for the two digits i and the one of t. So this is one even permutation of a block: 8 steps, for all such triples at once. Afterwards only block 2 can still be waiting (for e₂+e₀+e₁ mod 2). After the k−2 other digits at most one block is waiting: *one swap per layer is left.* A layer costs at most 8(k−1) steps.

**The swaps left over.** Permutation = E₁τ₁E₂τ₂…, E_i done, τ_i swaps. Move the swaps to the end: τE = E(E⁻¹τE), again a swap. Their number, at most k, is even, as everything else is even. Two swaps are at most two 3-cycles, so there are at most k 3-cycles, on given places.
*A 3-cycle a → b → c:* two digits tell a, b, c apart. For each other digit, the lines of a, b, c in this direction are different, so one step makes this digit 0 in all three. After k−2 steps they lie in one block: 8 steps, and k−2 steps back. In all 2k+4.

*Sum:* at most 8k(k−1)+k(2k+4) ≤ 10k² steps, 20k² stages. "Do nothing" takes 2 or 3 stages, so every number from 20k²+2 on is possible. ∎

*Prior work:* Zhang, *A polynomial order bound in the number of leaves for alpha labelings*, [hexagon 2612.06107v1](https://hexagonmath.org/2612.06107v1), 22 Dec 2026 (proof not checked by us) has no condition on stretches or degrees, but allows only about n^(1/50001) leaves; Theorem 10 is not contained in it. sorting pebbles on a graph by steps in parallel is the *routing number* of Alon, Chung and Graham ([1994](https://mathweb.ucsd.edu/~ronspubs/94_04_routing.pdf)); they treat products of graphs with the same use of Hall's theorem (seen in summary). There the steps are swaps of neighbours, so parity is no question. New here is only the bookkeeping for steps that are all even.

## 2. Many extra edges in one row

**Lemma 13.** *Let g = 3^j, j < k. A row of type W§3.3 can be made with 2g more edges than two plain stages: g new nodes with two edges downwards at the positions w, …, w+g−1, and g positions 0, …, g−1 of the next row with two edges upwards.*

*Proof.* Take the stage W§3.3 for w′ = 3^(k−j) and write positions as X·g+ξ, ξ < g. Join X·g+ξ to Y·g+P(ξ) for each edge X → Y of the small stage. The small sums X+Y are q′, …, 3q′+2 once each, and ξ+P(ξ) takes g successive values, starting from (g−1)/2. So the sums are q, …, 3q+2g once each. The next row: position p ≥ g goes to P(p−g), sums from q+g on; balance as in W§3.1. ∎ *Effect:* for each ξ the strands at q′g+ξ and (q′+1)g+ξ are joined, and g new arcs begin.

*Example:* j = 0 is W§3.3 itself.

**N mod w.** We need 2s more edges, 0 ≤ s < w. Write s = Σc_j·3^j with j ≤ k−4, c_j ≤ 2 except the last one, which is at most 81. So **at most 2k+81 rows** do it. *Joining without cycles:* bring the 2g strands to their places so that they belong to g+1 arcs one after the other: right end of the first with left end of the second, and so on; two ends stay free. This needs g+1 ≤ w/81+1 arcs without special nodes, and they are there. The number of arcs afterwards is the same as before.

## 3. Theorem 10

W§10 is followed; only the changes are given. C₁, C₂, … depend on Δ only.

**Constants.** m ≤ 2L−3. Let w = 3^k be the smallest power with k ≥ Δ+2, w > 9L, w ≥ 40m². So w ≤ C₁L². *(W§§3–4 ask k ≥ L+2 only because of the leaves in the row of a branch node; a branch node of degree at most Δ has at most Δ−1 of them.)* K = 20k²+2.

**Upper parts.** At most L special rows, at most 2k+81 rows of §2, K or K+1 stages between two of them, and the fan with 2q+1 ≤ w rows. Since L·K ≤ C₂w, each upper part has at most C₃w rows, and both together have U ≤ C₄w² edges. *They are built first, without looking at the lengths.* Then s is known, so R, the number of stages of the long part, is known: Rw = N−U. With n ≥ C·L⁵ and C large, R is as large as we want against m·w and m·K.

**Exact planning.** In W§10 the lengths are right up to an error, which is then corrected. That is why a bound B for the errors was needed. But all lengths can be counted: a strand has one edge in each stage; the pieces made in the upper parts have known lengths. So for each stretch S ≠ H choose the pieces first and compute what is missing:

* E, E′ are the end strands of S. Let f(p), p ≥ 1, be the length S gets if E, E′ and p−1 arcs of its own upper part run all the way and are joined through p arcs of the other part. Different S take different arcs. f(p+1)−f(p) = 2R up to C₅w.
* *If λ_S/2 > ¾R:* let p be the largest number with λ_S−f(p) ≥ R/2, if there is one ≥ 1. Then 2ρ := λ_S−f(p) is between R/2 and 5R/2+C₅w, and at most three intervals, each of length at most 0.45R, have to add up to exactly ρ. If there is no such p, then λ_S/2 < 5R/4+C₅w: take p = 0, r near ½R, and one or two intervals above r, each of length at most 0.4R; they have to give between about R/4 and ¾R.
* *If λ_S/2 ≤ ¾R:* p = 0, one row r and one interval, r+(b−a) is given exactly. The upper part takes at most C₃w of each end strand; λ_S ≥ C·L² is large against that.

λ_S−(known) is even, because the ends of S are on the right sides (W§5, W§10). So the equations can be solved exactly in integers. *No correction afterwards, no B.*

**Places for the exchange rows.** At most 8m, at least 3K from each other and from the ends. For each S the rows can be moved in ranges of size at least λ_S/400 or R/200. We need these large against m·K, and m·K ≤ C₂w ≤ C₁C₂L². So λ_S ≥ C·L² is enough. ∎ (for this part)

**Enough strands for H.** S has at most 2(p+3) ≤ λ_S/R+6 strands in a row. The others together have at most (N−λ_H)/R+6m, with λ_H ≥ N/m and N = Rw+U. This is at most w−w/m+U/R+6m. As R ≥ C₆·m·w, U/R ≤ w/(8m). So H has at least (7/8)·w/m−6m ≥ 35m−6m > 10 strands. *This is where n ≥ C·L⁵ is used:* N ≥ Rw ≥ C₆·m·w². Everything else needs only R ≥ C·w.

H is right in the end because the number of edges is N; the pieces are joined by caps as in W§10. ∎

## 4. What was checked

* [`sorting.py`](sorting.py): Lemma 12 as written, k = 2, 3, 4, 5, 6: 40, 40, 20, 6 and 2 permutations (at random, reversed, two swaps), **all right**. The final check writes each step as two stages, tests all sums, and multiplies out. Largest numbers of steps: 8, 68, 96, 216, 200, below 10k². *Expected before the run:* 6 steps for a block; it is 8.
* Lemma 13 for k ≤ 6 and all j: 21 of 21.
* *Not programmed:* Theorem 10. The machine step in Lemma 12 (the 8) is small; for the theorem any bounded number does.

## 5. For the referee

1. §3, exact planning: is every length known before the exchange rows are placed? In particular the arcs that begin in the rows of §2, and the exchange rows themselves (both strands that are joined, and the arc that begins, have their node in that row).
2. The seams between p = 0 and p = 1.
3. H at the same time in all rows: also inside the upper parts?
4. Does W§10 use k ≥ L+2 anywhere else?

## 6. Next: ideas only

* **The bound n ≥ C·L⁵** comes from the fans: about w² edges in which nothing is planned. If the other stretches take their share of the arcs of the fans, evenly, R ≥ C·w and n ≥ C·L⁴ should do. A new idea is needed to get w below L²: it comes from the 6 spare strands per stretch, 6m in all, against w/m strands for H.
* **The remainder spread over many stretches.** Let every stretch give and take a little in place of H alone: then w about C·m would be enough, and n about L² up to logarithms. This is a flow question: in each row the strand numbers are even or odd as given, add up to w, and each stretch has its total. It looks like rounding a table with given row and column sums.
* **Many special nodes in one row.** With w about L and stretches of length a power of log n there is no room for one special row per branch node. Rows W§3.1 can be put side by side only if their sums fit; the block trick of §2 (a small stage times P) puts g equal copies into one row at once. *So trees whose branch nodes come in many equal copies are the place to try first.*
* **A wall** stays: some row has at least n/(diameter+1) nodes ([WEAVE_POWER §2](WEAVE_POWER.md)).
