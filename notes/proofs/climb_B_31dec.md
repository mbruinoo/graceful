# Every tree on n nodes has at least min(n−1, ⌈10n/13⌉) different edge lengths (reader B, 31 Dec 2026)

**Theorem.** Every tree on n nodes can be numbered 0, …, n−1, each number once, so that its edges have at least
min(n−1, ⌈10n/13⌉) different lengths (length = difference of the two numbers). Computer-assisted.

The two gluings, the numbering of the 2-node paths and the induction on a good edge are
[Rosa and Širáň's](https://doi.org/10.1002/jgt.3190190207) (1995), who proved 5n/7. This file is the writer's argument
([`CLIMB.md`](../../src/blurred/CLIMB.md), sections 0 to 5) rewritten after referee A
([report](../../tools/meet/referee/climb_A.md)), with one change: a sharper count of the caught lengths (§4). It cuts the list
of mixes from 211,725,040 to **5,094** and the trees left to a search from 7,426 to **129**. Own program:
[`check_climb_B/`](check_climb_B) (`./run.sh`, about 20 seconds; [output](check_climb_B/run.out)); written without reading
the writer's or referee A's programs.

## 0. Words

| word | plain meaning | example |
|---|---|---|
| bipartite numbering | colour the nodes in two colours, every edge joining two; one colour (the **low** one) gets 0, …, a−1 | path numbered 0–3–1–2 |
| size | how many different edge lengths | that path: 3 |
| Y | a middle node with three paths of two nodes (7 nodes) | |
| A | Y with one more leaf at its middle (8 nodes) | |
| B | a node with two paths of two nodes and one node that has two leaves (8 nodes) | |
| the five | the two trees on 4 nodes, Y, A, B | |
| good edge | both sides have at least 4 nodes and neither side is one of the five | |
| irreducible branch | a rooted tree in which every sub-branch, itself included, has under 4 nodes or is one of the five | node with two leaves |
| w, b, lost | nodes of a branch; nodes of its root's colour; w minus the size we use for it | node with two leaves: 3, 1, 1 |
| caught length | a length no branch uses that a centre edge has | |

## 1. What is proved by induction

**Claim.** Every tree on n ≥ 4 nodes that is not one of the five has a bipartite numbering of size ≥ 10n/13.

This gives the theorem: n ≤ 3 is graceful, and so are the five (size n−1). Nodes are listed as parents of nodes 1, 2, …:

| tree | parents | graceful numbering of nodes 0, 1, … |
|---|---|---|
| path of 4 | 0,1,2 | 0 3 1 2 |
| star of 4 | 0,0,0 | 0 1 2 3 |
| Y | 0,1,0,3,0,5 | 0 1 4 5 3 6 2 |
| A | 0,1,0,3,0,5,0 | 0 1 3 6 2 7 4 5 |
| B | 0,1,0,3,0,5,5 | 0 1 5 7 2 6 3 4 |

**n ≤ 16: machine** (all 32,500 trees on 4 to 16 nodes other than the five). Let n ≥ 17.

**A good edge.** Both sides satisfy the claim. Join the two numberings ([`sevenths_B`](sevenths_B_31dec.md) §1): sizes add. ∎

**No good edge.** Every edge has a side with under 4 nodes or equal to one of the five, so of at most 8 nodes; the other side has at
least 9. Point each edge to its big side. No node has two edges pointing away from it (the small side of one would hold the big side
of the other), so some node z has every edge pointing to it: every branch at z has at most 8 nodes. Let B be a branch at z. For the
edge above any node of B (the edge to z included), the side away from z has a complement of at least 17−8 = 9 nodes; the edge is not
good, so that side has under 4 nodes or is one of the five. So **every branch at z is irreducible**. §3 to §5 number this tree. ∎

## 2. The irreducible branches

A branch has w ≤ 8 nodes and, being irreducible itself, w is 1, 2, 3, 4, 7 or 8.
* w ≤ 4: every rooted tree counts (its sub-branches are smaller, or it is one of the two 4-node trees): 1, 1, 2 and 4 of them.
* w = 7: it is Y, and no sub-branch may have 5 or 6 nodes. Rooted at the middle: fine. Rooted at the middle of an arm: a sub-branch
  of 5 nodes. At the end of an arm: one of 6. So **one**.
* w = 8: it is A or B, and no sub-branch may have 5 or 6 nodes, nor be a 7-node tree other than Y. A rooted at its middle, or at the
  single leaf (below it: Y by its middle): fine. A rooted on a 2-node path: a sub-branch of 6 nodes, or a 7-node one that is not Y.
  B rooted at the node with the two 2-node paths: fine. Rooted at the node with the two leaves: a sub-branch of 5. At one of those
  leaves: below it is Y hung by the middle of an arm, which has a sub-branch of 5. On a 2-node path: a sub-branch of 6, or a 7-node
  one that is not Y. So **three** rooted trees in all.

That is 12: the leaf, the 2-node path, and ten others. For each of the ten, and **every depth d = 0, …, b−1**, the table gives a
bipartite numbering of the branch with 0, …, w−1, the root's colour high, the root numbered w−1−d, of size w − lost.
Node 0 is the root; the numberings for d = 0, 1, … are separated by dots. (Found by trying all numberings; each row can be checked
by hand.)

| class | rooted tree | parents | size | numberings, d = 0 · 1 · … |
|---|---|---|---|---|
| p | 3-node path hung by an end | 0,1 | 2 | 2 0 1 · 1 0 2 |
| c | node with two leaves | 0,0 | 2 | 2 0 1 |
| s2 | 4-node path hung by an end | 0,1,2 | 3 | 3 0 2 1 · 2 1 3 0 |
| s3 | star of 4 hung by a leaf | 0,1,1 | 3 | 3 0 1 2 · 2 0 1 3 · 1 0 2 3 |
| s2 | 4-node path hung by a middle node | 0,0,1 | 3 | 3 1 0 2 · 2 0 1 3 |
| s1 | star of 4 hung by its middle | 0,0,0 | 3 | 3 0 1 2 |
| Y | Y by its middle | 0,0,0,1,2,3 | 5 | 6 0 1 2 3 5 4 · 5 0 1 2 6 3 4 · 4 0 1 2 5 6 3 · 3 0 1 2 4 6 5 |
| A | A by its single leaf | 0,1,1,1,2,3,4 | 6 | 7 0 4 6 5 1 2 3 · 6 0 4 7 5 1 2 3 · 5 0 7 4 6 1 2 3 · 4 1 7 6 5 0 2 3 |
| B | B by the node with the two 2-node paths | 0,0,0,1,1,2,3 | 6 | 7 0 1 2 3 6 5 4 · 6 0 1 2 3 7 5 4 · 5 0 1 2 6 7 3 4 · 4 0 1 2 5 6 7 3 · 3 0 1 2 4 5 7 6 |
| A | A by its middle | 0,0,0,0,1,2,3 | 6 | 7 0 1 3 2 6 4 5 · 6 0 1 2 3 7 5 4 · 5 0 1 3 2 6 7 4 · 4 0 1 2 3 5 7 6 |

So the classes (w, b, lost) are: c (3,1,1), p (3,2,1), s1 (4,1,1), s2 (4,2,1), s3 (4,3,1), Y (7,4,2), A (8,4,2), B (8,5,2).

## 3. The numbering at z

Let z carry t leaves, s paths of two nodes, and K branches of size ≥ 3 with W nodes in all. Write T(s) = ⌊(5s+1)/3⌋.

**Leaves and 2-node paths.** z with these alone has a bipartite numbering with z = 0 of size ≥ T(s) + t
([`sevenths_B`](sevenths_B_31dec.md) §2: the path numbering, shared with the star of the leaves).

**The rest, H** (z and the K branches, W+1 nodes). Give z the number 0. Order the branches by class c, p, s1, s2, s3, Y, A, B, the
first outermost. Branch i takes the next w−b low numbers (from 1 up) for the colour without its root and the next b high numbers
(from W down) for the root's colour. This is bipartite with z low. Put S_j = w₁+…+w_j (S₀ = 0) and C_i = b₁+…+b_{i−1}.

* A length inside branch i is M + d with M = W − S_i and 1 ≤ d < w_i. So it lies strictly between W−S_i and W−S_{i−1}: **no two
  branches share a length, and none uses W − S_j** (0 ≤ j < K).
* The root of branch i, at depth d, is numbered W − C_i − d, and that is the length of its centre edge. So it **catches** W − S_j
  exactly when C_i + d = S_j. Every depth 0 ≤ d < b_i is free (§2), and different centre edges have different lengths.

So, with h the number of blocks [C_i, C_i + b_i) that contain some S_j with j < K, **size(H) ≥ Σ(w − lost) + h**.

**Gluing.** z is numbered 0 and low in both parts, so the share gluing ([`sevenths_B`](sevenths_B_31dec.md) §1) adds the sizes:
the tree has a bipartite numbering of size ≥ size(H) + T(s) + t.

## 4. Counting the caught lengths

Let c, p, s₁, s₂, s₃ count the small branches by class and G the number of Y, A, B branches. Put k = c+p (those with w = 3) and
β = c + 2p + s₁ + 2s₂ + 3s₃ (the sum of b over small branches).

**h ≥ h_small + ⌊G/2⌋, where h_small ≥ β/3 if β ≤ 3k, and ≥ (β+k)/4 if β > 3k.**

* *Small blocks.* They fill [0, β). Each has length b ≤ 3, and the S_j are at least 3 apart, so no block holds two: every S_j below β
  is caught by its own block. Because b < w, β is less than the total size of the small branches, so all these S_j belong to small
  branches: they are 0, 3, 6, …, 3k, 3k+4, 3k+8, …. If β ≤ 3k there are ⌈β/3⌉ of them below β; otherwise ⌈(β+k)/4⌉.
* *Big blocks.* Take them in consecutive pairs. A pair starts at x = C_i and is at least 8 long (b ≥ 4 each). Here S₀ = 0 ≤ x and,
  if i > 1, x = C_i ≤ S_{i−1} (because b < w), and i−1 < K−1. Consecutive S's differ by some w ≤ 8. So the first S_j ≥ x with
  j ≤ i−1 lies below x+8, inside the pair. Each pair therefore gives at least one more block to h. ∎

(The writer's bound was c/3 + m/4 + G/2 − 5/2; it did not use S₀ = 0 and gave the p, s2, s3 branches no extra credit.)

## 5. The end

We want size(H) + T(s) + t ≥ 10(1 + W + 2s + t)/13. Since T(s) + t ≥ 10(2s+t)/13 − 1/13 (s = 0, 1 by hand; for s ≥ 2 use
T(s) ≥ (5s−1)/3), it is enough that 13·size(H) ≥ 10(W+1) + 1, that is,

  13h ≥ 11 + 4(c+p) + (s₁+s₂+s₃) + 5·#Y + 2·(#A + #B).

Put in §4, with ⌊G/2⌋ ≥ (G−1)/2, taking the smaller of the two cases for each class. It is enough that

  **c/3 + (14/3)p + (9/4)s₁ + (11/2)s₂ + (35/4)s₃ + (3/2)#Y + (9/2)(#A + #B) ≥ 35/2.**

**Machine:** the mixes below this line number **5,094**. For each the program computes h itself; **56** fail
13·size(H) ≥ 10(W+1)+1. For each of the 56, all s, t with n ≥ 17 and size(H)+T(s)+t < ⌈10n/13⌉ are listed (**121** triples).
For each, every choice of shape inside the classes s2 and A is built by §3 and measured; **129** trees still fall short, the
largest on **95** nodes. **Machine:** each has a bipartite numbering of size ≥ ⌈10n/13⌉, found by search and re-checked. ∎

With §1 this proves the claim, and so the theorem. ∎

## 6. What is machine-only

| list | how many | replaced by hand? |
|---|---|---|
| trees on 4–16 nodes other than the five | 32,500 | no |
| mixes below the line of §5 (compute h) | 5,094 (writer: 211,725,040) | the list is cut, not removed |
| trees the rule of §3 leaves short | 129, at most 95 nodes (writer: 7,426, at most 212) | no; each needs one numbering |

The numberings of §2 and of the five are printed, so they are not machine-only.

**Can the box go entirely?** Not by this count alone: branches of class c gain only 1/3 (in units of 1/13) each, so mixes with up to
52 of them stay below the line. A separate formula for centre trees made of c branches, leaves and 2-node paths
(CLIMB §7, checked by referee A) would remove some short cases, but not mixes of c with other classes, since two gluing parts are
all the share gluing gives at one node. Not tried further.

## 7. The program

Besides §1, §2 and §5 it: checks §4's bound on every mix of the box and §5's line on 20,000 random mixes above it; measures the
path numbering for s < 200; and runs the whole argument as an algorithm (good edge and join, or sink node, branch list, §3) on 400
random trees of 17 to 119 nodes and on random centre trees from 2,000 tries, re-checking each numbering. Controls that must fail
or differ, and do: Y has no bipartite numbering of size 6 (exhaustive); a share without its shift; h is not the number of branches.

## 8. Referee A's points

| A's point | here |
|---|---|
| "size = W − lost + h" is only ≥ | stated as ≥ (§3) |
| does S₀ = 0 count | yes (§3, j from 0); it is part of why the box shrinks. A's count of 56 short mixes with S₀ is the same as here |
| 679/156 unexplained | gone; the line is derived in §5 |
| "every sub-branch" includes the branch | said (§0, §1) |
| the box rests on one program | now a third, written from this text |
| §7: the rule gives z the number 2q | not used in this proof; to be fixed on the page (swap the colour blocks) |

**Not reviewed here:** CLIMB sections 7, 7a and 8 (leads and observations, outside the theorem). No status is set.
