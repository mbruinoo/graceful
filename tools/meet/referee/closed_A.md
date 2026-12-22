# Referee A: the two stacks, and the class built with no search

Items refereed: sections 2 and 5 of [`src/closed/WRITEUP.md`](../../../src/closed/WRITEUP.md) (section 1 read for definitions only). I did not read `closed_B.md`.

**Both main results hold.** The "last node comes off alone" equivalence has no gap. The theorem of section 5 is true and its proof works for exactly the stated class, after small repairs of wording. Two things change how they should be presented:

* **The two-stack machine is the known transfer method, one leaf at a time** (argument in "Known results" below).
* **The "simplest case" of the class is, from memory, already in print** (trees with an even degree sequence, Balbuena and others, 2007). What may be new is the case with leaves above the bottom level. That paper is not in [`LITERATURE.md`](../../../LITERATURE.md) and should be opened before anything is said about novelty.

| # | Claim | Verdict |
|---|---|---|
| 2.1 | Lemma 1: take the hole out of a separated stage and a graceful line is left | **NO GAP FOUND** |
| 2.2 | Lemma 2 and the table of eight steps | **NO GAP FOUND** (read "separated" for r ≥ 1) |
| 2.3 | Last node comes off alone iff every step was on x or y; then every node comes off in reverse | **NO GAP FOUND** (one line added) |
| 2.4 | "These builds are the chains of sorted-gap inserts, each new node right beside the one before" | **GAP REPAIRED** (stated without argument) |
| 2.5 | The machine: a = \|L\| − q, b = \|H\| − q, forward and back, m never enters | **NO GAP FOUND** |
| 2.6 | Grid picture: a node with c children is walked along for exactly c steps | **NO GAP FOUND** (c steps in total; several visits are allowed) |
| 5.1 | Statement of the theorem | **GAP REPAIRED** (condition 1 must say "non-leaf nodes") |
| 5.2 | There is room for the planned order | **GAP REPAIRED** (two inequalities not written) |
| 5.3 | What each node does | **NO GAP FOUND** |
| 5.4 | The counts fit | **NO GAP FOUND** |
| 5.5 | "So tᵢ₊₁ is there when the finger arrives" | **GAP REPAIRED** (the order inside the stacks needs an induction) |
| 5.6 | "The leaves of (3) sit at any depth from 1 to h" | **FALSE** as written: depths 1 to h − 1 |
| 5.7 | "A class of trees of every diameter" (summary, item 3) | **GAP REPAIRED**: true for every diameter ≥ 2, but odd ones only by adding a bare stem |
| 5.8 | The 20-node example | **NO GAP FOUND** (replayed) |
| 5.9 | Closing remark: "only a leaf, or an even node served on the way, may be passed" | **FALSE** if read literally, 5 nodes. The theorem does not use it |

## Section 2, line by line

**2.1.** Separated means that the used brackets over the hole are exactly the lengths Q+1..m. Closing the hole takes r = Q − q + 1 off each, giving q..m − r. The other used lengths are 1..q − 1 and do not change. Together that is 1..m − r, once each, on m − r + 1 nodes in slots 0..m − r, and the graph is connected.

**2.2.** For r ≥ 2, "closed after the step" forces the new label to be p or P and the length to be q or Q, so there are eight cases.

* Since x = p − q = P − Q and y = P + q = p + Q, the four "fine" rows are the four steps on x or y.
* For the others, a placed parent at p + q lies above P, so it crosses. A placed parent at P − q lies below p, so it crosses. p − Q and P + Q do not cross. This matches the table.
* Used lengths below q stay below every later q, and used lengths above Q stay above every later Q. The hole only shrinks, so a bracket keeps its side as long as r ≥ 1. A wrong bracket therefore stays wrong, and a right one stays right.
* With r = 0 there is no hole, and "separated" should not be used.

**2.3.** Look at the stage before the last step: one hole p and one unused length q. The last node goes on p by the bracket q.

* By rule T1 ([README §24](../../../README.md)) it comes off alone iff the brackets over slot p are exactly those longer than q. That is "separated" at r = 1.
* By Lemma 2 this holds iff all earlier steps were on x or y. The last step is always on x or y.
* *Line to add:* for the reverse order, the closed-up line of stage k, with its newest node removed and the slot closed, is the closed-up line of stage k − 1. Lemma 1 applies to every stage.

**2.4, repair in full.**

* *Forward.* In the closed-up line the hole is one gap. The newest node was put on p or P, so it is right beside that gap, and the next node goes into that gap. "Separated" says exactly that the gap is sorted, and a bracket from x or y has the length that rule T2 of §24 asks for.
* *Back.* Take such a chain. Each node is put into a gap touching the node before, so the later gaps are nested and all later nodes go into one place. Open a hole there wide enough for them. The nodes placed so far then fill two end blocks of labels, so X is one block. The gap is sorted with some count k, so opening it lengthens exactly the k longest brackets and Y is one block too. Every stage is therefore closed and separated, and by Lemma 2 every step is on x or y. ∎

**2.5.** |L| = p and index = label on L, so x has index p − q = |L| − q. On H, index j means label m − j, so y has index m − P − q = |H| − q.

* From x, a forward step uses label P and length Q. Then |H| grows by 1, q stays, and b goes up 1.
* From x, a back step uses label p and length q. Then |L| and q both grow by 1, so a stays and b goes down 1.
* From y it is the mirror image. Both fingers are q − 1 below their tops, and q never falls.
* *Worth adding:* the finger just used does not move, so some finger always points at a node. The machine never gets stuck; it can only build the wrong tree.

**Own check.** [`work_closed_A/stagesA.cpp`](work_closed_A/stagesA.cpp) lists every closed build from the definition for m = 1 to 9 brackets (24,248 builds and 43,105 stages at m = 9). It tests the crossing table, Lemmas 1 and 2, and both directions of 2.3, with no exception. At m = 9, 10,036 builds use only x and y.

## Section 5: exactly which trees

Write c(w) for the number of children of w. For a node p with a non-leaf child, let m be its number of non-leaf children and E the number of those with an even count. T rooted at v is in the class iff:

* every non-leaf node either has only leaf children and is at depth h − 1, or has m odd, E < m, and exactly E leaf children;
* c(v) is odd.

Consequences, each a line of arithmetic:

* c(p) = m + E, so c(p) is even iff E is odd. At v, (4) says E is even, so E < m is automatic there.
* A node p with a leaf child and a non-leaf child has E ≥ 1, hence m ≥ 3. Such a leaf is at depth 1 to h − 1. This is the correction in 5.6.
* **v has one child, or v is the centre.** If m = 1 at v then E = 0 and c(v) = 1. Otherwise m ≥ 3, three branches reach depth h, and the diameter is exactly 2h.
* If v has one child w, then c(w) is odd. This follows from E < m = 1. The tree is a bare stem on a smaller member, or on a star with an odd number of leaves. A stem costs nothing: if w can carry 0, so can a new leaf hung on w (give the leaf the new top label, then turn the line round). **So the real content is the case where v is the centre and the diameter is 2h.**
* This settles 5.7. Paths and stems give every diameter ≥ 2, including the odd ones. Members with v at the centre have even diameter only.
* **Caterpillars in the class are exactly the brooms:** a path from v ending in a node with any odd number of leaves (h ≥ 2). Any p with m ≥ 3 has three branches of length 2 or more, which no caterpillar has.

Number of rooted members with n nodes; "bottom only" means all leaves at depth h:

| n | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| members | 12 | 13 | 21 | 24 | 38 | 45 | 66 | 80 | 119 | 146 | 207 | 266 |
| bottom only | 11 | 12 | 18 | 21 | 30 | 37 | 50 | 63 | 86 | 110 | 145 | 194 |

The class is thin: 66 of the 48,629 trees on 17 nodes. The first member with a higher leaf has 11 nodes and diameter 4. The first with v at the centre and diameter 6 has 18:
`0-1 0-12 0-15 1-2 1-5 1-8 1-10 1-11 2-3 2-4 5-6 5-7 8-9 12-13 13-14 15-16 16-17`.

## Section 5: the proof, with repairs

**5.1.** A leaf has no children, so "all its children are leaves" is true of it with nothing to check. Condition 1 must begin "*non-leaf* nodes whose children are all leaves". The proof already uses it that way.

**5.2, repair in full.** There are (m − 1)/2 even places and (m + 1)/2 odd ones. Since E ≡ k(p) mod 2, both (E ± k(p))/2 are whole numbers.

* *Even places.* E + k(p) is even and at most m, because E ≤ m − 1. As m is odd, it is at most m − 1.
* *Odd places.* (E − k(p))/2 ≥ 0, because k(p) = 1 makes E odd and so at least 1. It is at most (m − 1)/2.

The nodes with an odd count fill the remaining places.

**5.3.** Forward minus back is k + 1. The number of back steps (c − k − 1)/2 is at least 0, since c ≥ 1 if k = 0 and c ≥ 2 if k = 1. All forward steps come first, so the finger never goes below its start.

**5.4.**

* The nodes with a non-leaf child come first in the list, by condition 1: every non-leaf node at depth h − 1 has only leaf children, and no node with only leaf children is higher up. So the step "the group has odd size" is only used where it holds.
* A child at an odd place stands opposite p. A child at an even place stands on p's own side, and its skipped leaf goes opposite *it*, which is again opposite p.
* The stack opposite p therefore gets (m + 1)/2 + (E + k(p))/2 = (c + k(p) + 1)/2 children, which is the number of forward steps.
* p's own stack gets (m − 1)/2 + (E − k(p))/2 = (c − k(p) − 1)/2, which is the number of back steps.

**5.5, repair in full.** Fix the wanted contents of both stacks: t₀, t₂, … on L and t₁, t₃, … on H, with one leaf child of tᵢ's parent between tᵢ₋₁ and tᵢ₊₁ on the stack opposite tᵢ whenever k(tᵢ) = 1. For the last tᵢ, that leaf just goes on top. The leaves of the leaf-only nodes come above all of this, in any order.

* *The wanted order can be filled parent by parent.* On each stack, the items that are children of t₀ come first, then those of t₁, and so on. This is true of the tᵢ by the way they are listed. A skipped leaf of tᵢ has the same parent as tᵢ and comes just before tᵢ₊₁, whose parent is the same or later. It comes just after tᵢ₋₁, whose parent is the same or earlier.
* *Induction on i.* Suppose that at the start of turn i the stacks agree with the plan as far as they are filled, one finger is on tᵢ, and the other is on tᵢ₋₁ (for i = 0: at −1).
  * By 5.4, node tᵢ hands each stack exactly its own items, in order. If tᵢ is a leaf-only node, it puts leaves on top.
  * The finger on tᵢ does not move. The other rises k(tᵢ) + 1 places, over the skipped leaf if there is one, to the place planned for tᵢ₊₁.
  * A finger is never above its top (2.5), so that place is filled. By the plan it holds tᵢ₊₁, if that exists.
* After the last turn every node has been placed, so all m brackets are used and the build is closed at each step. By 2.3 every stage closes up to a graceful line. ∎

**5.9.** On the 5-node tree `0-1 0-2 0-3 1-4` the recipe itself moves the finger over node 1, which has one child and has not been served, and then comes back to it. Section 6 of the write-up also says that hubs are passed and revisited. The remark is a heuristic about where a finger ends up after a turn; it should say so.

**Conditions are sufficient, not necessary.** Take the trees that miss exactly one condition, n ≤ 14.

| Missing | Built by the machine from v | Not built | Smallest not built |
|---|---|---|---|
| (1) depth | 143 | 90 | 10 nodes: `0-1 0-6 0-8 1-2 2-3 3-4 4-5 6-7 8-9` |
| (2) m odd | 70 | 0 | none |
| (2) one odd child | 0 | 0 | no such tree this small |
| (3) leaf count | 790 | 1 | 14 nodes: `0-1 0-6 0-10 1-2 1-5 2-3 3-4 6-7 7-8 8-9 10-11 11-12 12-13` |
| (4) c(v) odd | 8 | 0 | none |

So (1) is the condition that really matters at small sizes. The parity conditions belong to this recipe rather than to the machine.

## Own code

[`work_closed_A/classA.cpp`](work_closed_A/classA.cpp) was written from the text and shares no code with `src/closed`. I did open `plan.py` before writing it.

| Check | Result |
|---|---|
| Every rooted tree on 3 to 22 nodes (97,055,181 at 22), membership tested straight from the wording, recipe run on each member | all 1,064 members built. Closed at each step, right parents, every stage graceful with the hole out |
| Random members, h = 2, 3, 4, 5, 7, 10, 14 | 47,630 built and checked, up to 60,899 nodes |
| Every machine walk to 14 nodes, compared with all rooted trees | every member is reached. Free trees with no such build: none to 9 nodes, then 1, 0, 6 at n = 10, 11, 12, as in the first row of the table in section 3 |
| [`example.py`](work_closed_A/example.py): the 20-node example | correct tree, closed at each step, always on x or y |

The run to 22 nodes takes about 95 s and the rest under a minute.

## Known results

No outside source was opened. Lines marked *memory* need checking.

**The machine is the transfer method.** *Argument.* At a separated stage with r ≥ 1, hang every unused label p..P on x. The lengths are p − x = q up to P − x = Q, exactly the unused ones. Hanging them all on y gives y − P = q up to y − p = Q, again exactly the unused ones. So if both nodes are there, both results are graceful labellings of whole trees, and passing from one to the other moves a block of consecutive leaves p..P from x to y with **p + P = x + y**. That is the sum condition for a transfer of Hrnčiar and Haviar 2001 (*memory* for the exact form; [`LITERATURE.md`](../../../LITERATURE.md) also records "transfers move leaves with labels fixed under a sum condition"). Each machine step leaves one leaf behind and shifts the pair (x, y) by one. An x,y-only build is therefore a chain of such transfers starting from the star at 0. `stagesA.cpp` checks both labellings at every separated stage to m = 9. The turn order t₀, t₁, t₂, … with labels 0, m, 1, m − 1, … when nothing is skipped is the usual transfer order (*memory*). What the machine adds is the view that every stage is a graceful line and that m plays no part.

| Known result | Relation to the class |
|---|---|
| Caterpillars (Rosa) | overlap in the brooms only |
| Symmetrical trees (Bermond and Sotteau; *memory*: all nodes of one level have the same number of children) | overlap when every count is odd. Neither contains the other: 1, 1 and 3 leaves on the three children of v is in the class and not symmetrical |
| Trees with an even or quasi-even degree sequence (Balbuena, García-Vázquez, Marcote, Valenzuela, Appl. Math. Lett. 20 (2007); *memory*, by transfers) | As I recall it: all leaves on the last level and every node except the root and the leaves of even degree; "quasi-even" drops the parity condition on the last-but-one level. Even degree means an odd number of children, so this **covers the whole "simplest case" with v at the centre**, and stems are free. It does not cover members with higher leaves, since there the leaves are not all on the last level |
| Diameter ≤ 5 (Hrnčiar and Haviar) | covers the gracefulness of every member with h ≤ 2 |
| Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), a class of diameter-6 trees | *memory*: also reorders children by parity at inner nodes and uses transfers. This is the closest candidate for h = 3 with higher leaves, and it should be compared before any claim |
| Koh, Rogers and Tan | *memory*: they join copies of graceful trees. The branches here can all differ, so I see no way to get the class from them |
| Van Bussel 2004, Lemma 11 | section 1 quotes only the labels x and y from it. That gives the single step (put a leaf on x or y and stay closed), not the class. The lemma itself is not quoted, so I cannot say more |
| Every tree on at most 35 nodes (Fang, in [`LITERATURE.md`](../../../LITERATURE.md)) | small members are graceful anyway; the theorem matters as a statement for all sizes |

**Bottom line on novelty.** The gracefulness of the bottom-only members appears to be **Classical**, subject to opening the 2007 paper. For members with leaves above the bottom level and h ≥ 3, I know of no covering theorem, but the method is the standard one and Superdock's paper has to be read first.

## Changes I would ask for in the write-up

1. Condition 1: "non-leaf nodes whose children are all leaves". Leaves of (3): "depth 1 to h − 1".
2. Put 5.2 and 5.5 above into the argument.
3. Say that the machine is a chain of transfers, and cite Hrnčiar and Haviar. Cite the even-degree-sequence paper at "the simplest case" once it has been opened.
4. "Every diameter": add that v is the centre (diameter 2h) unless v is the end of a bare stem.
5. Mark the closing remark on even counts as a heuristic.
