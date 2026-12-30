# Is there a ladder from "mod k" to graceful? (30 Dec 2026)

**Found.** One rung looks unbreakable. On a tree with 3, 7, 11, 15, … nodes, every labelling that works mod 2 can be refined, node by node, to one that works mod 4 (**Conjecture**; no failure in any
tree searched). No other rung tried holds, and a labelling that works for one large k cannot also work for another unless it is gracious. So a ladder has to change many numbers at each step.

![left: how many labellings the trees of 11 nodes have for each k; right: how often the step from mod 2 to mod 4 fails](../../figures/ladder.png)

## Words

| word | meaning | example |
|---|---|---|
| k-gracious (works mod k) | node numbers hold each remainder as often as 0..m do, edge lengths (upper colour minus lower) as often as 1..m do; m = number of edges ([glossary](../../GLOSSARY.md#k-gracious)) | path of 3 nodes, mod 2: 0, 1, 0 has lengths 1, 1: no; 0, 0, 1 has lengths 0, 1: yes |
| lift (refine) | a labelling mod 2k whose remainders mod k are the given mod-k labelling | 1 mod 2 lifts to 1 or 3 mod 4 |
| rooted at p with value a | node p gets the number a | |
| n | number of nodes, m + 1 | |

## 1. How many labellings, for each k

Expected, written before the counts: they fall all the way from k = 2 to k = 2m + 1. **Wrong.** For the typical (median) tree of 11 nodes: 117 (k = 2), up to about 9,000 (k = 6 to 10), a spike of 44,220 at k = n = 11, then down to 384 (k ≥ 19).

* **No (tree, k) is empty** up to 21 nodes: reduce a gracious labelling (Grannell, Griggs, Holroyd checked those to 21 nodes) mod k.
* **From k = n up, the narrowest point is the top** (written argument, not refereed): there the gracious labellings stay distinct mod k, so every k ≥ n has at least as many labellings as k > 2m.
* **Below n it is not:** 228 of the 235 trees of 11 nodes have some k < n (in the median, k = 2) with fewer labellings than k > 2m. There are only two remainders to hand out.
* k = n is a spike because both sets of remainders are nearly uniform there.

## 2. Ladders

**The same labelling never climbs** (written argument, not refereed). Let k ≠ K, both ≥ n, and let one labelling by 0..m be k-gracious and K-gracious. Then it is gracious.
*Proof.* Let D be the negative differences (upper minus lower) and P the positive ones. Mod k, P together with D + k is exactly {1, …, m}; mod K, P together with D + K is. So D + k = D + K as finite sets, and D is empty. ∎

**Nearest labelling on the next rung** (all trees; 200 random starting labellings per tree; worst case over trees, mean in brackets; number of nodes that must change):

| n | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|
| k = ⌈n/2⌉ to mod 2k | 2 (0.2) | 2 (0.3) | 3 (0.2) | 4 (0.8) | 4 (0.6) | 4 (0.8) | 5 (0.7) |
| k = n to n + 1 | 4 (2.2) | 4 (2.3) | 5 (2.8) | 5 (3.1) | 6 (3.5) | 6 (3.6) | 7 (4.0) |

So no bounded local change is in sight for k → k + 1.

**k → 2k.** The smallest failure: the path of 5 nodes numbered 1, 0, 0, 0, 1 mod 2 has no lift to mod 4.

* **An obstruction** (written argument, not refereed). Let every node of T have odd degree and k be even. Let f, with values 0..k−1, be k-gracious. A lift exists only if
  Σ ±deg(v)·f(v) ≡ S − kN (mod 2k), + on the upper colour, S = m(m+1)/2, N = how many of 0..m leave a remainder ≥ k mod 2k.
  *Proof.* A lift is f + kε with ε in {0, 1} and ε = 1 exactly N times. Add up all the edge lengths: Σ ±deg(v)(f(v) + kε(v)) ≡ S. Each degree is odd, so Σ ±deg(v)·kε(v) ≡ kN. ∎
  At k = 2 this accounts for every failure on such trees (all trees n ≤ 14), and half of their labellings fail.
* **All four parity equations** (k = 2, any tree). Write the lift as f + 2ε. With N_r, L_r the number of 0..m and of 1..m that are r mod 4, e(v) and d(v) the number of neighbours of v with the same and with the other value of f,
  and β the number of edges with two different values whose upper-colour end has f = 0, a lift needs, mod 2:
  (1) Σ_{f=0} ε ≡ N_2; (2) Σ_{f=1} ε ≡ N_3; (3) Σ e(v)ε(v) ≡ L_2; (4) Σ d(v)ε(v) ≡ L_3 + β.
* **Observation:** on all trees of 13, 14, 15 nodes, and on 150 random trees each of 17, 18, 20, 21 nodes (all their mod-2 labellings), a lift exists **exactly when** (1)–(4) can be solved.
  Below 13 nodes there are other failures too (32 of 80 at 8 nodes, 324 of 3,166 at 12).
* **When n ≡ 3 (mod 4) the four equations can always be solved** (written argument, not refereed). Here m = 4j + 2, N_2 = L_2 = j + 1, N_3 = L_3 = j.
  *Proof.* Call z and o the indicators of f = 0 and f = 1. There are 2j + 2 nodes in z, 2j + 1 in o, and 2j + 1 edges of each kind. A contradiction needs a combination a·z + b·o + c·e + d·d that is 0 mod 2 at every node while the same combination of right sides is 1.
  Summing over nodes gives b = 0. e and d alone, or e + d = degree, are not 0 (a leaf). So z ≡ e, z ≡ d or z ≡ degree. z ≡ d: then o nodes have even d, but Σ_o d = number of mixed edges = 2j + 1.
  z ≡ degree: then o nodes have even degree, but Σ_o degree = 2·(edges inside o) + 2j + 1. z ≡ e: the right side is N_2 + L_2 = 2j + 2, even. ∎

**Conjecture (rung 2 → 4).** If T has 4j + 3 nodes, every 2-gracious labelling of T lifts to a 4-gracious one. Evidence: all trees of 3, 7, 11, 15 nodes (10.8 million labellings at 15), all spiders of 19 nodes (6.8 million),
600 random trees of 19 nodes (10.5 million). It gives no new tree a 4-gracious labelling (all have one); its interest is that it is a rung that does not break. Not looked up in the literature.

**Other rungs fail**, also when n ≡ −1 (mod 2k): 3 → 6 (1 of 3 trees of 5 nodes, 203 of 235 of 11), 4 → 8 (6 of 11 trees of 7 nodes). Sampled at larger n the failures become rarer (random trees: k = 3, 297 of 18,000 at 11 nodes, 4 at 17; k = 4, 138 at 15, 1 at 23) but do not vanish in the sample.

## 3. The property that allows one more leaf

A new leaf at p needs p numbered 0 (leaf in the upper colour) or −m − 2 (lower), mod k.

* **Free when k divides n** (written argument, not refereed; the shifting is Lemma 2 of Grannell, Griggs, Holroyd). Then the node remainders are uniform and shifting every number keeps a labelling, so every node can be given every number.
  With p = 0 in the lower colour, hang any number j of leaves at p and number them m + 1, …, m + j: each new length equals its leaf's number. So **if k divides n and T works mod k, then T with any bunch of leaves at one node does too**.
  It does not repeat: the larger tree need not have p free again.
* **Not automatic otherwise** (Observation, all trees n ≤ 12, every node). With k from ⌈n/2⌉ to n, neither value is available for some (tree, node) at n = 5 (path of 5 nodes, middle node, k = 3, 4), 7, 8, 9, 11; never at 6, 10, 12.
  So "every node can be 0" **Fails** as an induction hypothesis (smallest: that path). For k > n the failures become common.

## Rebuild

In `src/gracious/ladder/`: `python3 trees.py 11 > t11.txt`; compile each `.cpp` with `g++ -O3`.
`count 11 2 21 < t11.txt > c11.txt` (§1); `dist < t11.txt` (§2 table); `lift 2 2 < t11.txt | awk -f sum.awk` (lifts); `lin < t15.txt` (four equations); `rndk 17 3 600 30 1` (other rungs);
`spiders.py 19`, `randtrees.py 19 600` (samples); `rooted < t12.txt` (§3); `python3 brute_check.py` (second, plain program: agrees on the counts at 6, 7 nodes and the 2 → 4 failures at 5 to 10); figure `src/figs/ladder.py`.
