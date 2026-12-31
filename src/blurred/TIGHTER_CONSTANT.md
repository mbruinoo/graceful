# Every tree, at sizes one can run: 1.77√n in place of 3.17√n

**Theorem 3 (unrefereed; 31 Dec 2026).** Every tree on n ≥ 3 nodes can be numbered 0, …, n − 1, each number once, so that for every k the k-th shortest edge has length within

  **(5/4)·√(2n) + 3·n^(1/3) + 8·n^(1/6) + 20**  of k.  (5/4·√2 < 1.77)

The bound known before was √(10n) + 3 < 3.17√n + 3 ([reader B](../../notes/proofs/every_tree_B_31dec.md)). The form in section 4, with its constants, is smaller than that for every n > 1,701, and smaller than 4√n for every n > 361. At n = 10⁶ it is 2,116 against 3,165.

For very large n [`BELOW_HALF.md`](BELOW_HALF.md) has a smaller power; this page is for sizes in use. The construction is reader B's, with three changes.

![A small tree, a real run, the bounds](../../figures/tighter_constant.png)

## Words

| handle | meaning | small example (left picture) |
|---|---|---|
| cut node, piece | as on reader B's page: remove σ ≤ n/(h+1) cut nodes, all components (pieces) have ≤ h nodes | orange nodes 0 and 18, σ = 2 |
| contact, chosen edge | each piece has one chosen edge to a cut node; its end in the piece is the contact | blue arcs |
| leftover edge | the other σ − 1 edges at cut nodes | the orange arc |
| low, high, time, tag, slot | as in [`BELOW_HALF.md`](BELOW_HALF.md): the p-th low node gets p, the q-th high node n − 1 − q (from 0); time = nodes placed before; tag = time of the child (for a chosen edge: of the contact; for a leftover edge: of the cut node that is the child); slot = n − 1 − length | |
| early / late | a contact on the other side / the same side as its cut node | early: slot is index of the cut node + index of the contact |
| κ | (number of pieces)/(n − σ), between 0 and 1 | many single leaves: near 1 |
| D | \|low nodes used − high nodes used\|, its largest value over time | |

The error at t is (edges longer than t) − (n − 1 − t) = #(slots < K) − K with K = n − 1 − t. It equals the sum over edges of [slot < K] − [tag < K], up to 1.

## 1. What is lost in the old proof, and the three changes

1. **The leftover edges only pull down.** Their tags are the first σ times, so for K ≥ σ each contributes −1 or 0. **Edges inside pieces only push up:** if parents are placed before children, the slot is at most the tag. So their two worst cases do not add up.
2. **Small pieces run alongside the big ones.** The numbers of contacts then stay in step with time, also while a big piece is being placed.
3. **Cut nodes get numbers at both ends**, by turns, so their indices are below σ/2, not σ.

## 2. The numbering

Choose h and s₀ with 0 ≤ s₀ ≤ h. Cut. Cut nodes first, parents first, low and high by turns.

**Inside a piece:** start at the contact, parents first, and always take a node of the colour that is behind in this piece if one is available. *Claim: the difference of the two colours in the part placed stays between min(0, b) − 2 and max(0, b) + 2, b its final value.*
*Proof.* Suppose no node of the wanted colour is available. Take an available node, one with children if there is one. If it has a child, a node of the wanted colour is available next. If no available node has children, all nodes still to come are available and of one colour, and the difference runs monotonically to b. ∎

**Streams.** Stream s (1 ≤ s ≤ s₀): the pieces of size s, one after the other; stream B: the larger ones. For a piece let β = low nodes − high nodes if its contact is early (−β if it is late). In each stream pair pieces with β ≥ 0 among themselves, and those with β < 0; at most two pieces are left over, a last unit.
In a pair one contact is early and the other late. **D in one stream stays within the largest size m of its pieces, up to 2.** *Proof.* Say the stream's difference is D ≥ 0 between pairs, D ≤ m, and the pair has β₁, β₂ ≥ 0. Take the one with the larger β first and late, the other second and early: D goes to D − max β, in [−m, m], and then to D − |β₁ − β₂|, which is in [0, D] or at most |β₁ − β₂| ≤ m in size. Other signs: exchange early and late.
The pieces of the last unit each go the way that brings D towards 0. ∎
In stream B the units are ordered as on reader B's page (next a unit of at least average size if the total so far is at most average, else a smaller one).

**Merging.** (Tijdeman's rule for the chairman assignment problem, 1980.) The streams are merged into one sequence in which, after t nodes, each stream has had its share of t up to an error below 1.

## 3. The count

Assume n ≥ σ + D* + 2 (D* below); with the h of section 4 this fails only for n so small that the bound in Theorem 3 exceeds n, where there is nothing to prove.

All streams together: **D ≤ D* := h + s₀(s₀+5)/2 + 3** (stream s: s + 2; stream B: h + 2; cut nodes: 1).

**Inside pieces:** each edge contributes 0 or 1, and 1 only if it is open at time K (parent placed, child not): at most h − 1 + Σ_{s≤s₀}(s − 1). So between 0 and h − 1 + s₀(s₀−1)/2.

**Leftover edges:** for K ≥ σ between −(σ − 1) and 0. For K < σ at least −K, at most σ − K.

**Chosen edges, ideal count.** Suppose first that early contacts and late contacts each come at the even rate κ/2 from time σ on. An early contact with cut index u, placed at time y, has slot u + (y ± D(y))/2; a late one has slot n − 1 − (y ± D(y))/2 + u; and 0 ≤ u ≤ (σ − 1)/2. So the number of slots below K is at most the value for u = 0 with y moved by D* + 2, and at least the value for u = (σ−1)/2 with y moved the other way.
For K ≤ n/2: at most (κ/2)(2K − σ + D* + 2), at least (κ/2)(2K − 2σ − D* − 2), against κ(K − σ) tags. For K ≥ n/2 the same from the other end (count the late contacts that are missing). At no K do the shifts of early and of late contacts both matter, but for a stretch where both rows are complete. Hence for K ≥ σ

  −(κ/2)(D* + 2) ≤ #slots − #tags ≤ (κ/2)(σ + D* + 2),  and for K < σ: at least 0, at most (κ/2)((2K − σ)⁺ + D* + 2).

**Chosen edges, real against ideal.** *Stream s ≤ s₀.* After x of its nodes, between x/s and x/s + 1 contacts; x is right up to 1; half of the contacts are early, up to 1. So tags are off by −1/s to 1 + 1/s, early (late) contacts by −1 − 1/(2s) to 3/2 + 1/(2s). The difference in the count is at most 4; we allow 5.
*Stream B*, r = h/(s₀+1). When i units are complete, x lies between iā − ā and iā + 2h, ā the average unit. Pieces have more than s₀ nodes, so tags are off by −2r − 4 to 6, early (late) contacts by −r − 3 to 4. (The last unit may hold one piece only; this is what the extra 2 is for.) The difference is at most 3r + 8, at least −r − 10.
All constants left over (the 1 in the error formula, rounding of y, one or two contacts in the short stretch near K = n/2) are at most 4.

**Sum.** For every K

  **−E⁻ ≤ error ≤ E⁺,  E⁻ = σ + (κ/2)(D* + 2) + 5s₀ + r + 12,  E⁺ = max(h + κσ/2, σ/2) + s₀(s₀+1)/2 + (κ/2)(D* + 2) + 5s₀ + 3r + 12.**

(For K < σ no edge inside a piece counts, since the slots there are at least σ − 1; leftover and chosen edges give at most σ − K + (κ/2)(2K − σ)⁺ for K ≥ σ/2, and for K < σ/2 at most K, since after the subtraction of the tags at most 2K leftover edges can have both ends' indices below K: in both cases ≤ σ/2.) ∎

## 4. End of the proof

h = the least number with 2h² ≥ n, so h < √(n/2) + 1, σ < √(2n) ≤ 2h. E⁻ and E⁺ grow with κ ≤ 1. The main terms at κ = 1: E⁻: σ + h/2 ≤ √(2n)(1 + ¼) + ½; E⁺: h + σ/2 + h/2 ≤ √(2n)(½ + ½ + ¼) + 3/2. The rest is, in the larger case E⁺, ¾s₀² + 6.75s₀ + 3h/(s₀+1) + 14.5.
With s₀ + 1 = ⌈c⌉, c = (2h)^(1/3), this is at most 2.25c² + 6.75c + 14.5, where 2h < √(2n) + 2: 2.84·n^(1/3) + 7.6·n^(1/6) + 17 and terms that go to 0. As on reader B's page an error in [−E⁻, E⁺] puts the k-th length within max(E⁻, E⁺) of k. ∎
(The closed form was compared by computer with the best s₀ for all n from 3 to 40,000 and in steps of 1% to 10¹⁷; the numbers 1,701 and 361 come from the same run, and beyond 40,000 they follow from the closed form, since 1.39√n then exceeds the lower terms.)

## 5. Checks (`python3 tighter.py`, 10 s; output `tighter.out`)

* All 3,045 rooted trees on 3 to 11 nodes, every h, s₀ = 0 to 3: 104,561 numberings; 5,664 more for eight families to 500 nodes with random h, s₀. One-to-one; the claims on differences, on D in every stream and on D*, the merging, and −E⁻ ≤ error ≤ E⁺ with the real σ and κ: all hold. The constants are generous at these sizes, so this tests the recipe more than the bound.
* At n = 1,000, 10,000, 100,000 with the proof's h: largest error 1.40√n (the path; there σ alone). On stars, legs, stars mixed with leaves: 0 to 10.

## 6. Left

* The main terms are σ (leftover edges) and h (edges inside a piece). *Not checked:* the upper half has slack to give to the lower one. If the pieces at each cut node are spread evenly over time, every choice of order of the cut nodes shifts the whole error curve by a known amount between 0 and κσ/2; with a shift of κσ/4 both halves would be about √(2n), 1.42√n.
* For trees with few pieces per node (κ near 0) the same proof gives max(σ, h), so √n plus lower terms with h ≈ √n.

**Credit.** Cut, chosen edges, filling from both ends, pairs: [reader B](../../notes/proofs/every_tree_B_31dec.md) after [`EVERY_TREE.md`](EVERY_TREE.md). Merging: R. Tijdeman, *The chairman assignment problem*, Discrete Mathematics 32 (1980), cited from memory; the program asserts what is used of it at every step.
