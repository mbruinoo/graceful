# Leaves can be added in any amounts: error √(inner nodes), up to logarithms (31 Dec 2026)

[Brief](../../notes/briefs/2026-12-31_exact_split_lemma.md); starting point [`ONE_PLAN.md`](ONE_PLAN.md).

**Theorem B (unrefereed).** There is a constant K so that every tree on n ≥ 2 nodes, of which N are not leaves, can be numbered 0..n−1, each number once, with

  **the k-th shortest edge of length within K·(√(N·log₂ n) + (log₂ n)²) of k, for every k.**

Nothing is assumed about how many leaves hang where, nor about the shape of the inner tree. By hand; no step rests on a program.

*Why it matters.* The bounds for every tree ([n^(6/13)](../../notes/proofs/exponent_down_B_31dec.md), [4√n](../../notes/proofs/every_tree_B_31dec.md)) count all nodes. Here leaves cost only (log n)²: with N = √n inner nodes the error is about n^(1/4), and with N ≤ (log n)³ it is of order (log n)². The new bound is the better one, up to logarithms, whenever N is below n^(12/13).

![](../../figures/shared_leaves.png)

*Top left: the one step everything rests on. Top right and below: a real tree numbered by the program of section 4 ([script](../figs/shared_leaves.py) re-checks it).*

**The brief's three aims.**
1. *The lemma, inner nodes at the two ends:* Theorem A below, exact, with a clean condition on the leaf counts and two lower bounds that say when it must fail.
2. *Drop "solid":* Theorem B needs no special numbering of the inner tree, because it does not fix the inner nodes at the ends; they are walked, and the leaves go in between.
3. *Repeat it:* one layer of leaves costs (log n)², but the inner tree still costs √N, so this does not climb layer by layer. Section 5 says what the misses of a spread core measure.

**If only few inner edges are open at a time, more was already proved.** [`even_branches_B`](../../notes/proofs/even_branches_B_31dec.md) with h = 2 gives error d·log₂ n + 112(log₂ n+2)² when every node has at most d children that are not leaves, for *any* leaf counts. That covers every path core in the scan. Theorem B is for inner trees with many children at a node.

## 1. Inner nodes at the two ends: Theorem A

Setting of ONE_PLAN: a solid core of N nodes, p of them on 0..p−1 and q on the top q numbers, L leaves for the L free numbers in the middle. Say s core edges stay inside one end. The lengths still wanted are s+1..s+L. Count a leaf's number from the start of the free block (y = 0..L−1) and its length from s+1 (z = 0..L−1). Then

* a core node at the low end, number a, sends y to **z = y + o** with offset o = p−1−a−s;
* a core node at the high end, number n−1−j, sends y to **z = L−1−y + o** with offset o = q−1−j−s.

**Theorem A.** Let the low end have a node with offset 0 and l₀ leaves, the high end one with offset 0 and h₀ leaves. For the other nodes write c for the leaves and o for the offset, |o| < L. If

  Σ_{other low nodes} c|o|/(L−|o|) ≤ h₀ and Σ_{other high nodes} c|o|/(L−|o|) ≤ l₀,

**then there is an exact split**: every number once, every length once, in fractions. With ONE_PLAN section 3 the tree then has error at most 8(M+1)² + 1, M = ⌈log₂ n⌉.

*Proof.* Take a low node with offset o > 0. Let it use y = 0..L−1−o; it covers z = o..L−1. What is left is y = L−o..L−1 and z = 0..o−1, and the high node with offset 0 sends the one exactly onto the other. For o < 0 the low node uses y = |o|..L−1 and covers z = 0..L−1−|o|; left are y = 0..|o|−1 and z = L−|o|..L−1, again exchanged by the high node with offset 0.
So this node with weight L−|o| and the high zero node with weight |o| make a full exact split. In the same way a high node with offset o and the *low* zero node do. Take each of these with the factor c/(L−|o|). The leaves the two zero nodes still have, by the condition ≥ 0, are spread evenly over all y, which is exact for offset 0.
The factors add up to 1, since every split places L leaves in all and so do the given counts. ∎

*In words:* enough is that the two nodes next to the free block (for a core with one colour at each end, s = 0) carry about as many leaves as the average distance of the other nodes from the middle, at most about N each.

**Without the condition.** Spread every node's leaves evenly over all y: then misses ≤ 2·(average of |o| over the leaves).

**It must fail when** (counts of numbers and lengths only):
* *leaves far from the middle:* if all offsets are ≥ 0, a length z < t needs a node with offset < t, so misses ≥ 2·(t − (leaves on nodes with offset < t)), for every t (an absent length means another is doubled). For the huge star on number 0 of a path of 20 or 40 this gives 18 and 38: exactly what the scan found.
* *one end empty:* if all leaves are at the low end with offsets ≥ 0, the z's add up to Σco more than the y's. That sum is spread over at most L+N values of t, so for some t the count of lengths below t is short by at least Σco/(L+N), and misses ≥ twice that.

| leaves only at the low end of a path ([scan](one_plan9.out)) | lower bound | found | 2 × average offset |
|---|---|---|---|
| core 30 | 15.2 | 15.8 | 16 |
| core 60 | 28.2 | 30.3 | 31 |
| core 120 | 50.8 | 58.1 | 61 |

So with the inner nodes held at the ends, a condition is unavoidable. Theorem B removes it by letting the inner nodes move.

*ONE_PLAN section 3 (the rounding), read line by line: no gap.* One word to fix: a dyadic row is held while it has more than 2Δ fractional unknowns (their *number*, not their total). The last step is right because the count after moving, at t, is at most the count before moving at t+ρ+1.

## 2. Tools for Theorem B

K is a constant that may change. *Time* = numbers given out so far. *Low* nodes take 0, 1, 2, …, *high* nodes n−1, n−2, …. The *tag* of an edge is the time its child (for a leaf edge: the leaf) is placed; its *slot* is n−1−length. A *hub* is a non-leaf with leaves. From [below_half_B](../../notes/proofs/below_half_B_31dec.md), quoted as **B**:

* **Counting (B, Lemma 1).** Error ≤ 1 + (largest number of low–high edges, parent placed first, that are open at one time) + (largest |#slots < x − #tags < x| over the other edges). Any edge may be given up at cost 1.
* **Filling (B, Lemma 2).** Steps 1..S; boxes J, stretches of consecutive steps, with weights w_J ≥ 0. There are z_i ≥ 1 with z_i = 1 + z_i·Σ_{J∋i} w_J/Z_J, Z_J = Σ_{i∈J} z_i. In words: step i lasts z_i, holds one node of its own, and every box is used up at a constant rate over its whole length. *Any* boxes with any weights can be met exactly.
* **Order and signs (B, Lemmas 3, 4).** Vectors in R^d with entries ≤ 1 and sum 0 can be ordered with all partial sums ≤ d; and for vectors in a given order there are signs with all partial sums ≤ 2d.

**Shared stretch.** Plan as if low and high numbers were always used equally: at time y, y/2 of each. Let a low hub sit at time s and a high hub at time t, and let each give the same amount of leaves, spread evenly over the times between s and t; the low hub's leaves go high, the high hub's go low.
*Slots:* (s+y)/2 for the first, from s to (s+t)/2; (t+y)/2 for the second, from (s+t)/2 to t. Together even between s and t, **exactly like the tags**. It does not matter which hub comes first. And low and high numbers are used equally all the way. ∎ (B's pair box, for P = Q.)

**Lone stretch.** A hub at time s spreads leaves evenly over [s, n], half of them to each side. For a low hub: slots (s+y)/2, from s to (s+n)/2, and, for low leaves of length (y−s)/2, slots n−(y−s)/2, from (n+s)/2 to n. Even over [s, n], like the tags. High hub: the same with the sides exchanged. ∎

## 3. Proof of Theorem B

Let T′ be the tree of the N non-leaves, rooted. (n = 2: trivial.) If N ≤ log₂ n put all of T′ into U below; every claim then holds with no pieces and |U| = N. Otherwise put **X = √N, E = √(N/log₂ n)** ≥ 1.

**Cut, by nodes and by leaves.** With a threshold ω: go up from the bottom of T′; whenever the part not yet cut at and below a node has more than X nodes or carries more than ω leaves, put the node into U and cut that part away. Afterwards every component of T′ − U (a *piece*) has at most X nodes and at most ω leaves.
Do this first with ω = L/E, L the number of leaves. Let C be the number of leaves *not* hanging at U. If C is less than half of what it was before the round, and not 0, do another round, with ω = C/E. A round adds at most (leaves present)/ω = E nodes for leaves, and node cuts are at most N/X in all, since a cut part is gone for good. There are at most log₂ n + 1 rounds. At the end

  |U| ≤ N/X + E(log₂ n + 1) ≤ K√(N log₂ n), and every piece carries at most ω ≤ 2C/E leaves. (1)

(C = 0: ω = 0.) Each piece but at most one hangs by its top node, the *contact*, at a node of U. Let there be k ≤ N pieces, with S = N − |U| nodes in all; m̄ = S/k ≥ 1 and c̄ = C/k are the averages.

**Order and sides.** Order the pieces by (nodes/X, leaves/ω) minus the average: after j pieces the number of nodes is jm̄ ± 2X, of leaves jc̄ ± 2ω. (2)
Two-colour each piece; one colour is low, the other high, and which is which is free. Choose by signs with the vector (±1 for the contact low or high; low minus high nodes, over X; leaves at low hubs minus leaves at high hubs, over ω): all three differences stay within 6, 6X, 6ω after every piece, so within 6, 7X, 7ω at every moment. (3)

**Steps and boxes.** Steps = the S nodes of the pieces, piece by piece in that order, parents first. Line up the leaves of the low hubs, in step order, and those of the high hubs, in step order. **Match the u-th leaf of the one line with the u-th of the other.** Each match is a shared stretch between its two hubs: a box from the earlier to the later hub, weight 2.
The unmatched rest of the longer line, at most 7ω leaves, gets lone stretches: boxes from the hub to the end. The leaves at U get one lone box over all steps. The filling lemma gives z. Time runs over [0, n′], n′ = n − |U| (U itself is placed before, all low; add |U|); step i begins at S_i = Σ_{j<i} z_j. Now the plan is **exact**: at every moment the rates of nodes and leaves add up to 1.

**The pieces begin evenly.** Let b_i be the number of leaves at hubs in steps before i, and c_U the number at U. Then S_i = (i−1) + (c_U/n′)·S_i + (matched and lone leaves planned before S_i). A match with both hubs before i is planned wholly before S_i, one with both hubs at i or later wholly after. The matches with one hub on each side number at most 7ω, *because the lines are matched in step order* and by (3) their lengths up to i differ by at most 7ω. Lone rest: at most 7ω. So

  (1 − c_U/n′)·S_i = (i−1) + b_i ± Kω, and 1 − c_U/n′ = (S+C)/n′ = k(m̄+c̄)/n′.

At the start of piece j+1, (2) gives: it begins at time **j·n′/k ± Δ·n′/k with Δ = K(X+ω)/(m̄+c̄) ≤ K(X + N/E)**, since m̄ ≥ 1 and ω ≤ 2kc̄/E ≤ 2Nc̄/E. So

  the number of contacts before time y is ky/n′ ± (Δ+1), and by (3) half of them are high, half low, up to Δ+K. (4)

**Rounding.** For every leaf choose one whole time cell and one side, with the chances given by the plan, by the [lemma for a choice per item](../../notes/proofs/even_branches_B_31dec.md) (its section 3; Beck and Fiala's method), so that all prefix counts of (i) leaves by time, (ii) low leaves by time, (iii) leaf edges by planned slot differ from the plan by at most ρ = K(log₂ n)². Then go through all items in order of planned time, each taking the next free number at its end.

**Real against plan.** Items planned before y number y ± (ρ+K); low ones y/2 ± K(X+ρ), since boxes use both sides equally and by (3) the steps do up to 7X. With U in front: every number used differs from its planned place, and every real time from its planned time, by at most δ = K(X + |U| + ρ).

**Count the edges** (counting lemma).
* *Child in U:* given up, at most |U|.
* *Inside pieces:* low–high, parent first, pieces walked one after another: at most X open.
* *Leaf edges:* planned slots and tags have the same law, by the two stretches (hubs in U: a lone stretch from time 0), of density at most 1. Rounding costs ρ, a shift of slots or tags by δ costs K(δ+ρ).
* *Contact edges:* the parent is in U, low, number < |U|. A high contact at time y has slot y/2 ± δ, a low one length y/2 ± δ, so slot n − y/2 ± δ. By (4) the number of slots below x is kx/n′ up to K(Δ+δ), for x ≤ n/2 from the high ones, and for x ≥ n/2 from the low ones too. The tags below x number kx/n′ up to K(Δ+δ), too (here k/n′ ≤ 1).

Total: K(X + |U| + N/E + (log₂ n)²) ≤ K(√(N log₂ n) + (log₂ n)²). ∎

**What was used from before, what is new.** Pair box, filling lemma, order and signs: page B (its first writer [`BELOW_HALF.md`](BELOW_HALF.md)). New: matching the two lines of leaves in step order, so that the boxes can be anything and the exact plan costs only one piece's leaves; the cut by leaves in rounds; planning with equal use of both sides, which leaves can do and larger branches cannot.

## 4. The plan run on real trees

[`shared_leaves.py`](shared_leaves.py) builds the numbering (`sh shared_leaves.sh`, [output](shared_leaves.out)). Order, signs and rounding are simple greedy stand-ins, so this tests the plan and not the constants. Better of two choices of (X, E); every numbering is checked to be one-to-one and its error counted from the edges.

| inner tree, leaf counts | N | n | error | √N | √n | no order | no sides | no sharing |
|---|---|---|---|---|---|---|---|---|
| star, skew | 100 | 20,053 | **17** | 10 | 142 | 78 | 80 | 62 |
| star, skew | 400 | 200,187 | **46** | 20 | 447 | 352 | 297 | 221 |
| star, skew | 1200 | 120,565 | **73** | 35 | 347 | 1093 | 686 | 623 |
| star, geometric | 1200 | 101,983 | **82** | 35 | 319 | 485 | 554 | 554 |
| root, legs of 2, skew | 1200 | 120,605 | **51** | 35 | 347 | 531 | 334 | 324 |
| root, √N stars, geometric | 1200 | 101,950 | **77** | 35 | 319 | 100 | 169 | 49 |
| path, skew | 1200 | 120,581 | **33** | 35 | 347 | 35 | 39 | 39 |
| random, geometric | 1200 | 101,412 | **47** | 35 | 318 | 111 | 73 | 61 |
| 3 levels, equal | 1200 | 121,200 | **16** | 35 | 348 | 16 | 213 | 101 |

All 108 runs (six inner shapes; equal, very uneven and geometric leaf counts; N = 100, 400, 1200; n = 241 to 200,400): error at most 2.4·√N. The ratio's maximum grew slowly, 1.7, 2.3, 2.4 for the three N. The star with geometric counts is the worst, 82 at N = 1200, where √n is 319 and √(N log₂ n) is 141. When n is only about 4N the gain over √n is small or nil (63 against 73). In a few runs with few, large pieces, lone stretches alone did a little better.

The three controls leave out one step each: the order (heaviest pieces first), the choice of sides, the shared stretches (all leaves in lone stretches). With many pieces and uneven leaf counts each of them matters.

[`two_ends.py`](two_ends.py) ([output](two_ends.out)) builds the split of Theorem A in exact fractions on 552 random cases, and compares slots with tags for the two stretches.

## 5. A core spread over the whole line: what the misses measure

An edge of length at least n−t joins a number below t to one of the top t. So for every t

  **misses ≥ 2·(t − (core edges that long) − (leaves on core nodes within t of an end)).**

(The factor 2: a length that is absent is doubled elsewhere. A node at distance r < t from its end can use at most t−r of its leaves.) Against the scan's own cases ([script](long_lengths.py), [output](long_lengths.out)): 94 of 96 misses explained in the worst random core, 56 of 99 and 28 of 46 for the path with one heavy node; but 0 of 30 and 0 of 4 in two others, so further inequalities are at work. Equal counts: bound 0, misses 0.
With the same places but the heaviest nodes outermost, the bound is 0 in all 12 cases. That shows only that *this* obstruction goes: the core's own edge lengths are then no longer even. In plain words: **leaf-heavy nodes must sit near the ends**, and choosing places for that competes with the core's own lengths.

## 6. Leads, not proved

* *Small branches instead of leaves.* For branches of fewer than h nodes, h fixed, match separately for each pair (nodes of the contact's colour, other nodes); a match then still uses both sides equally, and signs are chosen in about h² more coordinates. This should give K_h(√(N_h log n) + (log n)²), N_h = nodes with at least h nodes at or below them. Not written out.
* *Every tree.* The matching in step order replaces the windows of [`EXPONENT_DOWN.md`](EXPONENT_DOWN.md) here. Whether it lowers 6/13 is open: with large branches a match no longer uses both sides equally.
* *The factor √(log n)* comes from the rounds of the cut only.

## 7. Prior work

* [Liu, arXiv:2612.24069](https://arxiv.org/abs/2612.24069) ([our notes](../../notes/papers_read_6_liu.md)): with at least 10^1500 edges per inner node the tree is *graceful*. That is stronger there; Theorem B speaks about every number of leaves.
* All leaves at the node numbered 0: Classical. Rounding: Beck and Fiala 1981. Order: Steinitz 1913, Grinberg and Sevastyanov 1980; signs: Bárány and Grinberg 1981 (proofs of the forms used are in B).
* Nearest results on the line, without a rate: [Letzter, Pokrovskiy, Williams](https://arxiv.org/abs/2511.11331); [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577); see [`lit_nearly`](../../notes/lit_nearly_31dec.md). No new search was made in this unit.

## 8. Where to attack

1. The claim that matches crossing step i number at most 7ω (uses (3) in the middle of a piece).
2. The rounds of the cut: a later round cuts inside pieces of an earlier one; every new component still hangs by its top node at U.
3. Low leaves of a low hub in a lone stretch: the real number may fall below the hub's by up to 2δ; the length is then still within 2δ of the plan.
4. Contacts are tagged with their own time, and (4) needs only the number of contacts before y, not which piece is large.

## Words

| word | plain meaning | example (figure) |
|---|---|---|
| inner node, N | a node that is not a leaf | 5 of the 23 |
| hub | an inner node with leaves | the four coloured ones |
| offset | how far a core node sits from the place next to the free block | |
| time, tag, slot | how many numbers are given out; when an edge's child is placed; n−1−length | |
| shared stretch | a low and a high hub placing equally many leaves in the same stretch of time | top left |
| lone stretch | one hub spreading leaves evenly to the end, both sides | |
| U, piece, contact | nodes cut out; what is left; a piece's top node | black; the coloured stars; 18, 7, 1, 14 |
| misses | lengths absent or doubled, in total | |
