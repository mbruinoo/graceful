# One pile of leaves, at every size, with a small constant (1 Jan 2027 UTC)

## Answer first

The statement wanted: *v has at least C·s leaves ⇒ graceful with v on 0*, where s counts the nodes that are not leaves
at v (v included). **I did not reach C ≤ 100 for all trees, and stop at the brief's second end condition:** I see no
step today that brings a provable C for all trees below 1000. What there is:

1. **A newer claim than ours.** T. Choi (manuscript written by an AI model, dated 28 Dec 2026, MIT licence),
   [*Positive consistent labelings of rooted trees with span at most 2^17·n*](https://github.com/supertaejun544-cell/GracefulTreeConjecture-positive-consistent-labelings):
   **C = 131,072 for every tree and every v**, against 10^4·2^120 in our [Lemma 1](proofs/few_nonleaves_number_B.md)
   and 10^106 in [Liu](https://arxiv.org/abs/2612.24069). Introduction, path selection, first stage and the closure
   formulas read; the end of the proof not read; nothing run; **not checked by us**.
2. **The truth looks like C ≤ 1.** **Observation** (all rooted trees with s ≤ 13): distinct numbers with top number
   M ≤ s always exist, so **one** leaf at v is enough. Seen before for s ≤ 12 ([notes](reusable_lemmas.md)).
3. **Small constants for shallow trees** (argued below, not refereed): every node within **2** of v: **2s** leaves
   at v are enough; within **3**: **13s**. Any number of nodes, any degrees.
4. **A lead for lowering 131,072.** Choi's proof runs on paths of 8 edges. The path that pays one waiting length
   already exists with **6** edges, and the path that turns one waiting pair into two with **7** (formulas in §4,
   tested on random integers). No proof has been rebuilt on them; I guess they are worth a factor of a few, not of 100.

![A tree built by the rule of section 3, beside its linear diagram](../figures/one_pile.png)

## 1. What is true (step 1 of the brief)

Rooted at v, v on 0, the other s−1 nodes get different numbers in [1, M] whose edge lengths are the same set.
Then any N − (s−1) leaves at v with N ≥ M finish, so the leaves needed are M − s + 1.

| s | 2–5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|
| rooted trees that need M = s (all others: M = s−1, graceful with v on 0) | 0 | 1 | 1 | 3 | 3 | 4 | 5 | 9 | 9 |

None needs more ([`leastM.cpp`](../src/onepile/leastM.cpp); s = 14 did not finish in 400 s). The first tree that
needs M = s: v with two children, which have two children and one child.

**Large s** ([`anneal.cpp`](../src/onepile/anneal.cpp), random search, 4 s each, one tree per family and size,
M = 1.05 s, 1.5 s, 3 s). Trees with all legs of 2 are built up to s = 1000 at 1.05 s. Uniform random trees are built
up to s = 100, not at 200; binary trees up to 50; paths and caterpillars mostly fail from 50 on. A path has a
graceful labelling from its end, so this is the search's weakness and says nothing about M.

## 2. Where 2^120 comes from, and what halving really costs

**Moves that pay for themselves,** below a node numbered p: two children y, p−y (lengths p−y, y); one child p/2;
a path x, p−x, p−2x.

**Halvings never need to be nested more than twice.** At each node pair the children. If one is left over and has a
grandchild, lay a path of three through it (no halving). Otherwise it is a leaf (p/2), or a node with leaf children:
pair those, and if one is still left, p/2 and then p/4. Halves end a branch, so no downward path meets more than two.
This answers question 2 of the brief: **yes.** It does not give a small C, because of the next two facts.

* **Pairs shrink anyway.** One of y, p−y is at most p/2. After h levels of pairs a number is about p/2^h, and it must
  still be larger than the count of numbers already used. So branches of height h cost about 2^h·s.
* **Self-paying pieces cannot climb.** *If new nodes hang below a node numbered p > 0, and their edge lengths are, as a
  set, their own positive numbers, then every new number is below p.* Proof: the largest new number M is the length
  of some edge between two positive numbers, so one end is at least M+1; that end is not new; it is p. ∎
  So a long branch cannot be cut into independent self-paying pieces. One must leave a length waiting for a node and a
  number waiting for an edge (a "waiting pair"), and pay them on a later path that starts higher.

In [our Lemma 1](proofs/few_nonleaves_number_B.md) (method Folz) the left-over branches have height up to 41: the grid
2^64 keeps halves whole and apart, and a further 2^56 pays for the shrinking. In Choi's, paths of 8 edges leave height
7: 2^17 = 2^7 (grid) × 2^10 (room).

## 3. Shallow trees (argued here, not refereed)

m = s−1, the number of nodes other than v. "Used" means given to a node or reserved for one: never more than one
number for each node.

> **Height 2.** *If every node is within 2 of v, there are such numbers with M ≤ 3m−2.* So 2s leaves at v suffice.

Give the q children of v that have children the numbers 2m, 2m+2, …, 2m+2(q−1). As q ≤ m/2, all are at most 3m−2.
(A child of v may have any number: it is also the length of its edge.) Under a node with number x, pair the leaves;
if one is left, it gets x/2, which lies in [m, 3m/2) and is reserved at once. For a pair choose y below x/2 with y and
x−y both unused. There are x/2−1 ≥ m−1 values of y, each used number rules out at most one (itself, or x minus it),
and at most m−2 numbers are used. Last, the childless children of v take any unused numbers. ∎

> **Height 3.** *If every node is within 3 of v, M < 40m/3.* So 13s leaves at v suffice.

* Children of v with grandchildren ("deep", at most m/3 of them): 12m, 12m+4, …, all below 40m/3. Children of v with
  only leaf children: 2m, 2m+2, ….
* Under a deep node x pair the children. A left-over child b: choose, if possible, a leaf, else a child with an even
  number of leaf children. It gets x/2. If it had to be a child with an odd number of leaf children, one of those
  gets x/4. These halves and quarters lie in disjoint ranges and are reserved first.
* A pair of children b₁, b₂ where one of them has children: y even with 2m ≤ y < x/2, and y, x−y, with y/2 or
  (x−y)/2 if that node has an odd number of children, unused and different. There are at least 2m such y. Each used
  number rules out at most two (y or x−y; y/2 or (x−y)/2) and the new numbers clash among themselves at one value at
  most: at most 2m−3 in all. A pair of two leaves: any y below x/2, as above.
* Then every node with leaf children has a number of at least 2m, and the leaves are paired as for height 2. ∎

[`height3.py`](../src/onepile/height3.py) builds this rule and checks each labelling from scratch, including the
graceful tree with its leaves: 3,000 random trees of 2 to 60 nodes and 60 of 500 to 2000, for each height. Largest
top number seen: 2.75 m and 12.8 m.

*What is already known.* Choi's lemma on short branches (his §2, read) gives about (h+1)·2^(h−1)·s for height h,
so about 6s and 16s here: the gain is a factor of about 2 at height 2 and little at height 3. Superdock and Liu give
the existence for every tree. Trees of diameter at most 4 are graceful (Huang, Kotzig, Rosa 1982), without v on 0.

## 4. Shorter paths than Choi's (a lead, not a theorem)

A **waiting pair** (H, t): the length H has been used and needs a node; the number t has been given and needs an edge.
A path starts at a node numbered p. A, e: every number below is in [e, A]; H ≥ 0.8A; t ≤ 0.15A; u is free.

**Pay a pair, 6 edges** (Choi: 8 edges, two formulas, five cases). The six lengths are the five other new numbers and t.

| when | new numbers along the path |
|---|---|
| p ≥ 3e | (p−H+t+u)/2, (p+H−t−u)/2, H−t−u, H−u, **H**, u, with max(e, H−t−p+2e) ≤ u ≤ H−t−e |
| p ≤ H−t−3e | (p+H+t+u)/2, **H**, (H−p−t−u)/2, (H−p+t−u)/2, (H−p+t+u)/2, u, with e ≤ u ≤ H−p−t−2e |

*Example* (p = 10, H = 100, t = 7, u = 85): 10 – 1 – 9 – 8 – 15 – **100** – 85 has lengths 9, 8, 1, 7, 85, 15.

**One pair becomes two, 7 edges** (Choi: 6 edges to join, then 2). w small, p ≡ w mod 2, p ≥ 3w+2e:
w, **H**, 2w, p−w, (p−w)/2, (p−3w)/2, p−3w. The lengths are H−w, H−2w (both long, both new waiting lengths) and the
new numbers except H and 2w.

*Both:* [`gadgets.py`](../src/onepile/gadgets.py), 200,000 random cases each. Each window has width of order A, where
Choi's closure has A/146. *Shortness:* an exhaustive search over paths with one free number, each length being one of
the other new numbers or t, finds no paying path of 2 to 5 edges ([`gadget.cpp`](../src/onepile/gadget.cpp)), and none
with two free numbers either. For the split with small neighbours of H, 6 edges serve 381 of 480 sample cases and 7
serve all ([`split.cpp`](../src/onepile/split.cpp)); that 6 cannot be completed is **not** shown.

**What a rebuild would need:** Choi's order of assignment with these formulas, all selected paths of 7 edges (left-over
branches of height 6 instead of 7), and his counts done again. The forests alone then cost about 2^6·s times a factor
for room, so this road cannot reach C ≤ 100, and I do not expect C < 1000 from it.

## 5. Next, if wanted

* Referee Choi's preprint. If it holds, [Lemma 1](proofs/few_nonleaves_number_B.md) can cite it in place of Λ
  (that case already costs the joint size nothing).
* Below 1000 for all trees needs branches that do not shrink: children numbered above their parents, which by the
  climbing fact means pairing across different nodes. I have no construction.

## 6. Guessed and found ([`expected.md`](../src/onepile/expected.md))

| guess | found |
|---|---|
| M ≤ s up to s = 13 | right |
| a local search reaches M = 2s easily to about 100 | only for some families |
| a paying path of 5 or 6 edges | 6, and none shorter in the class searched |
| no provable C below 1000 for all trees today | right |

Run everything: [`src/onepile/run.sh`](../src/onepile/run.sh).

## Words

| word | plain meaning | example |
|---|---|---|
| pile | the leaves at v | a star is one pile |
| used | a number given to a node or kept for one | x/2 kept for a lone leaf |
| waiting pair (H, t) | a length with no node yet, a number with no edge yet | (100, 7) in §4 |
| paying path, split | a path that removes a waiting pair; one that turns one into two | §4 |
| left-over branch | what hangs below a marked node outside the chosen paths | height 7 in Choi |
