# Every inner node at slope 0.26: a direct cut, without induction

*Superseded by [INNER4.md](INNER4.md) (25 Dec 2026): §3, §4 and n₀ below have false lines ([referee A](../../tools/meet/referee/inner3_A.md)); the tests and the picture stand.*

**Found (25 Dec 2026).** Granting Statement A′ with slope 0.26, an inner node v of a large caterpillar can be put on any place by **one cut into at most five pieces** (**Conjecture**: the hand argument is an outline, the programs found no exception). Only one short piece contains v. Nothing is assumed about inner nodes of smaller trees, so there is no induction and no computed base of trees between 25 nodes and the large ones. Leaves are treated the same way as spine nodes.

> **Direct cut.** *Cut the word into **X | … | B | … | Y**. X and Y are the two ends of the word and use [Statement N](../../notes/proofs/aprime_24dec.md). B is a short piece with v inside, labelled exactly. Between them stand at most two long pieces, which use [A′-26](SLOPE.md). Eight orders of stacking the pieces, and their mirror images, are enough.*

![a tree in four pieces, and the labelling they give](../../figures/inner_direct.png)

*The commonest cut on a tree of 28 nodes, v on 24. Script [`inner_direct.py`](../figs/inner_direct.py), which tests the labelling.*

**Everything about large trees below is conditional on A′-26** (a **Conjecture**: complete argument, [referee A](../../tools/meet/referee/slope_A.md) found no gap, reader B still to come). Nothing here is refereed.

| Claim | Status |
|---|---|
| [Conjecture H](HALF.md) follows from A′-26, by the direct cut | **Conjecture**. Hand argument in outline (§2 to §4); of the two finite lemmas one is closed, the other only for t = 0 and 1 (§5) |
| Short X at slope 0.26: L0, L1, L2, L4 always leave room, by hand, for t large | **Conjecture**, argued in §3 |
| All eight layouts give real labellings with v where the formula says | **Observation**: 16,917 built from random small pieces (249 for I, the rarest, 5,033 for U), 0 wrong; the counts vary a little with the speed of the machine |
| Every pair (inner node, place) is reached, 90 to 420 nodes, words outside [Theorem U](../../notes/proofs/wide_24dec.md) | **Observation** on sampled words (§6): 0 left once B may have 16 nodes |
| The middle case (a) of [INNER2.md](INNER2.md) needs no slope below 0.26 | **Observation**: 5,962 pairs, 80 to 300 nodes, 0 left with N on both sides and then X, B, Y with B to 13 nodes |
| The two parity cases of [inner_A.md §2](../../tools/meet/referee/inner_A.md) disappear | **Conjecture**, argued in §4 |

No novelty claim; no new literature search. No family was found that persists with n, so the condition that would have ended the attempt did not occur.

## 1. The eight layouts

R = v's side and its size, O = the other side. x_R, m_O, … = nodes of a piece on a side; |·| = all its nodes. t = wanted place of v, and t ≤ (R − 1)/2 (otherwise turn the labelling inside out). μ(m) = ⌊26m/100⌋ − 3. In B: α, c, β = places of its first step e, of v, of its last step f; bars mean depths. "P < Q": P gets the lower places on both sides.

| | word order | low to high | v's place | main conditions |
|---|---|---|---|---|
| **U** | X B Y | B < X < Y | t = c | β̄ + x_s ≤ y_s̄ − 1 (s = side of f) |
| **I** | X M B Y | M < B < X < Y | m_R + c | α ≤ 1; x_s ≥ μ(M) + b + 1; β̄ + x_s′ ≤ y_s̄′ − 1 |
| **S** | X B M Y | X < M < B < Y | x_R + m_R + c | β ≤ 1; α + m_s ≤ x_s̄ − 1; μ(M) + b ≤ y − 1 |
| **L0** | X B M Y | M < B < X < Y | m_R + c | β ≤ 1; μ(M) + b + x_s ≤ y_s̄ − 1 |
| **L1** | X B M Y | M < X < B < Y | x_R + m_R + c | μ(M) ≤ x_s + β ≤ m_s̄ − 1; x_s′ + b ≤ y_s̄′ − 1 |
| **L2** | X B M₂ M₃ Y | M₃ < X < B < M₂ < Y | x_R + m₃_R + c | β̄ ≤ 1; μ(M₃) ≤ x_O + b_O + π ≤ m₃_R − 1 for some π from μ(M₂) to m₂_O − 1; (X + B + M₂)_O < y_R |
| **L4** | X B M₂ M₃ Y | M₃ < M₂ < X < B < Y | x_R + m₂_R + m₃_R + c | μ(M₂) ≤ x_O + β ≤ m₂_R − 1; μ(M₃) ≤ m₂_R − 1 − (0 or 1) ≤ m₃_O − 1; (X + B + M₂)_O < y_R |
| **R2** | X M₁ B M₂ Y | X < M₂ < B < M₁ < Y | x_R + m₂_R + c | ᾱ ≤ 1, β ≤ 1; x_s ≥ m₂ + b + μ(M₁) + 1; y_s′ ≥ m₁ + b + μ(M₂) + 1 |

Where a side is not written it is the side forced by the cut; `direct_check.cpp` carries the exact sides, the terms 0 or 1, and parity.

*How to read U.* B is lowest, so v has place c = t. X goes above B, and its last step gets place ᾱ, which N gives. Y goes on top and is asked for a place equal to the depth of f, which now has all of X on its side above it. That needs Y to have more nodes on the opposite side.

## 2. Which layout when

Let |X| count the nodes before v, |Y′| those after it. "Long" means more than t.

1. **|X| ≤ t (short X):** L0, L1, L2 or L4 (§3).
2. **x_R ≤ t < |X|:** S with one long piece. The condition α + m_R ≤ x_O − 1 says |X| ≥ t − c + α + 1, and Y has slack at least 0.22t. If t − x_R is too small to leave M 14 nodes: X | B | Y with X < B < Y, or R2 with a short M₁.
3. **x_R > t, and the same for Y′:** I or its mirror. *Why one of them fits:* I needs |X| ≤ R + m_O + g_O − (nodes of B on R from v on) − 1 − β̄, or the same with sides exchanged (g = nodes of B before v). If this fails for X and its mirror for Y′, adding the two gives more nodes than the tree has, by about 3t. If X itself is too small to answer M (x_R < 1.78t and x_O < μ(M)), use R2 or its mirror with x_R close to t.
4. **t bounded, tree large:** L0, unless |X|, |Y′|, R and O are all nearly equal; then I, or U when t is too small for M to have 14 nodes. This is where the finite lemmas of §5 are used.

*Check of 2 and 3 in the limit* (`hand.cpp`): random instances with both sides longer than 1.05t. I, S, L1 and R2: 6.0 million, 0 missed at slack 0.01t; 5.7 million, 0 missed at 0.04t. I and R2 alone: 10.4 million, 0 missed. **Without I it Fails**: 249,152 of 7.6 million missed. *Words with |X| = t exactly*, where S hands over to L1 (`edge.cpp`): 40 random surroundings at 13 steps each side, all covered, least overlap 6.

## 3. Short X, by hand

Scale t to 1. The worst case is R − t = 1. Let X have b nodes on R and a on O, a + b ≤ 1, and h = 1 − b: M has to collect h nodes on R. Write H for the nodes on O from v on until that happens, and μ for 0.26 times a size.

* **L1** works if a ≥ 0.26 (h + H).
* **L0** works if a plus the threshold of its M is at most 1, in particular if a ≤ 0.22.
* **L2** with |M₂| = 3(0.78h − a) works if and only if a ≥ 0.67 − 1.17b. If not, take |M₂| = 1 − a. Failure there forces the word to have fewer than 0.78h − a nodes on O when it has 0.22 + 0.78b on R, and with failure of L0 this gives a > 0.178 + 0.822b.
* A piece has at most twice as many nodes on one side as on the other, so a ≤ 2b. **What is left is a triangle** in (a, b) with corners (0.302, 0.151), (0.423, 0.211), (0.381, 0.247).
* In that triangle **L4** works, with M₂ collecting r₁ = max(a, 0.438h) nodes on R; slack about 0.095.

*From the limit to a size.* Replace every inequality by one with margin κ = K/t, K bounding all constant terms (B, rounding, parity). The five steps still close at κ = 0.006 (slack 0.014) and stop closing between 0.007 and 0.008 (`kappa.py`, on a grid). K = 80 gives t ≥ 13,400. For smaller t, L0 works once R − t ≥ 1.78t + 80. Together **n₀ ≈ 112,000**. This is a crude constant, not optimised, and K = 80 was estimated, not derived line by line.

*By program, limit problem* (`wall.cpp`, `direct.cpp`): with these four layouts least room 0.0092t on 6,709 grid cases; with all layouts, about 0.013t for |X| ≤ 0.95t, falling to 0.0065t near |X| = t. L4 without L2 **Fails** (−0.026t).

## 4. Parity

A piece obeys a parity rule only if it has at most one bare step with two neighbours. If a long piece does, move its cut by two steps: it then becomes 1^k, which has no rule, or gains a second bare step. This costs a freedom of four consecutive values of c, which B supplies, up to one combination that is not needed (§5). The pieces form a chain and each gives at most one parity equation, so the system can only fail if *every* piece carries one. Then the word has no bare inner step except perhaps v, and it is covered by Theorem U. In particular x = 0 1^k and "v is the only node with two neighbours in its piece", the two cases referee A listed, need no separate treatment.

## 5. The base

* **For Conjecture H as worded** ("there is an N") no base of whole trees is needed.
* **For all sizes** the base would be every word from 25 nodes to n₀. At n₀ ≈ 112,000 that is out of reach. By the samples of §6 the true start is about 90 to 120 nodes, so a useful theorem for all sizes needs a much better constant, not more computing.
* Two **finite lemmas about surroundings of v** replace it. Their size does not depend on n:

| Lemma | Run | Result |
|---|---|---|
| **Block lemma.** Round every v (spine node or leaf), for each use in §1 and each choice of sides, there is a B in which at most one of the 16 combinations (c = 7, 8, 9, 10; parity at each end) is missing (`blemma.cpp`) | **all** surroundings | **closes**: 0 open, 19 steps on each side are enough |
| the same with none of the 16 missing | all surroundings | does **not** close: 565 open at 19 steps, 741 at 20, not shrinking. A 0.3% sample had closed at 14 steps and hid this |
| Layout U for t = 0 and 1 (`small_t.cpp`) | all surroundings | **closes at 7 steps on each side** |
| Layout U for t = 2 to 21 | samples only | open cases vanish as the window grows: t = 2 by about 11 steps, t = 17 by about 19; t = 20 and 21 still partly open at 20 |

From t about 17 on, layout I with c = 7 to 10 and M of 14 nodes or more takes over. Words M of 14 to 25 nodes have every pair they need (`small_m.cpp`, complete); gaps occur only at 5 to 13 nodes.

*Why one missing combination does no harm.* c is chosen so that a long piece next to B carries no parity rule (§4). Then the parity at that end of B is free, so two combinations serve for this c, and at most one is missing. The cases still open in the strict form are nearly all-leafed on one side of v; in those examined, windows lack one combination each, not always the same one.

With c = 0 to 3 in place of 7 to 10 the block lemma **Fails**: v and an end of B then compete for the lowest places.

## 6. The direct test

`direct_check.cpp`: every inner spine node and the leaves at inner steps, every t ≤ (R − 1)/2 (sampled where stated), all cuts, only the eight layouts and their mirrors, exact integer conditions with parity. Long pieces of 25 nodes or fewer use tables, larger ones A′-26. M has at least 8 nodes. Words of Theorem U are taken out.

| nodes | pairs, spine node | pairs, leaf | left, B to 13 nodes | left, B to 16 |
|---|---|---|---|---|
| 90 (random half of the pairs) | 38,486 | 21,711 | 1 and 1 (one word) | 0 |
| 120 (every pair of 25 words) | 56,351 | 32,348 | 3 and 3 (three words) | 0 |
| 121 (sampled pairs) | 6,945 | 3,966 | 0 | |
| 200 (every pair of 10 words) | 63,831 | 36,363 | 0 | |
| 200 (sampled pairs, other words) | 7,325 | 4,443 | 0 | |
| 301 and 420, tight-corner words | 880 | 432 | 0 | |
| 400 (sampled pairs) | 30,384 | 17,572 | 0 | |

All leftovers have t = 0. They are words of long stretches 1 1 1 … with few bare steps near v. With B to 11 nodes and M of at least 14, pairs with t = 4 to 8 stay open at 121 nodes (206 and 121): the short M matters there.

## 7. Expected against actual

Written before the runs ([`expected.md`](inner3/expected.md)):

* *Short X: four or five regions, room 0.01t or more, 0 at |X| = t.* Four are enough. Room at |X| = t is 0.0065t, not 0.
* *Middle: long pieces on both sides of B, from about 100 nodes.* Not needed for spine nodes: N on both sides of v left 67 of 5,962 pairs, and X | B | Y took those. Long pieces on both sides (R2) turned up later, for another reason: X too small to answer M.
* *Parity by cuts with B round v.* Yes.
* **Not expected:** Lemmas 1 and 2 of INNER2.md are not needed at all.

**Dead ends.** Requiring both sides of f separately in U is too strong; one of the two is enough. A limit computation for t = 0 (`zero_t.cpp`) seemed to give room 0.04, but compared two points that are equal in the limit; it says nothing.

## 8. What is not done

1. A′-26 itself: reader B.
2. U in full for t = 2 to about 17. The block lemma has one program and no second reader.
3. §2 and §3 written with all constants, K derived line by line, and a referee.
4. The leaves of the first and last step were not tested.
5. The 42 middle pairs near n/5 counted in THREE.md were not run again one by one; the 5,962 are a new sample.
6. All tests share one program lineage (`three/block.cpp` and the 25-node tables). Only `build.py` is separate.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| place, depth | how many nodes of the same side lie below, or above, in the labelling | lowest node: place 0 |
| B | the short piece with v | red in the picture |
| M, M₂, M₃ | long pieces between v's piece and the ends | blue in the picture |
| layout | which pieces lie next to each other, and which are stacked lower | I is the picture |
| room | how far the tightest size condition is from failing, as a part of t | 0.01t at t = 1,000 is 10 nodes |
| surroundings, window | the steps next to v on each side, up to a fixed number | 7 steps each side |
| tight-corner words | words built from the limit cases with least room | |

## Commands

```sh
sh src/catpos/inner3/run.sh /tmp/inner3            # tables, all programs, build.py, the 120- and 200-node rows, the 90-node leftover; about 3 minutes
export MM=27 CA=26 CB=100; cd /tmp/inner3          # always set these: the default is the older slope 8/25
HM=8 EX=15 CM=1 WM=19 ./small_t T 5 9 2400        # layout U, t = 0 and 1; about 2 minutes
EX=11 CL=7 CM=10 WM=64 SAVE=open ./blemma T 8 20 2400       # block lemma, strict form, all surroundings; about 20 minutes
EX=11 CL=7 CM=10 WM=64 MISS=1 LOAD=<repo>/src/catpos/inner3/blemma_open19.txt ./blemma T 0 21 90   # the 565 left, form used in the text; 1 second
python3 src/catpos/inner3/kappa.py                 # margin of the short-X argument
python3 src/figs/inner_direct.py                   # picture
```

No large tables were made; nothing is in the scratch store. The 565 surroundings are in [`blemma_open19.txt`](inner3/blemma_open19.txt). The 25-node tables rebuild in 10 seconds.
