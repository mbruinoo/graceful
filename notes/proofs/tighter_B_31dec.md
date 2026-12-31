# Every tree: the k-th shortest edge within (5/4)√(2n) + 3n^(1/3) + 8n^(1/6) + 20 of k (reader B, 31 Dec 2026)

**Theorem.** Every tree on n ≥ 3 nodes can be numbered 0, 1, …, n−1, each number once, so that for every k = 1, …, n−1 the length of the k-th shortest edge is
within **(5/4)·√(2n) + 3·n^(1/3) + 8·n^(1/6) + 20** of k. (5/4·√2 < 1.77.)

(The *length* of an edge is the difference of the numbers at its ends.) The proof is by hand and cites no theorem.

**Reader B's check: passed.** [`TIGHTER_CONSTANT.md`](../../src/blurred/TIGHTER_CONSTANT.md) is right: the theorem and its two bounds E⁻, E⁺ hold as stated, with its
construction unchanged. The repairs are in §6. [Referee A](../../tools/meet/referee/tighter_A.md) was read first; this file was written from the page, and the
program in [`check_tighter_B/`](check_tighter_B/) before the writer's and referee's programs were opened. No status is set here.

![A tree of 15 nodes cut into five pieces, numbered by the check program](../../figures/tighter_B.png)

*A real run ([script](../../src/figs/tighter_B.py)), n = 15, h = 4: every k-th length is within 1 of k.*

## Words

| word | plain meaning | in the picture |
|---|---|---|
| cut node, piece | σ nodes are removed; the connected parts left, each of at most h nodes, are pieces | one cut node, 0; five pieces |
| chosen edge, contact | one edge from each piece to a cut node; its end in the piece | dashed; contact 4 in the purple piece |
| leftover edge | the other σ−1 edges at cut nodes | none here |
| low, high | the low nodes get 0, 1, 2, …, the high nodes n−1, n−2, … | |
| index of a node | how many nodes of its kind (low or high) were numbered before it | low: the number itself; high: n−1−number |
| time of a node | how many nodes were numbered before it | |
| tag of an edge | time of its child end (chosen edge: of the contact; leftover edge: of the cut node that is the child) | |
| slot of an edge | n−1−length | length 14−0 would be slot 0 |
| early, late | a contact of the other kind (low/high) than its cut node, or the same kind | cut node 0 is low: contact 4 is late, contact 11 early |
| D | (low nodes used) − (high nodes used), at any moment, or among some of the nodes | |
| stream | the pieces of one size s ≤ s₀; stream B: all larger pieces | |

## 1. The numbering

Fix whole numbers 1 ≤ h < n and 0 ≤ s₀ ≤ h.

**Cut.** Root T. Going up from the leaves, whenever the part of a node's subtree not yet cut away has more than h nodes, make it a cut node and cut that part away.
Each cut takes at least h+1 nodes, so there are 1 ≤ σ ≤ n/(h+1) cut nodes. The components of what is left are the *pieces*, P of them, with M = n−σ nodes;
let κ = P/M ≤ 1.

**Chosen edges.** A piece not holding the root gets the edge from its top node to the parent (a cut node). The piece holding the root, if any, gets an edge to one of its
cut children. So every chosen edge has a cut end and a contact, and there remain (n−1) − (M−P) − P = σ−1 **leftover edges**. In each of them one end is a cut node
that is the *child* of the other end, and different leftover edges have different such children.

**Cut nodes first,** parents before children, low and high by turns. So their indices are at most (σ−1)/2, and afterwards D is 0 or 1.

**Inside a piece:** start at the contact; go parents before children (the piece rooted at the contact); colour the piece in two colours, and whenever possible take next a
node of the colour that is so far behind in this piece; among the available nodes of the wanted colour, or of the other if there is none, take one with children if
there is one. One colour will be low, the other high.

**Claim.** If b is the final value of (contact's colour − other colour), every partial value d lies in [min(0,b) − 2, max(0,b) + 2].
*Proof.* While a node of the wanted colour is available, |d| stays ≤ 1, or returns towards 0. Suppose none is available. All available nodes then have the other colour.
If one of them has a child, we take such a node; its child has the wanted colour and is taken next; so d moves one step away and then back, staying within 2 of 0.
If none has a child, then every node not yet taken is available (otherwise the highest untaken ancestor of an unavailable node would be an available node with a child),
so all have one colour, and d runs monotonically from its present value, at most 2 in size, to b. ∎

**Streams.** Stream s (1 ≤ s ≤ s₀) holds the pieces with s nodes, stream B those with more than s₀. For a piece let β be (low − high) of the piece if its contact is
early; if it is late, it is −β. In each stream, form pairs among the pieces with β ≥ 0 and among those with β < 0. At most one of each sign is left; these (one or two
pieces) form the *left-over unit*. Pairs and the left-over unit are the *units*; a unit's pieces are numbered consecutively.

In stream s the units come in any order. In stream B, with U units and N nodes, ā = N/U ≤ 2h: if the first i units have at most iā nodes take next a unit of at least
ā nodes, else one of fewer. One is always left, as the remaining units average at least ā in the first case and less in the second. By induction the first i units have
S_i nodes with **iā − ā ≤ S_i ≤ iā + 2h − ā**.

**Early or late.** D is the stream's own difference. For a pair: one contact early, one late. Say |β₁| ≥ |β₂|. If D ≥ 0 before the pair, the piece that lowers D by
|β₁| goes first (for β ≥ 0 that is piece 1 late, piece 2 early; for β < 0, piece 1 early, piece 2 late); if D < 0, mirrored. For the left-over unit, each piece goes the
way that brings D towards 0.

**D in a stream.** Let m be the largest piece size (s, or h). Between units |D| ≤ m: a pair takes D ≥ 0 to D − |β₁| ∈ [−m, m] and then to D − |β₁| + |β₂|, which is
in [0, D] or of size at most |β₁| ≤ m; a left-over piece gives |D ∓ |β|| ≤ max(|D|, |β|). Inside a unit, by the claim, |D| ≤ m + 2.

**Merging.** Put the streams' node sequences into one, each keeping its order, so that among the first x nodes each stream j has x_j with **|x_j − α_j x| < 1**,
α_j = N_j/M. *Proof.* We need the i-th node of stream j at a position in [r, d], r = ⌊(i−1)/α_j⌋ + 1, d = ⌈i/α_j⌉ (then α_j x − 1 < x_j < α_j x + 1).
Fill positions 1, …, M, each with the released unfinished node of smallest d. The nodes of stream j with a ≤ r and d ≤ b have i−1 ≥ α_j(a−1) and i ≤ α_j b,
so number at most α_j(b−a+1); over all streams at most b−a+1. Were some node with d = b not placed by b, let a−1 be the last position ≤ b that is empty or holds a
node with d > b (a = 1 if none). Positions a..b hold nodes with d ≤ b, released at a or later, and the late node is one more such: b−a+2 of them. Impossible. So every
node meets its d, never before its r, and M nodes fill M positions. ∎

The whole numbering: cut nodes, then this merged sequence. It uses each of 0, …, n−1 once.

**The total D.** At every moment |D| ≤ D* := h + s₀(s₀+5)/2 + 3: at most 1 from the cut nodes, s+2 from stream s, h+2 from stream B.

## 2. The count

For t = 0, …, n−1 let e = (number of edges longer than t) − (n−1−t), and K = n−1−t. An edge is longer than t exactly if its slot is < K. The tags of the n−1 edges
are the times 0, …, n−1 except one time below σ (that of the cut node at the cut end of the root piece's chosen edge, or of the root). So #(tags < K) is K or K−1, and

  e = Σ over edges ([slot < K] − [tag < K]) + (0 or −1).

**Edges inside pieces.** Parent of index p, child of the other kind with index q: slot = n−1−length = p+q. The child's time is (number of p's kind before it) + q ≥ p+1+q,
so slot < tag, and each term is 0 or 1. Also q ≥ number of nodes of the child's kind before the parent, so slot ≥ time of the parent. So a term is 1 only if the parent
is placed before time K and the child is not: an *open* edge. A stream has at most one piece partly placed, with at most (size − 1) open edges. Hence these edges
contribute **between 0 and h−1 + s₀(s₀−1)/2**, and 0 if K < σ (the parent's time is at least σ).

**Leftover edges.** Tags are distinct times of cut nodes, all < σ. For K ≥ σ every tag is < K: the sum is **in [−(σ−1), 0]**. For K < σ it is at least −K and at most
σ − K. For K < σ/2 it is also at most K, *if n ≥ σ + D* + 2*: an edge with slot < K is either between a low and a high node with slot = sum of indices, so both ends
have index < K; or between two of one kind, of length |u−w| > n−1−K, where one end has index u ≤ (σ−1)/2 and the other w ≤ (n−1+D*)/2; that needs
2K > n−1−D* ≥ σ+1, which is false. So the edges with slot < K lie among at most 2K nodes: at most 2K−1 of them (if K ≥ 1). At least K−1 leftover edges have tag < K
(the K cut nodes of times < K, but for at most one). The difference is at most K. So for every K < σ: at most σ−K if K ≥ σ/2, at most K if K < σ/2.

**Chosen edges.** A cut node of index u, a contact of index w, placed at time y. Among the first y nodes the two kinds number (y ± D)/2, so w = (y ± D)/2 with |D| ≤ D*.
* Early: slot = u + w. If slot < K then y < 2K + D*. If y < 2K − σ + 1 − D* then slot < K.
* Late: all cut nodes came before, so w > u, and slot = n−1−(w−u): slot < K iff w ≥ n−K+u. So slot < K implies y ≥ 2n−2K−D*, and y ≥ 2n−2K+σ−1+D* implies slot < K.

Let Ee(y), El(y) count the early and late contacts of time < y. Then the chosen edges' sum C = #(slot<K) − #(tag<K) satisfies

  C ≤ Ee(2K + D*) + [El(n) − El(2n−2K−D*)] − Ee(K) − El(K),
  C ≥ Ee(2K−σ+1−D*) + [El(n) − El(2n−2K+σ−1+D*)] − Ee(K) − El(K).

**Ideal value.** Put f(y) = y − σ clipped to [0, M] (the piece nodes before time y), and replace Ee(y), El(y) by (κ/2)·f(y). Using M = n−σ:

* upper: f(2K+D*) + M − f(2n−2K−D*) = clip(z, 0, M) + clip(z−M, 0, M) = clip(z, 0, 2M), with z = 2K + D* − σ;
* lower: the same identity with z = 2K − 2σ + 1 − D*.

Subtracting 2f(K): for K ≥ σ the ideal C lies in **[−(κ/2)(D*−1), (κ/2)(σ + D*)]** (in the lower case z ≤ 2M since K ≤ n−1); for K < σ it lies in
**[0, (κ/2)((2K−σ)⁺ + D*)]**.

## 3. Real minus ideal, stream by stream

For stream j, after x piece nodes of the merged order, let c be the number of its pieces started, g = (early contacts among them) − c/2, and
t = c − x·P_j/M (contacts minus their even share). Early contacts minus their share are g + t/2, late ones −g + t/2. At x = M: t = 0 and g = λ, the value for the whole stream.
So the difference between C (the bounds above) and its ideal is the sum over streams of

  g(x₁) − λ + g(x₂) + t(x₁)/2 − t(x₂)/2 − t(x₃)  (x₁, x₂, x₃ some positions, different in the two bounds).

**g.** Finished pairs add 0, a pair in progress ±1/2, and only the left-over unit (one block, total λ ∈ [−1, 1]) adds more. So g ∈ [min(0,λ) − 1/2, max(0,λ) + 1/2], and
therefore **|g(x₁) + g(x₂) − λ| ≤ 1 + |λ| ≤ 2**.

**Stream s ≤ s₀.** c = ⌈x_j/s⌉ and x_j = α_j x + δ with |δ| < 1, α_j x/s = x P_j/M. So t ∈ (−1/s, 1). Each stream's sum is **in (−4, 4)**.

**Stream B.** x_B = α x + δ, α = N/M, so t = c − x_B/q + δ/q, where q = N/P is the average piece size, s₀+1 ≤ q ≤ h, and |δ/q| < 1. Put r = h/(s₀+1).
Let ε = 1 if the left-over unit is a single piece, else 0; so P = 2U − ε and ā/q = 2 − ε/U. Let i < U units be complete, j ∈ {0,1,2} pieces of the next started,
and ε_i = 1 if a single left-over is among the complete ones: c = 2i − ε_i + j.
* S_i ≥ iā − ā gives x_B/q ≥ (i−1)(2 − ε/U) (and x_B ≥ 0), so c − x_B/q ≤ 5.
* x_B ≤ S_{i+1} ≤ iā + 2h gives x_B/q ≤ i(2 − ε/U) + 2r, so c − x_B/q ≥ j − ε_i + iε/U − 2r ≥ −2r − 1.

So t ∈ (−2r−2, 6) (and t = 0 at x = M). Hence stream B's sum is **in (−r−12, 3r+8)**.

## 4. The two bounds

Add the three kinds of edge. With the 0 or −1 from the tags:

  e ≤ max( h−1 + s₀(s₀−1)/2 + (κ/2)(σ+D*),  σ/2 + (κ/2)D* ) + 4s₀ + 3r + 8,
  −e ≤ σ + (κ/2)(D*−1) + 4s₀ + r + 12.

(First entry of the max: K ≥ σ. Second: K < σ, where leftover plus chosen give at most σ−K + (κ/2)((2K−σ)⁺ + D*) for K ≥ σ/2, which is ≤ σ/2 + (κ/2)D* as κ ≤ 1,
and K + (κ/2)D* for K < σ/2.) Both are within the page's

  **E⁻ = σ + (κ/2)(D*+2) + 5s₀ + r + 12,  E⁺ = max(h + κσ/2, σ/2) + s₀(s₀+1)/2 + (κ/2)(D*+2) + 5s₀ + 3r + 12,**

so **−E⁻ ≤ e ≤ E⁺ for every t, whenever n ≥ σ + D* + 2.** (The sharper pair is what was proved; the page's is kept for its numbers.)

## 5. End of the proof

**From e to lengths.** Exactly t − e(t) edges have length ≤ t, and e is whole. Hence, as on [the earlier page](every_tree_B_31dec.md), §3, the k-th shortest length is
in [k − E⁻, k + E⁺]: if k + ⌊E⁺⌋ ≤ n−1 at least k edges have length ≤ k + ⌊E⁺⌋; if k − ⌊E⁻⌋ ≥ 2 at most k−1 have length ≤ k − ⌊E⁻⌋ − 1; the other cases are trivial.

**Small n.** A length and k differ by at most n−2, so where the bound is at least n−2 there is nothing to prove. The bound minus n is concave in n and above −2 at n = 3 and
at n = 60 (61.2 against 58), hence for all n between.

**n > 60.** Take h the least whole number with 2h² ≥ n, and s₀ = ⌈c⌉−1 where c = (2h)^(1/3). Then h < √(n/2)+1, σ ≤ n/(h+1) < √(2n) ≤ 2h, s₀ < c ≤ h.
The condition n ≥ σ+D*+2 holds: at n = 60 (h = 6, s₀ = 2, D* = 16) the right side is at most 10 + 16 + 2 = 28, and it grows more slowly than n.
E⁻, E⁺ grow with κ ≤ 1, and at κ = 1, E⁻ ≤ E⁺ (as h ≥ σ/2, and the other terms of E⁺ are larger). Now

  E⁺ ≤ (3/2)h + σ/2 + (3/4)s₀² + (27/4)s₀ + 3h/(s₀+1) + 29/2 ≤ (5/4)√(2n) + 16 + (9/4)c² + (27/4)c,

using h < √(n/2)+1, σ < √(2n), s₀ ≤ c, and 3h/(s₀+1) ≤ 3h/c = (3/2)c². Put a = √(2n). Then 2h < a+2 and c ≤ a^(1/3) + (2/3)a^(−2/3), so

  (9/4)c² + (27/4)c ≤ (9/4)·2^(1/3)·n^(1/3) + (27/4)·2^(1/6)·n^(1/6) + 3a^(−1/3) + a^(−4/3) + (9/2)a^(−2/3) ≤ 2.84 n^(1/3) + 7.58 n^(1/6) + 3.3

for n > 60 (a > 10.9). The total is at most (5/4)√(2n) + 3n^(1/3) + 8n^(1/6) + 20. ∎

**Comparison with the earlier bounds.** For the closed formula, "smaller than √(10n)+3" reads (√10 − (5/4)√2)√n > 3n^(1/3) + 8n^(1/6) + 17. Divided by √n the right
side only falls, so it is enough to check one n: it holds from **n = 5,529**. In the same way it is below 4√n from **n = 1,233**.

## 6. Repairs to the page

1. **"Half of the contacts are early, up to 1"** is not true: with a two-piece left-over unit it is up to 3/2 (as referee A says). §3 above uses g ∈ [min(0,λ)−½, max(0,λ)+½]
   at two places at once; the page's allowances (5 per small stream, 3r+8 and r+10 for stream B) then suffice with room on the small streams. Stream B's lower side is
   r+12 here, not r+10; it is still inside E⁻, because the ideal count is better than the page's.
2. **E⁻ by one** (referee A's repair 3): not needed; E⁻ holds as written.
3. **The numbers 1,701, 361 and 2,116 do not come from the displayed formula.** They are for E⁻, E⁺ of the count with κ = 1, σ = n/(h+1) and the best s₀. For the theorem's
   formula they are **5,528, 1,232 and 2,168**. The page should say which it quotes.
4. **Tijdeman's theorem is not needed:** §1 proves what is used (error < 1). Tijdeman, *The chairman assignment problem* (1980), has this first and sharper; not read here.
5. **The short stretch near K = n/2** disappears: the two clipped rows add up exactly (§2).

**Credit.** The cut, chosen edges, filling from both ends and pairs: [reader B](every_tree_B_31dec.md) after [`EVERY_TREE.md`](../../src/blurred/EVERY_TREE.md). Streams, the
colour-behind order and cut nodes at both ends: the writer of [`TIGHTER_CONSTANT.md`](../../src/blurred/TIGHTER_CONSTANT.md). Merging: Tijdeman's chairman rule.

## 7. What a computer says, and what rests on it

[`check_tighter_B/run.sh`](check_tighter_B/run.sh) (under 1 minute; [output](check_tighter_B/check.out)). **The theorem rests on none of it.**

| what | result |
|---|---|
| all 3,045 rooted trees on 3–11 nodes, every h, s₀ ≤ 3; 20,000 random draws to 200 nodes | one-to-one, colour claim, unit order, D, merging, each stream's range, and both pairs of bounds hold |
| eight families at 1,000, 10,000, 100,000 nodes with §5's h, s₀, and 12 random settings each | all hold |
| controls (100,000 nodes and more): streams one after another; all contacts early; pairs pushing D away | each breaks the theorem's bound (14,935; 50,299; 4,670, against 773) |
| control: take the colour that is ahead | the colour claim breaks on 307 pieces |

**Machine only:** that the count's bounds with the *best* s₀ drop below √(10n)+3 exactly from 1,702 and below 4√n from 362, and the value 2,116 at 10⁶. They are not part of the theorem.

**Not checked:** the page's §6 (the lead towards 1.42√n, and the remark on κ near 0), and its other measured errors.
