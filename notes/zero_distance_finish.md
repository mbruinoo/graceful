# One huge pile, 0 at distance 2 or more: a leaf two edges from v is enough, with few cases left (2 January 2027 UTC)

Brief: [finish the list](briefs/2027-01-02_zero_distance_finish.md). Items 1 and 2 are done for every v that has **a leaf at distance two**, up to the short lists below; item 3: the true exceptions have no such leaf; items 4 and 5: see §6.

## Answer first

Setting: a fixed tree T, one node p with b more leaves (the pile), b large; v at distance L from p. q₁, …, q_{L−1} are the nodes between them. Distance 0 and 1 are [Theorem Z](proofs/theoremZ_B.md) (**Proved**).

> **Statement E** (computer-assisted; two programs; no referee yet, so no status word). *Let v have a leaf s at distance two.*
>
> 1. *L = 2, and v has at least one leaf as a neighbour: v can carry 0 for all large b.*
> 2. *L ≥ 3, v has at least two leaves as neighbours, and there is a second branch: at v or at p, not a single leaf, not the one on the path between them, and not the one that contains s. Then v can carry 0 for all large b, unless T strips down to one of the **four even kernels** of §4. (For L ≥ 4: one of them with more path nodes of content 1.) For those it is done for every large b of one parity.*

*Stripping* is taking off small sets of branches that can always be put back (§2). In an even kernel every node other than p and v has an even number of children, seen from p.

* **Why it matters.** In the [first note](zero_few_nonleaves.md) the list of what was left grew with the tree. Here, for a v with a leaf at distance two, it does not grow: every tree of any size comes down to 1,557 small kernels, and every distance L ≥ 3 comes down to L = 3 (or 4).
* **One argument for all distances.** If v is settled at distance 3 with a small free number on q₁, then one more path node, with anything hanging on it, can be put between p and q₁, again and again (§3).
* **Nothing failed.** No tree was found that fails for a remainder class. What is left is "no labelling found by this method", not "impossible".

**What is not covered:** v without a leaf at distance two. Van Bussel's exceptions are all of this kind: the far end of a path at the middle of D(a,b), also with leaves added there. So this note says nothing new about them, and item 3 of the brief is *not* done: a proof that they are the only ones must treat that case.

![A tree with v at distance three from the pile, and its linear diagram](../figures/zero_distance_finish.png)

*A real tree* ([script](../src/figs/zero_distance_finish.py)), N = 18 edges. Blue: the path. Orange: the branch with the leaf s two edges from v. Green: the second branch. Purple: two leaves beside v, simply the two new top numbers. Grey: the pile, which takes what is left. This one works by hand for every N (§1).

**Credit.** The conjecture and its exceptions: Van Bussel 2004. "The pile takes what is left", pairs and halves: Superdock, Folz (see [Theorem Z](proofs/theoremZ_B.md)). Units and kernels: Theorem Z. Ours here: the small leaf s with q₁ free, the added path node, groups of branches at v. *Prior work:* no new search and no paper opened in this unit; the state of reading is that of the [first brief](briefs/2027-01-02_zero_few_nonleaves.md).

## Words

| word | meaning | example |
|---|---|---|
| pile | the b leaves at p; they take every number the tree does not use | grey in the picture |
| to pay | with p on 0, a pile leaf with number x has length x. So a tree node on x must *pay*: some tree edge must have length x | y on 10 is paid by the edge q₁–q₂ |
| unit | leaves and branches at one node that can be put back with any large number there; five shapes a…e (Theorem Z, §2) | a = two leaves on y and h−y |
| leg, head | a path of two nodes hanging at a node; a child of v that is not a leaf | c–s is a leg at v, c its head |
| content | what is left at a node after units: ∅, 1 (a leaf), P (a leg) or 2 (two legs) | |
| kernel | a tree with no unit to take off, or with one kept on purpose | |
| H, R, X, Cᵢ | contents: H of q_{L−1}; R of c without s; X of q_{L−1} without s if s hangs there; Cᵢ of qᵢ | |
| row | one way to number a kernel for all large N in some remainder classes, as expressions in N, A and free numbers | §1 |
| small, large | bounded; at least a fixed share of N | v, p, s are small, the rest large |
| group | branches at v that close among themselves | four legs |

## 1. The picture as a rule

Put p on 0 for now, v on −1. Take any A, small compared with N:

| node | q₁ | q₂ | c | s | y | z | v |
|---|---|---|---|---|---|---|---|
| number | A | N−2 | N−1 | 1 | N−2−A | N−1−A | −1 |
| its edge towards p | A | N−2−A | (v–c) N | N−2 | (v–y) N−1−A | 1 | N−1 |

The lengths are A, N−2−A, N, N−2, N−1−A, 1, N−1. The tree's numbers are A, N−2, N−1, 1, N−2−A, N−1−A, and v must pay N (no pile leaf can have that length). Same set. So the pile, with the other numbers, makes a graceful labelling; add 1 to every number and v is on 0. ∎

A is free. That is what carries the argument to all distances.

## 2. Stripping

* **Units** hang back at any node with a large number (Theorem Z, §2). So each content comes down to ∅, 1, P, 2. Only v and the small leaf s cannot carry units; s is a leaf anyway.
* **Leaves at v.** v has the lowest number, so a new leaf at v takes the new top number N+1. Nothing else changes. It moves N by one.
* **Groups at v.** Give new children of v the next top numbers M, M−1, …, and let their contents close among themselves, for one free x:

| heads | contents on them |
|---|---|
| 1,1,1,1 | leaves x; M−x; M−2−x; x−1 |
| P,P,P | legs (x, x/2); (M−x, M−2x); (x−1, M−1−x) |
| 1,P,P | leaf x; legs (M−x, M−2x); (x−1, M−1−x) |
| 1,1,1,P | leaves x; M−x; M−2−x; leg (x−1, (x−1)/2) |
| 2,P | legs (x, M+1−2x), (2x−1, x−1); leg (M−x, M+1−3x) |
| 2,2 | legs (x, (M−1+x)/2), ((M+1−x)/4, M−x); ((M−1−x)/2, (M−3−x)/4), ((3M−1+x)/4, (3M−1−3x)/4) |
| 1,1,1,2 | leaves x; M−1−x; x−1; legs (2x−4, x−2), (M+1−2x, M−x) |

  *Example, first row:* lengths M−x, x−1, x, M−2−x: the same set as the numbers. So at v at most eleven lists of contents remain: ∅, 1, 11, 111, P, 1P, 11P, PP, 2, 12, 112.
* **Branches at p** close alone (p is on 0 and the edge to p has the length of its own number). So at p at most one branch is kept.

If a second branch is needed, one is kept: then the lists are 1, P, 2, a head carrying one unit a…e, the nonempty lists above, and the seven groups.

## 3. One more path node

**Lemma.** *Let p–q₁ have q₁ on A, and no other number a multiple of A. A new node t between p and q₁, with any content, can be numbered without changing anything else.*

| content of t | t | what hangs at t |
|---|---|---|
| ∅ | 2A | |
| 1 | any t > A | leaf t−A |
| P | A+2b, any b | leg 2b, b |
| 2 | 2A | legs (a, a/2), (2A−a, A−a/2), a even |

*Proof.* The edge p–q₁ had length A and is gone; so length A must appear again, and t and its content must be paid. ∅: lengths 2A, A. 1: t, t−A, A. P: t, 2b, A, b. 2: 2A, A, 2A−a, a/2, a, A−a/2. ∎ Then t is the new q₁, and the lemma applies again. (After ∅ the next numbers are 4A, 8A, …; L is fixed, so take A small enough.)

If A is a multiple of a fixed number, the content of q₁ itself also closes alone (leaf A/2; leg A/2, A/4; two legs on a and A−a). So one row with q₁ bare serves all contents of q₁. The program tries this first, and treats the four contents one by one where it fails.

## 4. The table

For each kernel the program finds rows: v on −1 (sometimes −2, −3), s small, a few nodes near N, and the rest as the solution of a linear system. Example: L = 3, q₂ has a leg, v has a second branch y–z, N + A a multiple of 4 (p on 0):

| node | q₁ | q₂ | leg at q₂ | v | c | s | y | z |
|---|---|---|---|---|---|---|---|---|
| number | A | N/2+A/2−1 | N/2+A/2, N/4+A/4 | −1 | N−1 | 1 | N−2 | N/2−A/2−1 |

Lengths: A, N/2−A/2−1, N/2+A/2 (q₂–v), 1, N/4+A/4, N, N−2, N−1, N/2+A/2−1: again the numbers, with N for v. All 3,319 rows are in [`rows.jsonl`](../src/glue/zero_finish/rows.jsonl).

Some kernels need one or two of their own leaves small. Such a row is used only if these really are leaves of T; if one of them carries something, then kernel + unit at that leaf is a kernel of its own, and it is in the table too.

**Result: what is left.** ("m" = leaves beside v.)

| case | left |
|---|---|
| L = 2, m ≥ 1 | nothing |
| L = 2, m = 0 | (H,R) = (1,∅), (1,1), (P,∅), (P,1) with no other branch at v; and v with two legs, nothing else. For some remainders of N only. Settled as soon as a unit b…e hangs at a node of the kernel |
| L = 3, second branch, m ≥ 2 | **the four even kernels** |
| L = 3, second branch, m = 1 | the same, and X = 1, C₁ = 1, two leaves at a child of p |
| L = 3, second branch, m = 0 | 14 kernels (printed by `coverage.py`) |
| L = 3, no second branch, m ≥ 2 | s below c: (C₁,H,R) = (∅,∅,∅), (1,∅,∅), (∅,∅,1), (∅,∅,P), (1,1,1). s at q₂: (C₁,X) = (∅,∅), (1,∅), (P,∅), (∅,1), (∅,P), (P,P). All others are settled |

**The four even kernels** (L = 3, C₁ = 1, m leaves at v; y = a node with two leaves):

| | s | y hangs at |
|---|---|---|
| C | at a child c of v, H = R = 1 | p |
| D | at a child c of v, H = R = 1 | v |
| Q | at q₂, X = ∅ | p |
| W | at q₂, X = ∅ | v |

* *Why one parity is missing.* Put p on 0, v on −o, and let c(u) be the number of children of u. Adding all lengths mod 2 gives: the sum of c(u)·f(u) over all nodes is even exactly when o(N+1) is even. In an even kernel only v counts: c(v)·o and o(N+1) must have the same parity. With o = 1 (v on −1) this leaves one parity of N.
* *How narrow the gap is.* One unit b…e at any node of an even kernel settles it for all N. So does one more path node with content ∅, P or 2 next to p. One more with content 1 does not: so for L ≥ 4 the gap is there only if q_{L−2} and q_{L−3} both have content 1. A unit b…e on a leaf of an added pair was checked one level down: settled in all 136 cases. Deeper than that: not done.
* *A neighbour done by hand.* Kernel C with H = R = ∅ and m = 0 is also left by the rows, for N even. Put (p on 0) q₁ on −1 with its leaf on N−5, q₂ on N−2, v on −2, c on N−4, s on 1, and the branch at p on 5 with leaves 2, 3. Lengths 1, N−4, N−1, N, N−2, N−5, 5, 3, 2: these are the numbers, with N and N−1 for the two low nodes. Good for every N ≥ 11. So q₁ low and o = 2 is a way round that the table does not use.

## 5. What was checked, and how

[`src/glue/zero_finish/`](../src/glue/zero_finish/), one thread. `./run.sh` checks the table in 1.5 minutes; `./run.sh search` finds rows again (about 17 minutes). Run once more from nothing, it gave other rows and the same lists of what is left, apart from one of the 136 kernels of §4 that needs a longer search.

1. **Search**, `closeup.cpp` with `table.py`: all ways to match lengths and numbers, as linear systems in fractions. A row is kept only if lengths and payments agree *as expressions* in N, A and the free numbers, every number that is not small is at least a fixed share of N, and no two expressions are equal. So a row is good for all large N in its classes, not for samples.
2. **Second program**, `check.py`, shares no code with it and reads only the table: the same identities; then for each kernel and each remainder of N a labelling in whole numbers near 10¹¹. 41,682 classes; every kernel in the table complete; for the four even kernels ([`rows_half.jsonl`](../src/glue/zero_finish/rows_half.jsonl)) one parity.
3. **Nothing forgotten**, `coverage.py`: makes the list of needed kernels from §2 and looks each up.
4. **Random trees**, `reduce_test.py`, written from the definitions: 2,000 trees with 5 to 39 nodes, each v with L = 2 (m ≥ 1) or L = 3 (m ≥ 2, second branch). 1,365 of 1,366 end at a complete kernel; the other is kernel W with a path of three at q₂, which §4 settles.
5. **Whole labellings**, `build.py`: row, up to three more path nodes, units, leaves, groups, branches at p; all lengths 1…N compared, pile included. 40 labellings, N from 3 to 50 million, trees to 74 nodes, L = 2 to 6.

*Machine-only:* the table of rows. §1, §2 and §3 are by hand. *Not done:* a bound for "large"; the constants are bad (A is about N/2000, and it doubles with each path node).

## 6. What next

1. **v without a leaf at distance two.** Two kinds. (i) v has a grandchild, but all of them have children. Let s be loaded: a child of s on w has length w−1, not w. In random samples (not exact) for L ≥ 3 with a second branch, nearly every class closed with a chain w, w+1, … that carries one length down; the exact rows with the size of the chain as a second parameter were tried and not finished. (ii) All branches at v are leaves. Here the true exceptions are, so here they must come out.
2. **The four even kernels:** v on −2. For o even the parity condition of §4 is empty. It needs one more small node, and that node must be allowed to carry pairs of leaves.
3. Item 4 of the brief, a choice that removes the list: partly yes. Which leaf at distance two is s, and which branch is kept, is free, and that settles most of what one choice leaves.
4. Item 5 (linear size): not started.

## Guess and result

*Guess, written before any program of this unit.* Worked out on paper before it: a head is in trouble only for three types of branches and the wrong remainder; four heads with h₁+h₃ = h₂+h₄ close with one free number; a child of q₁ can be put low; nodes hanging at a low node cannot close alone. *Guess:* distance 2 can be finished with finitely many rows and no exception beyond Van Bussel's; three or more legs at heads in any position close; all distances are within reach with a computer-found table; 60%.

*Result.* Finitely many rows: yes, for v with a leaf at distance two and one beside it. All distances from one: yes, by the added path node, which I had not foreseen. Three legs at heads in *any* position: wrong in rare classes; right for consecutive heads. The full statement: no.
