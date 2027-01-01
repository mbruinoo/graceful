# Referee A: the j longest lengths (notes/longest_lengths.md), statements A and B

1 January 2027 UTC.

**Verdict: no gap that affects either statement.** A (every fixed set I of k ≥ 2 long lengths, n large) and B (j = 3, every n ≥ 6) survived. There are two wrong sentences, one in each argument, each with a one-line repair, and three small omissions.

## What to repair

1. **A, steps 2 and 8, k = 3: the broom is the star.** With k = 3 the "broom" is low 0 joined to high i₁−1, i₂−1, i₃−1, which is the star: one forest in (1), not two. So "star and broom give at least Σ d(d−1)…(d−k+1) + 2Σ(d−2)" counts it twice (as written it is not argued for k = 3). *Repair:* for k = 3 use the star alone, Σ d(d−1)(d−2) ≥ (2/9)·X₃; use the broom for k ≥ 4 only. The conclusion c₀ > 0 is unchanged.
2. **B: "τ ≤ (n−1−d)/(n−4) < 1" is false at d = 3**, where the bound equals 1, and τ = 1 does occur (at every n from 6 to 17; 19 trees at n = 16). *Repair:* write ≤ 1, with < 1 for d ≥ 4. Both later uses ("d ≥ 4 positive", "d = 3 never below −4", "h(h−1)(2h−6)") are right with ≤ 1.
3. Small. Step 3: passing from Σ d(d−1)…(d−k+1) ≤ C₁n to Σ d^k ≤ C₂n needs the words "nodes of degree below k add at most (k−1)^k·n". The constants depend on I (through the number of forests), not on k only. Step 5 takes q ≥ 1.

## A, step by step

| step | finding | by |
|---|---|---|
| 1, expansion (1) | Right. A pair (a, b) has one length n−1−a−b, so the D_i are disjoint and E fixes the choice in each D_i; n ≥ 4J (even 2J) keeps low and high apart. Forests with a cycle have no image. Factor n^(−s−(c−1)) right. | hand; machine: equal to a direct count for I = {1,2}, {1,3}, {2,3}, {3,5}, {1,2,3}, {2,3,4}, {1,2,3,4}, {2,4,5} on all trees at one or two sizes from 6 to 10 nodes |
| 2, star and broom | Both are terms of (1) with sign +, connected; the broom's later numbers are increasing and below J. See repair 1. | hand |
| 3, many stars | Right; see 3 above. | hand |
| 4, a long path | Right. Exponents 1−(1−1/k)^i check, and (1−1/k)^k ≥ 1/4 for k ≥ 2. | hand |
| 5, at least n−q pairs at distance q | Right. s ≤ t−1, i ≥ 1, s+i < 2q. Pairs of the second kind: neither node is above the other (the path node is below p_s on the other side), and exactly one of the two is off the path, so the pair names v. All different. | hand; machine: all trees of 3 to 12 nodes and 1,500 random ones of 13 to 45, every q with diameter ≥ 2q |
| 6, inequality (2) | Right, including both ends of the difference (it is within [−6qX_q, 6qX_q]), at most X₁ bare stretches, and q > k. X_q ≤ X_k for q ≤ k since degrees are at least 1. | hand; machine: every tree K with up to 5 edges in the same trees |
| 7, products | Right. Expand "pieces do not meet" over graphs on the pieces; each connected block of size ≥ 2 has a union that is a subtree covered by its pieces, counted by a fixed multiple of N(K, T); fewer blocks than c. | hand |
| 8, comparison | Right. e = k, full products: each term ≥ 0 by step 5 (0 on P if a piece is not a path), weight 1 for a connected E. Other products: C·X_k/n. s ≥ 1, including c′ = c: excesses add to at most s, and (M/n)^s ≤ C·n^(−1/2) since M ≤ (C₂n)^(1/k). X_k ≤ Cn is what bounds the factors beside M^s, and it is enough. | hand |
| broom count | The leg needs k−2 edges from the branch node avoiding the two leaves. Diameter ≥ 2k gives a path of k edges from every node; take the leg first, then two of the other d−1 neighbours. | hand; machine: N(broom, T) ≥ 2Σ(d−2) for k = 4, 5, 6 |

n₀(j) is not worked out and the page says so. No numerical test of A at large n was made beyond its lemmas.

## B, inequality by inequality (own programs, written before opening the authors')

| claim | finding |
|---|---|
| the seven-term formula | By hand not expanded; machine: my enumeration of the 17 forests gives 2 stars, 4 paths P₄, 6 spiders 1,1,2, 2 paths P₅, and 3 with five edges. The formula equals a direct count on **all trees of 6 to 17 nodes**. |
| path 8(n−3)−4; star 2(n−1)(n−2)(n−3) | right (hand and machine) |
| N(S₃), N(W₁) | right |
| p₄ = n−3+δ with δ ≥ 0 | right: (d_a−2)(d_b−2) ≥ 0, then Σ(d−1) = n−2 over non-leaves |
| p₅ ≤ ½Σ(d−1)²t′ | right |
| Σ(d−1)t = 2p₄; Σ(d−1)t′ ≤ 2p₄−2 | right; for a diameter of 3 the two leaf-ended paths are one path read both ways, still two in the count |
| the displayed inequality with δ(8−4/(n−4)) + R | right, checked by hand term by term |
| τ < 1 | wrong at d = 3, repair 2 |
| n ≥ 17: h ≥ 4; m−1 ≤ (n−4)/8 ≤ h/2; 4+2h < h(h−1)(2h−6); R > 0 | right; the 2(m−1) nodes at distance 3 are counted together with 1 + 3 + t others; w has degree ≥ 5 so is never one of the z's |
| 6 ≤ n ≤ 16 | path strictly lowest on all trees, by the direct count (no formula needed) |

All the inequalities also hold by machine on all trees of 6 to 17 nodes (R > 0 tested at 17, its first size) and on 19,955 random and hand-made trees of 17 nodes or more.

## Is the lemma of step 5 in print?

In part. [Czabarka, Székely, Wagner, "Paths vs. stars in the local profile of trees"](https://arxiv.org/abs/1512.06526), Lemma 5 (**I read that lemma and its proof, and the lines around it, not the paper**): under the same condition (diameter at least twice the number of edges q) a tree T has at least |T|/2 paths of q edges. The page's n−q is stronger and the proof is different; the note should cite this. [Bollobás, Tyomkyn, "Walks and paths in trees"](https://arxiv.org/abs/1002.2768): the path section I looked at is about the *most* paths of a given length (I read those pages only). "On the distance distribution of trees" (Discrete Applied Mathematics, about 2011) gives, by a search summary, best possible bounds on pairs at distance exactly k from order, radius or diameter: **unread, not even the abstract** (its host did not resolve here). It is the likeliest place for n−q and should be read before the lemma is presented as ours. The n−q bound itself was not found in what I read.

## Programs

[`longest_check/`](longest_check), `run.sh`: `direct.cpp` (direct count), `expand.py` (formula (1) from scratch), `check_expand.py`, `check_B.py`, `check_B_large.py`, `check_steps.py`, `check_A_small.py` (path alone lowest for eight sets I up to 11 nodes: yes in every case), `trees.py`. I did not open `src/shiftorder/longest`. The page's Observation rows for 12 to 15 nodes and for spiders were outside the brief and are not checked.
