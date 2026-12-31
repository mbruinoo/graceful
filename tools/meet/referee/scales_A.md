# Referee A: `src/blurred/SCALES.md`, sections 1-3 and section 5 point 3 (31 Dec 2026)

Programs: [`work_scales/order.py`](work_scales/order.py), [`work_scales/zz.py`](work_scales/zz.py). Reader: an AI model that wrote none of the page.

| part | verdict |
|---|---|
| 1. Lemma 2 (the order) | small repairs |
| 2. Proposition 1 (the law) | stands; small repairs to the remarks around it |
| 3. Zigzag start, rigidity | stand |
| 3. Seven-edge start | holds, but the written pattern is wrong (small repair) |
| 5 point 3 (errors pushed outwards) | no counting obstruction found; a plan, not a proof |

## 1. Lemma 2: small repairs

**R1 (the recursions are false as written when m is large).** `p_0 <= sqrt|S_0| + Delta m`, and the term from P only halves per level: `Delta m 2^(-k) = Delta m |S_k|/n`. The inequality `|S_k| >= C'm` does not make this `O(sqrt|S_k|)` (at k = 0 with m = n/100 it is of order n). So `p_k = O(sqrt|S_k|)` and `b_k = O(sqrt|S_k|)` fail. Also the recursion for b omits the edges from S_{k+1} to the rest of S_k, of which there can be about p_k. Corrected:

- `p_k <= C (sqrt|S_k| + Delta m 2^(-k))`.
- `b_{k+1} <= b_k/2 + p_k + O(sqrt|S_k|)` (the edges between pieces form a forest on the pieces; the split piece adds at most Delta^2 sqrt|S_k|). Hence `b_k <= C (sqrt|S_k| + Delta m (k+1) 2^(-k))`.
- For `|S_{k+1}| < s <= |S_k|` the open edges are at most (edges at P) + b_k + p_k + Delta^2 sqrt|S_k| `<= C'(sqrt s + m)`, as `(k+1) 2^(-k) <= 1`.

So (a) should read `C'(sqrt s + m)`, not `C' sqrt s + Delta m`. The intended use (m a large constant) is unaffected.

**R2 (Steinitz).** Scale each coordinate by its own largest value. For dimension d and centred vectors (norm at most 2) the standard bound is 2d units, not 3. Only constants change. The count coordinate is then needed only up to `O(sqrt|S_k|)`, which the recursion tolerates (1/2 < 1/sqrt 2). "Corrected inside one piece": the part of the split piece taken may be any subset; it adds at most Delta sqrt|S_k| components.

**Checked and fine:** number and size of pieces; pieces from many components; the halving; the order inside a piece is free, for both (a) and (b) (one partial piece costs `O(sqrt s)` in each); a window of s^(3/4) nodes crosses at most one level boundary; leaf errors sum to `O(m^(-1/2))`.

**Two notes, not errors.** (i) The proof gives more than (b): the window share is the tree's share up to o(1), not only at least delta/2. The law of section 2 needs this stronger form. (ii) Lemma 2 counts a leaf where it stands, while the law treats leaves as waiting at their parents. For the law, apply the lemma to the tree without its leaves, with "number of leaf children" as the coordinate.

**Program** (Grinberg-Sevastyanov ordering, coordinates nodes, leaves, edges out; n = 100,000; P a longest path cut to m nodes; measured from s = max(400, the start block)). Largest open edges / sqrt s:

| tree | m = 10 | larger m |
|---|---|---|
| random, degree <= 3 | 2.5 | 2.9 (m = 71) |
| random, degree <= 6 | 3.2 | 4.8 (52) |
| full binary | 5.4 | 4.4 (33) |
| comb, legs of 1 node | 2.3 | 4.5 (2000) |
| comb, legs of 3 nodes | 1.7 | 4.5 (2000) |
| half bare path, half comb (leaves far from the rest) | 2.5 | 0.02 (2000) |
| binary top with long bare paths | 4.9 | 2.4 (104) |

Window leaf shares are close to the tree's share; widest miss at m = 10: 0.135 to 0.359 against 0.25. An attempt at n = 10^6 did not finish in the time allowed.

## 2. Proposition 1: stands

Redone by hand. Inner ends per side have density `(1-lambda) E[1/(1/2+xi)] = 2(1-lambda) mu`; leaves `lambda E[1/(1+2 zeta)]`; parents `lambda E[1/(1-2 zeta)]`. All are independent of t, so "2 inner edges on average" holds at every distance. `mu <= 1+5 eps^2`; `F(1/4) < 0`; F falls; `h <= 8 eps^2/lambda <= 0.08`. For lambda < 1 the claims hold.

Repairs around it:
- "Tried for nine pairs ... outside this range": three of the nine are inside `eps^2 <= lambda/100` (0.3 with 0.02 and 0.05; 0.1 with 0.02).
- The direct sum at lambda = 0.1, eps = 0.1 prints parents/inner 0.1275 against 0.1317. This is truncation in the program (parents up to the window's top need places beyond Z), not a fault of the formula. Say so.
- The tree fixes r (leaves per inner node), not lambda, and `r != lambda/(1-lambda)`. Add: r depends continuously on lambda and is `lambda/(1-lambda)` up to a factor `1+O(eps^2/lambda)`, so for eps small against the leaf share the wanted r is hit by some lambda.
- "That is the whole state": add the density of parents still waiting for a leaf (order (eps+h) lambda s open leaf edges at scale s, far more than sqrt s; harmless because it is a known function of t/s).
- The constant-width paragraph (h = 0) checks; the change-over is stated as not written.

## 3. The start

**Zigzag with side branches: stands.** Places 0..m-2 once; numbers below m/2 at both ends; at least about m/(C+1) nodes of the path have a further edge.

**Rigidity: stands.** With one open edge at low T-1, place 2T-1 can only be low T-1 + high T (whenever it is filled), and the step repeats with the sides exchanged.

**Seven edges: the edges are right, the description of the copies is not.** Seven edges give places 0..5 and 7, no cycle, two pieces. But the three copies must start low, high, high: copy 0 is low 3 - high 3 - low 6 - ..., copies 1 and 2 are **high** 3+r - **low** 3+r - high 6+r - ... With "low - high - low for r = 0, 1, 2" as written, h4 and h5 get three edges. (Places and numbers are the same either way.) Of the eight choices only low, high, high gives paths.

Also: the edge l3-h4 ties copies 0 and 1 to each other, not to old nodes, so "all three are tied to old nodes" is inexact. The conclusion holds: each head has one edge spent. My exact search, every L from 3 to 12 and all head sides: solutions without the condition "low 0 keeps an edge", none with it. (The page's program tried only L = 3, 6, 9, 12.) This rules out this pattern at these sizes, not every way of branching.

## 5 point 3: no counting obstruction

Point 4's identity is right, and pushing escapes it because each push brings its own parent slot, number and place. Each place left over costs one leaf and one new number, each number left over one leaf and one new place; both are counts that match. The early use near distance y sums over earlier stages to `O(y^(1-gamma')/kappa)`, relative `y^(-gamma')`: it does not grow. Distinct targets can be chosen greedily if each window of reserves is at least twice the error bound. 3s/4 is indeed not yet due (eps + h < 1/4).

What Lemma S must then carry, none of it shown:
- reserves are set aside about one to two scales ahead, sized by the error bound;
- unused reserve leaves must be placed later, so the state includes them as exceptions;
- a parent put at x in [s, 2s] early has inner edges too: its neighbours are either extra open edges (o(s), but outside Lemma 2's O(sqrt s)) or fix further places early;
- point 5 (errors passed on through the state, including the sum mode) is the real gap, as the page says; and the last stage has nowhere to push.

Not looked at: section 4, Lemma K, Lemma S itself.
