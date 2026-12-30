# Three long legs on any tree with a 0 (reader B, 30 Dec 2026)

**What is shown.** Take three legs (bare paths) of a, b, c nodes with **a < b and b + 6 ≤ c ≤ 2a − 5**, and **any** tree H with a graceful
labelling that puts 0 on a node w. Hang the three legs at w. The result is graceful. Nothing else is asked of H.

The argument below is complete on this page: it uses no computation and no outside theorem. The method is Kotzig's stacking (1973);
the joining step is Lemma 2.1 of Huang, Kotzig and Rosa (1982); both are re-proved here in a few lines. First version:
[`FEWLEAVES.md`](../../src/largetrees/FEWLEAVES.md); referee A: [`fewleaves_A.md`](../../tools/meet/referee/fewleaves_A.md). No status is set here.

![legs of 12, 13 and 19 nodes: the six blocks and five cut edges](../../figures/three_legs_B.png)

## Words

| Handle | Plain meaning | Small example |
|---|---|---|
| S(a, b, c) | the spider with legs of a, b, c nodes (centre u not counted), n = a + b + c + 1 nodes | S(1,1,1): a node with three leaves |
| places | colour the nodes in two colours so that every edge joins two colours; number each colour 0, 1, 2, … separately | path of 3 nodes: places 0, 0, 1 |
| sum of an edge | the two places at its ends, added | places 0, 0, 1: sums 0, 1 |
| α-labelling in places | places whose edge sums are 0, 1, …, n − 2, each once. Label = place (one colour), n − 1 − place (other colour) turns it into a graceful labelling with every label of the first colour below every label of the second: an α-labelling | 0, 0, 1 gives labels 0, 2, 1 |
| P(n, s) | "the path of n nodes has an α-labelling in places with its first node on place s" | P(3, 1): places 1, 0, 0 |
| block, offset | a piece of the tree labelled by itself; stacked on others, its places are raised, colour by colour, by the number of nodes of that colour below | |
| cut edge | a tree edge joining two different blocks (not necessarily neighbouring ones) | dashed in the picture |
| h(n), g(n) | n/2 rounded down, rounded up | h(13) = 6, g(13) = 7 |

## 1. Two tools

**Turning inside out.** In each colour replace place t by (number of nodes of that colour) − 1 − t. A sum s becomes n − 2 − s,
so an α-labelling stays one.

**Stacking.** Order blocks from the bottom. Let each be α-labelled in its own places and raise them by their offsets. If a block of
m nodes has N nodes below it, every one of its sums goes up by N (the two ends of an edge have the two colours), so it uses the sums
N, …, N + m − 2. All places are still distinct in each colour. Hence the whole tree is α-labelled exactly when, for each boundary
between consecutive blocks, with M nodes below it, one cut edge has sum M − 1 (one cut edge for each boundary).

## 2. A fact about one path

**End sum.** In an α-labelling in places of the path on n nodes, the two end places add to h(n − 1). *Proof.* The sum of all edge sums
counts each place twice and each end place once. For n = 2r the places add to r(r − 1), so the ends add to
2r(r − 1) − (2r − 1)(r − 1) = r − 1. For n = 2r + 1 they add to r², and the ends add to 2r² − r(2r − 1) = r. ∎

## 3. The end-place lemma

**Lemma.** P(n, s) holds for every s with 0 ≤ s ≤ h(n − 1) (that is, n ≥ 2s + 1), except possibly when n = 4s + 1 with s ≥ 1.

*Proof.* **Zigzag:** places 0, 0, 1, 1, 2, 2, … have sums 0, 1, 2, …; so node i (from 0) on place h(i). This gives P(n, 0); read
backwards it starts on h(n − 1), giving P(2s + 1, s) and P(2s + 2, s).

**Adding lengths: P(m, s) and P(l, s) give P(m + l, s).** Stack the two paths, the first at the bottom, and join node m to node m + 1.
By §2 node m is on place h(m − 1) − s. Node m + 1 has the colour that has h(m) nodes among the first m, so it is on h(m) + s.
The sum of the joining edge is h(m − 1) + h(m) = m − 1, which is what §1 asks. The first node keeps place s. ∎ (step)

Now induct on s; s = 0 is done. Let s ≥ 1 and n ≥ 2s + 1, n ≠ 4s + 1.

* n = 2s + 1 or 2s + 2: zigzag.
* 2s + 3 ≤ n ≤ 4s: put s′ = h(n − 1) − s. Then 0 ≤ s′ < s, n ≥ 2s′ + 1, and n ≠ 4s′ + 1 (else h(n − 1) = 2s′ and s = s′). So
  P(n, s′) holds. The first node's colour has h(n − 1) + 1 nodes, so turning inside out moves it from s′ to s.
* n = 4s + 2: (2s + 1) + (2s + 1).
* n ≥ 4s + 3: write n = m + l with m = 2s + 1, or m = 2s + 2 if n − (2s + 1) = 4s + 1 (then l = 4s). In both cases l ≥ 2s + 2 and
  l ≠ 4s + 1, so induction on n gives P(l, s). Add lengths. ∎

(Kotzig 1973, Theorem 4, and Cattell 2007 state this with the converse: P(4s + 1, s) really fails for s ≥ 1. Only the direction
above is used here.)

## 4. The three-leg lemma

**Lemma.** If a < b and b + 6 ≤ c ≤ 2a − 5, then S(a, b, c) has an α-labelling in places with the centre u on the **largest** place
of its colour.

*Proof.* Node j of a leg (counted outwards from u) has colour j mod 2; u has colour 0. Put α = h(a), β = h(b), β′ = g(b), γ = g(c),
and let p = 2k, q = 2Q be even numbers chosen below. Six blocks, from the bottom: **A_c** (nodes 1 … p of leg c), **A_b** (nodes
1 … q of leg b), **E_c** (the rest of leg c), **E_b** (the rest of leg b), **W** (all of leg a), **u** (on place 0 in its block).
The five tree edges between blocks, and the sums §1 asks of them (nodes below the boundaries: p, p + q, c + q, b + c, a + b + c):

| cut edge | required sum |
|---|---|
| A_c – E_c (inside leg c) | p − 1 |
| A_b – E_b (inside leg b) | p + q − 1 |
| u – A_c | c + q − 1 |
| u – A_b | b + c − 1 |
| u – W | a + b + c − 1 |

The offsets (colour 0, colour 1) are: A_c (0, 0); A_b (k, k); E_c (k + Q, k + Q); E_b (Q + h(c), Q + γ); W (h(b) + h(c), β′ + γ);
u (α + β + h(c), —). So u is on α + β + h(c), the largest place of colour 0.

Solving the five equations in the order below gives the place each block must have at one node:

| solved from | block | node at which the place is forced | place inside the block |
|---|---|---|---|
| u – W | W | node 1 | g(a) − 1 |
| u – A_b | A_b | node 1 | x = β′ + γ − 1 − α − k |
| A_b – E_b (node q is the far end of A_b, on Q − 1 − x by §2) | E_b | node q + 1 | β′ − 1 − α |
| u – A_c | A_c | node 1 | y = γ + 2Q − 1 − α − β |
| A_c – E_c (node p is on k − 1 − y by §2) | E_c | node p + 1 | y − Q |

Each block is a path with one end prescribed, so §3 supplies it if the place is between 0 and h(length − 1) and is not the
uncovered pair. The end of W is g(a) − 1 = h(a − 1), the top; a zigzag read backwards does it for every a.

**Choice 1:** Q = α + β + 1 − γ, k = γ − 1. **Choice 2**, used only if under choice 1 the block E_b has 4z + 1 nodes and needs place
z = β′ − 1 − α ≥ 1: Q = α + β + 2 − γ, k = γ − 2.

| block | choice 1: nodes, place | why in range | choice 2: nodes, place | why in range |
|---|---|---|---|---|
| A_b | 2Q, β′ − α | β′ + γ ≤ 2α + β | 2Q, β′ − α + 1 | the same inequality |
| E_b | b − 2Q, β′ − 1 − α | Q ≤ α | 4z − 1, z | Q ≤ α |
| A_c | 2γ − 2, Q | α + β + 3 ≤ 2γ | 2γ − 4, Q + 1 | α + β + 6 ≤ 2γ |
| E_c | 1 or 2, 0 | | 3 or 4, 1 | |

None of these is the uncovered pair: A_b, A_c have even length; E_c has place 0, or place 1 on 3 or 4 nodes (not 5); E_b under
choice 1 is excluded by the rule, and under choice 2 has 4z − 1 nodes, which leaves remainder 3 on division by 4.

**The inequalities.** (i) β′ ≥ α + 1, since b ≥ a + 1. (ii) γ ≤ a − 2, since c ≤ 2a − 5; and 2α ≥ a − 1, so
γ + (b mod 2) ≤ 2α, which is β′ + γ ≤ 2α + β. (iii) γ ≥ g(b + 6) = β′ + 3 ≥ β + 3, which gives Q ≤ α in both choices and γ ≥ 3, so
k ≥ 1. (iv) α + β ≤ b since a < b, so α + β + 6 ≤ b + 6 ≤ c ≤ 2γ. (v) α + β ≥ a − 1 since a < b, and γ ≤ a − 2,
so Q ≥ 1. (vi) By (iii) Q ≤ α − 1, so q ≤ a − 2 < b and b − q ≥ 1; and c − p = c − 2γ + 2 or + 4, at least 1. So all six blocks are non-empty. ∎

## 5. The theorem and its corollaries

**Theorem.** If a < b, b + 6 ≤ c ≤ 2a − 5, H is any tree and w a node of H that carries 0 in some graceful labelling of H, then H
with legs of a, b, c nodes added at w is graceful.

*Proof* (Huang–Kotzig–Rosa's joining, written out). Label S(a, b, c) by §4 and turn places into labels: u gets λ, the largest of
the lower labels, and the upper labels are λ + 1, …, n − 1. Let H have m nodes, labelled g with g(w) = 0. Raise every upper label
of the spider by m − 1: its edge lengths become m, …, m + n − 2. Give each node v of H the label λ + g(v), with w = u on λ: the
lengths of H are 1, …, m − 1. The labels are 0 … λ, then λ + 1 … λ + m − 1 (H without w), then λ + m … m + n − 2. ∎

**Corollary 1 (six legs; no further source).** If two triples (a, b, c) and (a′, b′, c′) both satisfy the inequalities, the spider
with these six legs is graceful. *Proof.* Turn the α-labelling of S(a′, b′, c′) from §4 inside out: its centre goes to place 0,
hence label 0. Apply the theorem with H = S(a′, b′, c′). ∎ The smallest such spider has legs 12, 13, 19 twice (89 nodes).

**Corollary 2 (six legs, three arbitrary). Rests on an outside paper read only in our notes.** Panpa, Imnang and Wasuanankul
(2025), Theorem 3.2: every three-leg spider has a graceful labelling with 0 on the centre
([our notes](../papers_read_3.md); I did not open the paper). With that, any three legs may be added to one triple as above:
for example legs 1, 1, 1, 12, 13, 19 (48 nodes).

## 6. Attack on the first version (done before writing)

No error found in the lemma, the theorem or the two corollaries.

* **Cut edges** do not join neighbouring blocks (for instance u – A_c spans the whole stack). §1 only needs one cut edge per
  boundary; the first version's Words table says "between two neighbouring blocks", which should be corrected.
* **Equations, offsets, ranges:** re-derived; all agree with the first version.
* **Choice 2 is needed:** switching it off, 506 of the 20,825 triples with a ≤ 60 cannot be built.
* **The path facts:** the first version cited them. §3 proves the direction used, so nothing in the lemma now rests on a citation.
* **Hypothesis on H:** with w on 1 instead of 0 the same recipe failed in every one of 175,347 tries.
* **Not tested:** whether 6 and 5 in the inequalities can be lowered; whether the lemma or theorem is in print (no search by me).
  Referee A's quick search did not find it; the 1982 paper has since been read in our notes for its Lemma 2.1 and other results
  ([`LITERATURE.md`](../../LITERATURE.md)).

## 7. Machine checks, and what is machine-only

**Machine-only: nothing** in §§1–5. [`check_three_legs_B/run.sh`](check_three_legs_B/run.sh) (one thread, about 15 s), written
without reading the writer's or referee A's programs; no search is used to label any block, the code follows §3 and §4 literally
and every result is checked from the definition.

* §3: all 90,151 covered pairs with n ≤ 600. An exhaustive search for n ≤ 18 agrees that the uncovered pairs (4 of them) have no
  labelling. Control: two places swapped is rejected.
* §4: all 457,310 triples with a ≤ 150 (4,556 use choice 2), and 300 random ones with 200 ≤ a < 1000; no failure. Controls:
  without choice 2, 506 failures; with one cut-edge sum off by one, all 20,825 fail.
* §5: S(12, 13, 19) hung on 179,216 rooted labelled trees H (all with at most 7 nodes, a 1-in-37 sample with 8); 2,000 six-leg
  spiders from two triples; no failure. Control: w on 1, all fail.
