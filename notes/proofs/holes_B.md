# The hole: leave room for a tree you do not know (reader B)

Cut a tree T at one node w into a part P that you number yourself and a part T′ that you know nothing about. Number P
once so that it skips an evenly spaced set of numbers and of lengths, with w just beside them. Then **every graceful
labelling of T′ with w on 0 drops into the gaps** (Lemma H), and two such steps make one (Lemma H2). The price: P is at
least as large as T′ unless it is an α-piece, and **two holes of this shape, t edges each, need P to have at least
t(t − 1) edges**.

**Reader B verdict (1 Jan 2027): no gap found in Lemma H, Lemma H2, the size bound or the limit on two holes; no proof
below rests on a computation.** Three arguments new here (§6) were read by a [fresh reader](../../tools/meet/referee/holes_fresh.md): no gap. **Status: Proved (1 Jan 2027).** The case
k = 1 of Lemma H with an α-piece is **Classical**. Sources:
[large rules](../large_rules.md) §1, [two holes](../two_holes.md) §1, [referee A](../../tools/meet/referee/holes_A.md).
Check: [`check_holes_B`](../../tools/meet/referee/check_holes_B). All readers are AI.

## Words

| word | plain meaning | small example |
|---|---|---|
| P, p | the part you number; its number of edges | the blue part below, p = 7 |
| T′, t | the other part, unknown; its number of edges | the orange part, t = 3 |
| hole (k, c, e) at w, for t edges | P, with w on c, uses none of the numbers c + ekx and none of the lengths kx, x = 1 … t; e is +1 or −1 | k = 3, c = 10, e = −1: numbers 7, 4, 1; lengths 3, 6, 9 |
| stretch | the k of a hole | 3 |
| α-piece | P's labelling is an [α-labelling](../../GLOSSARY.md#alpha-labelling) with the numbers above the gap all raised by t, and w next to the gap | edges 0–3, 1–3 with w on 1, t = 1: lengths 3, 2; number 2 and length 1 are left |

**The definition, exactly** (k ≥ 1, t ≥ 0). P has p edges and p + 1 nodes. It has a hole (k, c, e) at w for t edges if
the numbers on its nodes are exactly those of 0 … p + t that are not c + ekx, its edge lengths are exactly those of
1 … p + t that are not kx (x = 1 … t), and w is on c.

The count already says where the hole is. There are p + t + 1 numbers in 0 … p + t and P takes p + 1 of them, so exactly
t are left: **all t numbers c + ekx lie in 0 … p + t**. In the same way p + t lengths less p used leaves t, so all the
lengths kx lie in 1 … p + t, that is, kt ≤ p + t.

![one blue part with a hole; two different orange trees put into it](../../figures/large_rules.png)

*The blue part and its numbers are the same in both rows; v is on 0, w on 10. Orange is first a fork, then three leaves.
Its lengths are 3, 6, 9 both times.* ([script](../../src/figs/large_rules.py))

## 1. Lemma H

**Lemma H.** Let P have a hole (k, c, e) at w for t edges. Let T′ be any tree with t edges that shares only the node w
with P, and g any graceful labelling of T′ with g(w) = 0. Keep P's numbers and give each node y of T′ the number
c + ek·g(y). The joined tree is graceful. If P has v on 0, so has the whole.

*Proof.* The two parts share one node, so together they are a tree, with p + t edges. At w the rule gives c + 0 = c,
which is what P gave it. The other nodes of T′ have g(y) = 1, …, t, once each, so they take the numbers c + ekx, once
each: exactly what P left. An edge yz of T′ gets the length k·|g(y) − g(z)|, so T′ takes the lengths k, 2k, …, tk, once
each: again exactly what P left. Nothing of P changes. ∎

## 2. Lemma H2: two steps make one

**Lemma H2.** Let P have a hole (k, c, e) at w for t edges. Let t₂ ≤ t, and let T′ be a tree with t − t₂ edges, sharing
only w with P, labelled so that it has a hole (k₂, c₂, e₂) at its node w₂ for t₂ edges and has w on 0. Then P and T′,
joined at w and numbered by Lemma H's rule, have a hole (k·k₂, c + ek·c₂, e·e₂) at w₂ for t₂ edges.

*Proof.* T′ with its hole uses the numbers of 0 … t other than c₂ + e₂k₂x and the lengths of 1 … t other than k₂x
(x = 1 … t₂). Send its numbers y to c + eky. P already has the numbers of 0 … p + t outside c + ek{1 … t}, and w on c;
T′ adds c + ekm for those m in 1 … t that it uses. So together they use all of 0 … p + t except
c + ek(c₂ + e₂k₂x) = (c + ekc₂) + (ee₂)(kk₂)x. The lengths are P's and k times those of T′, so what is missing is kk₂x.
The joined tree has p + t − t₂ edges, so 0 … p + t is the right range for a hole for t₂ edges, and w₂ is on c + ekc₂. ∎

w₂ may be w. If P has v on 0, so has the joined tree.

## 3. How large P must be

Take t ≥ 1.

**(a) All k.** By the count, kt ≤ p + t, so **p ≥ (k − 1)t**. With k ≥ 2 this gives p ≥ t.

**(b) k = 1.** If p ≤ t + 1, the labelling is an α-piece.

*Proof.* The mirror x → p + t − x sends a hole (1, c, −1) to a hole (1, p + t − c, +1), so let e = +1. P's numbers are a
low block 0 … c and a high block c + t + 1 … p + t (p − c numbers), and its lengths are t + 1 … t + p. An edge inside the
low block has length at most c, so it needs c ≥ t + 1, hence p ≥ c ≥ t + 1. An edge inside the high block has length at
most p − c − 1, so it needs p ≥ t + 2 + c. So for p ≤ t neither exists. For p = t + 1 the second cannot, and the first
needs c = t + 1 = p: then the high block is empty and every length is at most p. But the lengths are p, p + 1, …, 2p − 1,
and since p ≥ 2 some of them are larger than p. So every edge joins the two blocks. Lower the high block by t: P is now numbered
0 … p with lengths 1 … p, every edge crosses the gap between c and c + 1, and w is on c. ∎

(For e = −1, after mirroring back, w is the smallest number above the gap: still next to it.)

So:

* **For every k: P is an α-piece, or p ≥ t.** In words, P has at least as many edges as T′ unless P has an α-labelling.
* **For k = 1: P is an α-piece, or p ≥ t + 2.** This cannot be raised: for every t ≥ 1, take w on t + 1, joined to 0,
  and join each of 0 … t to 2t + 2. This double star has p = t + 2 and the hole (1, t + 1, +1), and its edge of length
  t + 1 stays on one side of the hole.
* **The "+ 2" is for k = 1 only.** The star with its centre on 0 and leaves on 1, 3, …, 2t − 1 has p = t and the hole
  (2, 0, +1). Its labelling is not pulled apart by one common shift.

## 4. Two holes

Let P have two holes at once: (k₁, c₁, e₁) at w₁ for t₁ ≥ 1 edges and (k₂, c₂, e₂) at w₂ for t₂ ≥ 1 edges. That is, with w₁ on c₁ and w₂ on c₂, P
uses all of 0 … p + t₁ + t₂ except the t₁ + t₂ different numbers of the two holes, and all lengths 1 … p + t₁ + t₂ except
the t₁ + t₂ different lengths k₁x and k₂x. Filling both as in Lemma H then gives a graceful tree, whatever the two
unknown labellings are.

![one blue part with two holes; small trees put into them, then swapped](../../figures/two_holes.png)

*p = 7, t₁ = t₂ = 2, stretches 3 (orange) and 1 (green). The blue nodes and numbers are the same in both rows.*
([script](../../src/figs/two_holes.py))

**Limit.** For holes of this shape, **p ≥ t₁t₂ − max(t₁, t₂)**. For t₁ = t₂ = t this is p ≥ t(t − 1).

*Proof.* Write k₁ : k₂ = a : b in lowest terms. The equation k₁x = k₂y says ax = by, whose positive solutions are
(x, y) = (bm, am). So the two sets of lengths are apart exactly when b > t₁ or a > t₂. If b > t₁ then k₂ ≥ b ≥ t₁ + 1,
and the longest length of the second hole, k₂t₂, is at least (t₁ + 1)t₂. It is at most p + t₁ + t₂, so p ≥ t₁(t₂ − 1).
If a > t₂, in the same way p ≥ t₂(t₁ − 1). The smaller of the two is t₁t₂ − max(t₁, t₂). ∎

As far as the lengths alone go this is exact: with t₁ ≥ t₂, the stretches k₁ = 1 and k₂ = t₁ + 1 keep them apart and
fit when p = t₁(t₂ − 1).

**More holes.** For j ≥ 2 holes of t edges each, of this shape, again **p ≥ t(t − 1)**. Their stretches are all
different, and two stretches that are both at most t would share a length (a and b above would both be at most t). So all
but one are at least t + 1, the largest is at least t + j − 1, and its longest length (t + j − 1)t is at most p + jt. ∎

**What follows, for holes of this shape.** A tree with n edges and two unknown parts of n/4 edges each, hanging at two
different places on the numbered part, would have p = n/2 and need n/2 ≥ (n/4)(n/4 − 1): impossible once n > 12. So two
such holes cannot both be a fixed share of a large tree.

**What the limit does not exclude.**

1. Two unknown trees at the same node: join them and use one hole.
2. One hole of bounded size beside a large one: t₂ = 2 asks only p ≥ t₁, t₂ = 3 asks p ≥ 2t₁.
3. One unknown tree inside the other: Lemma H2 does them one after the other, one hole at each step.
4. Unknown trees that are copies of one another, which can share a stretch with different offsets
   ([fixed rules, Theorem A](fixed_rules_B.md); [coarse tree](../coarse_tree.md)).
5. An unknown tree with an α-labelling: its two sides can be shifted apart, giving lengths d + kx.
6. A hole that is not c ± kx: a rule that looks at the unknown labelling, or one that is not a single stretch. Nothing
   here shows that there is none.

## 5. Credit

* **Lemma H with k = 1 and an α-piece is Classical:** Koh, Tan and Rogers, *Interlaced trees: a class of graceful trees*,
  1979, Theorem 7. In an α-labelled tree, open t new numbers above the gap and put any graceful tree there, its node on 0
  on the node just below the gap (for e = −1, mirror x → p + t − x first). By §3 (b) this covers every k = 1 hole with p ≤ t + 1. Read from
  [our notes of the paper](../papers_read_5.md) §3; no scan of it was found in the author's readable folder.
* **The gluing step** (leave some lengths out, let another tree on the right numbers supply them) is the principle of Koh,
  Rogers and Tan, *Products of graceful trees*, 1980, Theorem 5 ([our notes](../papers_read_5.md) §1; their theorem is
  about particular forests, and the paper was not re-read here).
* k = 1, w = v with P made of legs is our own top block ([README §15](../../README.md#15-composition-fattening-and-explicit-rules-for-spider-families)).
* Holes with k ≥ 2, Lemma H2 and the limit on two holes: no printed statement found. Unread: Mavronicolas and Michael, *A
  substitution theorem for graceful trees*, Discrete Math. 309 (2009); Koh, Rogers and Tan, *Two theorems on graceful
  trees*, 1979; Stanton and Zarnke, 1973.

## 6. Check, and what was changed

[`check_holes_B`](../../tools/meet/referee/check_holes_B) (`run.sh BUILDDIR`, a few seconds) uses no tree list: it builds
every labelled tree with a hole straight from the allowed numbers and lengths.

* One hole, p ≤ 8, t ≤ 8, every k, c and direction: 174,174 labellings; 93,546 filled trees and 3,900 uses of Lemma H2,
  none wrong. The 3,212 labellings with k = 1 and p ≤ t + 1 all have every edge across the hole. The double star and the
  star of §3 are checked for t ≤ 20.
* Two holes, p ≤ 8, sizes 1 to 3: none below the limit, every tried filling graceful. The smallest p found is 2 for sizes
  (2, 2), 3 for (2, 3) and 6 for (3, 3), equal to the limit (**Observation**, p ≤ 8).
* Arithmetic: the limit is exact for lengths for t₁, t₂ ≤ 60; no 2, 3 or 4 holes with t ≤ 7 go below t(t − 1).
* With k ≥ 2 and p ≤ t + 1 (34 labellings) the same tree always had some α-labelling with w next to the gap
  (**Observation**, p ≤ 8). No argument for it is given here and nothing rests on it.

**Arguments changed or added, for a fresh reader:**

1. §3 (b) is written directly, not through Theorem C of [fixed rules](fixed_rules_B.md), and reaches p = t + 1. The
   sharper "α-piece, or p ≥ t + 2" is stated **for k = 1 only**; referee A's sentence does not hold for k = 2 (the star).
   The double star is new.
2. "j holes: p grows at least like t²" is now the explicit bound p ≥ t(t − 1).
3. The exactness of the two-hole limit for lengths is given by an explicit pair of stretches.

The sentence about cutting at a middle node is dropped.

**Verdict: no gap found; a fresh reader is asked for the three items above.**
