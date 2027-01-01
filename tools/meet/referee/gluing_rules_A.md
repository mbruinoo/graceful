# Referee A: the two gluing rules (`notes/gluing_cases.md`), 1 January 2027 UTC

## Verdict

**The two rules are right, and so are the arguments for them. Two things in the page need changing before it is passed on, and one line of credit is missing.**

1. **Item 4, table row, is false as written: it needs Z(S) ≥ 1.** Smallest case found: T the single node, S = D(2,1) (6 nodes, the smallest rooted tree other than a star with Z = 0). The condition holds (0 < 1/5) and T∨S = S has no labelling with 0 on the root. The argument uses the exchange, so it assumes Z(S) ≥ 1; only the statement has to say so.
2. **Row 8 and section 4 count the wrong thing.** `cover.cpp` tries rule 2 only on labellings of T with two leaves added on m+1 and m+2. Rule 2 as stated takes **any** labelling of T plus two leaves. Applied so, the leftovers are **0 at 11 nodes (not 4) and 3 at 12 (not 37)**; the three are planted: root, one neighbour c, and under c (i) a leaf and a node with 8 leaves, (ii) three leaves and a node with 6 leaves, (iii) 10 leaves. So "the planted star, two limbs, D(5,3), D(4,4) are left over at 11" is wrong (only as statements about the one restricted use). "**Fails**" still stands: smallest, the planted star with 2 leaves (4 nodes). By size, 4 to 12 nodes, left over: 1, 0, 1, 1, 1, 3, 5, 0, 3.
3. **Missing credit (enough leaves).** That T∨S∨j leaves has a labelling with 0 on the root **for all large j** is already known, for every T and S, with no condition on Z: [Superdock](https://arxiv.org/abs/1403.1564) §5.2, Corollary 5.10 (any tree, any node, enough leaves; the node is on 0 by the proof, Lemma 5.4). `LITERATURE.md` already lists it. What the page adds is the **explicit bound** j ≥ ms − max(m, s) when Z(T), Z(S) ≥ 1. The page's literature section and README §60 ("any two parts, once enough leaves hang at the root as well") should say so.

Nothing here is marked higher than it was: these are referee A's checks; reader B has not written.

## 1. By hand

| item | finding |
|---|---|
| 1, pushing | Right. Numbers 0..k (S low), k+1..k+m (T), k+m+1..m+s (S high); lengths 1..m and m+1..m+s. |
| k = 0 | S is a star on its centre; the bound reads Z(T∨S) ≥ a_0(S)·Z(T). Right. |
| S one edge | k = 0, the new leaf takes m+1. Right. |
| T a single node | Z_k(T) = 1 for every k; the sum is then the number of α-labellings of S. Harmless. |
| numbers meeting | They cannot: the three blocks are disjoint and the shared node is 0 from both sides (0, and −k + k). |
| different pairs give different labellings, S and T alike | Right, under both ways of counting. With the nodes of T and S named, k is read from S's low numbers. Even as pictures (copies not told apart) the edges longer than m are S's and the rest are T's, so nothing can be swapped. |
| k ≤ m − q | Right for m ≥ 1. |
| legs; the k = 1 family | Right. In the family, h has no leaves of its own (that is what the page's wording says); h under it takes 2..h, the root h..s. |
| one limb, item 3 | Right. The root edge is forced to have length m, so r = m − k; turning over gives Z_(m−1−k) = Z_k and Z_(m−1) = Z. |
| 2, exchange | Right. Same numbers, same lengths. |
| "enough leaves", (s−1)m | Right, and with T, S exchanged (m−1)s; the smaller is ms − max(m, s). |
| 4, spoiled values of q | Right. The missing numbers are exactly as many as the edges of T that are not leaves at the root; each spoils at most s values of q (x = iq, i ≤ s). "As many leaves remain as T had": right, root leaves being alike. Missing hypothesis Z(S) ≥ 1, above. |
| 7, parity | Right. With every other node of odd degree the root has q ≡ m (mod 2), so the rule only ever speaks at even numbers of nodes. |
| section 3, the one move | "Right exactly when" holds: the new length m+1 or m+2 forces a neighbour on 0. |

## 2. By program ([`gluing_rules_check/`](gluing_rules_check), written before opening `src/glue/cases/`)

| what | result |
|---|---|
| rule 1, all pairs with m + s ≤ 9 edges | 5,239 pairs, 1,397,912 labellings built and verified, no two alike (nodes, and pictures) |
| rule 2, all labellings of all rooted trees to 7 edges, every q, every S | 56,725,209 built and verified |
| enough leaves; item 4; item 3; parity | all verified (sizes in `rules.py`) |
| rows 5, 6, pushing counts, **to 12 nodes** | agree: 6 of 1,841 and 73 of 4,765; 1,831 of 1,837; only the star has no Z_k, k ≥ 1 |
| section 4, pairs to 13 nodes | agree: 17,094, 16,111, 11,525 |
| D(a,b) with 11 edges (a, b ≥ 1); D(2,1), D(4,1) | agree |
| parity at k = 1 | agree: 9 of 11 at 8 nodes, 0 at 7 and 9 |
| section 3 | agree: 6,106 of 9,272 at 8 nodes, at most 4 changes |

Row 5 at 13 nodes: my own search ran out of time; the writer's `pairs.cpp`, re-run, gives the page's answer. The writer's `run.sh` runs and gives 36,885 and 19,600. **The 19,600 are all "enough leaves" builds**: `check.py` never builds rule 2 at a general q (row 2 reads as if it did; my run above covers it).

## 3. What is new

Read: Superdock §2 Theorems 2.17, 2.33, 2.34, Lemmas 2.44, 2.46, §5.2 statements and Lemma 5.4 (Theorem 5.9's proof not checked). The [2026 spider paper](https://arxiv.org/abs/2605.14295): Lemma 1 and the passage after it only. Huang, Kotzig, Rosa 1982 and Koh, Tan, Rogers 1979: **not opened**; used as quoted there and in `notes/papers_read_5.md`. Barrientos 2005 (corona): **not opened**. The hosts for Van Bussel's thesis and the Australasian Journal of Combinatorics were refused by the session's network; neither was read.

| rule | nearest known |
|---|---|
| 1, pushing | Huang–Kotzig–Rosa Lemma 2.1 (Superdock Thm 2.34): α part and graceful part, both on 0; the shared node ends on k, not 0. Koh–Tan–Rogers Thm 7 is the same gap. Rule 1 keeps 0 and asks T for a different labelling (root on −k). For k = 0 it is Lemma 2.1 itself. The demand on T (root on −k) was not seen in what I read. |
| 2, exchange | Same device of multiplying one tree's numbers so its lengths are the multiples: Stanton–Zarnke's Δ-construction (Superdock Thm 2.17), and as `README.md` records, Barrientos 2005 for coronas. Moving leaves while keeping all numbers and lengths: Hrnčiar–Haviar transfers (Lemmas 2.44, 2.46), a different move. Trading s leaves on q, …, sq for a whole tree was not seen in what I read. |
| enough leaves | Superdock Cor. 5.10 (existence, no bound); README Theorem 13 (copies, not leaves). New here only as a bound. |

Small point: the page says Chung and Hwang 1981 is unread; `LITERATURE.md` records it as transcribed and read twice.

## 4. The next step: S with one or two edges that do not join low to high (brief item 3)

Pushing keeps such a length l, so T, with its root on −k and the rest on 1..m, must use lengths 1..m with l replaced by l + m. Here l ≤ k, and S fixes k.

**A wall, by hand.** Below the root, T's numbers are 1..m, so every length ≥ m sits on its own root edge. Hence:
* one length l < m: T needs **at least 2 limbs** (edges of lengths m and m + l);
* two lengths below m: **at least 3 limbs**;
* l = m alone: **exactly one limb** (planted T), and then any graceful labelling of the rest serves, with k = 2m − r.

So for a fixed S with such an edge of length l, no planted T with more than l edges is reached by this kind of pushing.

**Table** (T to 9 nodes, some k ≥ the lengths; `scan holes` prints every size and also k = l only). Number of rooted trees that have such a labelling:

| nodes of T | trees; 2+ limbs; 3+ | l = 1, 2, …, m−1 (one length) | l = m | two lengths below m: range over pairs | pairs (l, m): range |
|---|---|---|---|---|---|
| 5 | 9; 5; 2 | 4, 3, 2 | 4 | 1 to 2 | 0 to 2 |
| 6 | 20; 11; 5 | 9, 9, 8, 6 | 9 | 2 to 4 | 0 to 6 |
| 7 | 48; 28; 12 | 22, 22, 22, 20, 13 | 20 | 4 to 9 | 0 to 14 |
| 8 | 115; 67; 30 | 59, 61, 60, 58, 50, 35 | 48 | 9 to 24 | 0 to 36 |
| 9 | 286; 171; 75 | 153, 152, 158, 158, 148, 132, 85 | 115 | 22 to 64 | 0 to 94 |

Among trees with enough limbs it is common but not universal: at 9 nodes 85 to 158 of 171 for one length, 22 to 64 of 75 for two. The pair (1, m) was found on no tree of 4 to 9 nodes. Every tree to 9 nodes has such a labelling for **some** l.

## Programs

`cd tools/meet/referee/gluing_rules_check && sh run.sh DIR` (DIR outside the repository; about 40 minutes, one thread). `trees.py`, `rules.py` (build and verify), `scan.cpp` (counts and the table), `dstar.py`, `nearest.py`, `leftover.py` (row 8; it reads the writer's `cover.cpp` list). The steps were run one at a time; `run.sh` as a whole was not.
