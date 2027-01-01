# Referee A: the hole lemma and the limit on two holes (1 January 2027 UTC)

Brief: [holes referee](../../../notes/briefs/2027-01-01_holes_referee.md). Texts: [large rules](../../../notes/large_rules.md) §1, [two holes](../../../notes/two_holes.md) §1. Programs: [`work_holes_A`](work_holes_A) (`run.sh BUILDDIR`). AI reader.

## Verdict, a line per statement

| statement | verdict | checked by |
|---|---|---|
| Lemma H | No gap found, e = 1 and −1. | reading; program, P to 8 edges |
| Lemma H2 | No gap found. Nothing more is needed about w₂'s hole. | reading; program, P to 4 edges |
| k ≥ 2 gives p ≥ (k − 1)t | No gap found (for t ≥ 1). | reading only (the program's filter assumes it) |
| k = 1 and p ≤ t gives an α-labelled P with w next to the gap | No gap found; Theorem C's hypotheses hold. Also true at p = t + 1. | reading; program, P to 8 edges |
| "P at least as large as T′, unless P has an α-labelling" | Follows from the two lines above. | reading |
| "Cutting at a middle node always allows p ≥ t" | True if T′ may be only some of the branches; says nothing about how large t can then be. Reword or drop. | reading |
| Two holes need p ≥ t₁t₂ − max(t₁, t₂) (t₁, t₂ ≥ 1), so p ≥ t(t − 1) | No gap found, for the stated hole shape. The number part is exact. | reading; arithmetic to t = 40; labellings, P to 8 edges |
| "never both a fixed share of a large tree"; "n/4 each impossible once n > 12"; "j holes: p grows at least like t²" | No gap found, for the stated shape only. | reading |

The tables and other Observations of the two notes were not re-run.

## The attacks

* **Counting.** P has p + 1 nodes and p edges. "The numbers 0 … p + t except c + ekx" therefore forces all t hole numbers into 0 … p + t, and "lengths except kx" forces kt ≤ p + t. Worth saying in the clean page (t ≥ 0, k ≥ 1).
* **Joint.** w keeps c because g(w) = 0. y gets c + ek·g(y), which for y ≠ w runs once over the hole. The joint's number c is not in the hole (x starts at 1). The lengths are k times 1 … t. e only flips the side; both signs are the same argument. If w = v then c = 0 and e = 1.
* **H2.** T′ has t − t₂ edges. Its numbers are 0 … t except c₂ + e₂k₂x, so the hole of w₂ lies inside 0 … t by the count, before any stretching. After y ↦ c + eky the numbers P ∪ T′ leaves out are (c + ekc₂) + (ee₂)(kk₂)x and the lengths kk₂x, x = 1 … t₂. w₂ = w is allowed.
* **Theorem C case.** In C's terms the subtree is the unknown tree (m = t + 1 nodes) and the s = p other nodes are P's; s < m is p ≤ t. Every new edge is in P, so any new edge meeting the unknown tree is at w, which plays C's v (g(w) = 0). C (2) does not ask w to be numbered 0 in T, so any c is allowed. For e = −1 the numbers c − g(y) have the constant on the wrong side for C; mirror the whole (x → p + t − x) first, which C allows. Mirroring back, w is the smallest number above the gap: still next to it.
* **p = t + 1.** An edge of P not crossing the hole would need length ≥ t + 1 inside one side of at most p numbers; this does not occur at p ≤ t + 1 (for p ≥ 2). So the sentence can be "P is an α-piece, or p ≥ t + 2". The weaker form is not wrong.
* **Lowest terms.** k₁ : k₂ = a : b. The smallest common length is bk₁ = ak₂, so the sets {k₁x} and {k₂x} are disjoint exactly when b > t₁ or a > t₂. b > t₁: k₂ ≥ t₁ + 1, longest length of hole 2 at least (t₁ + 1)t₂ ≤ p + t₁ + t₂, so p ≥ t₁(t₂ − 1). The other case gives p ≥ t₂(t₁ − 1). The smaller of the two is t₁t₂ − max. t₁ = t₂ = t: equal stretches are never allowed, and p ≥ t(t − 1).
* **Is it attained?** Yes. Arithmetically for all t₁, t₂ ≤ 40; by actual trees the smallest p with two holes is 2 for (2,2), 3 for (2,3), 6 for (3,3). At (3,3), p ≤ 8, every solution has both joints at the same node.
* **Holes at one node.** The arithmetic holds there too (two separate stretches). The escape is to merge the two unknown trees into one tree and leave one hole of t₁ + t₂.

## What the limit does not exclude

1. The two unknown trees at the same node, merged into one.
2. One of bounded size: t₂ = 2 needs only p ≥ t₁, t₂ = 3 needs p ≥ 2t₁ (both sharp arithmetically).
3. One unknown tree inside the other (H2: one hole at each step). Only two unknown trees both attached to the numbered part need two holes.
4. Unknown trees that are copies of one another, which can share a stretch with different offsets ([fixed rules, Theorem A](../../../notes/proofs/fixed_rules_B.md); [coarse tree](../../../notes/coarse_tree.md)).
5. An unknown tree with an α-labelling: its two sides can be shifted apart, giving lengths d + kx (two holes §8).
6. A hole that is not c ± kx: a rule that looks at the unknown labelling, or one that is not a single stretch. Nothing here shows there is none.

The page's headline "two holes can never both be a fixed share" should keep the words "of this shape" with it.

## Prior work (short search; most of it search summaries)

* **Lemma H with k = 1 and P α-labelled with w next to the gap is Classical:** Koh, Tan and Rogers, *Interlaced trees*, 1979, Theorem 7 (open n₂ − 1 labels above s in an interlaced tree and put any graceful tree there, its base on the node numbered s). Read in [our notes](../../../notes/papers_read_5.md) §3, not in the scan today. By the line on p ≤ t above, every k = 1 hole with p ≤ t is an instance. The note's "α-pieces are Classical" should name it.
* **The gluing step** (leave a set of lengths out, supply it by any tree on the right numbers) is the principle of Koh, Rogers and Tan 1980, Theorem 5 and the "compatible collections" of its §5: P plus t single nodes is a forest using every number and missing t lengths. That is my reading of [our notes](../../../notes/papers_read_5.md) §1; their theorem is about particular forests, and the paper was not re-read.
* **k ≥ 2, and H2:** no printed statement found. Unread: Mavronicolas and Michael, *A substitution theorem for graceful trees*, Discrete Math. 309 (2009) (the repository page could not be reached from here); Koh, Rogers and Tan 1979, *Two theorems on graceful trees*; Stanton and Zarnke 1973. (k, d)-graceful labellings (Acharya and Hegde) name the labelling that T′ receives, not a joining theorem, as far as the summaries go.

## What the program did

All trees on up to 9 nodes. 5,740,050 labellings of P with a hole (t ≤ 8, every k, sign, c), 3,885,646 with k ≥ 2. Filled with graceful trees of t ≤ 6 edges (every labelling with w on 0; all P-labellings to p = 5, every 7th above): 152,055,036 whole trees, none not graceful. k = 1, p ≤ t: 233,904 labellings, all α with w the largest below the gap (after mirroring for e = −1); p = t + 1: 201,912, all α. H2: 93,590 compositions (P to 4 edges, a few labellings per case), no failure. Two holes, P to 8 edges, sizes 1 to 3, any k₁, k₂, signs, c₁, c₂: none below the bound; every 11th filled with all pairs of graceful trees, all graceful.
