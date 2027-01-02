# Three or more giant piles: every node that is no leaf can carry 0 (repair of Theorem T, 2 January 2027 UTC)

A *pile* is the set of leaves at one node. Some piles are set aside as *giant*; the *rest* is the tree without them (smaller piles stay in it), and r is its number of nodes.

## 1. Answer first

> **Theorem T′** (complete argument, one author, no referee). *For every k ≥ 3 there is H(k): if k piles of a tree have at least H(k)·r leaves each, then every node that is no leaf can carry 0 in a graceful labelling.* No exception; no condition on the shape or on the sizes mod 2.

* **The list is three rows long** (§4), where the [older page](zero_giant_piles.md) had five tables. Every number is given; nothing is "small" without saying how small.
* **The size is linear for every k,** also for four and more piles (§7). [Referee A](../tools/meet/referee/theoremT_A.md) counted 2g leaves of p for each stretch. Taken in chains c, c+g, c+2g, …, a used class breaks only its own chain and costs 2 leaves, not 2g.
* **The parity is argued anew** (§6). The family the referee found unlabelled is now in row 2.
* **For the whole question:** with [Theorem MP](proofs/theoremG_B.md), which needs size linear in the rest, only trees with **one or two giant piles** are left among trees with few non-leaves. (MP's k₀ is finite, so take the largest H(k) for 3 ≤ k ≤ k₀.)

**Observation.** A [program](../src/glue/three_piles/build.py) that carries out the list and never tries again after a failure labels all 2,218 small cases and all 820 random trees of the last runs: see §8 for the counts and for what "never again" means exactly.

![A tree with three piles of four leaves, numbered by the list: q on 0, p on 13, u on 1. Beside it its linear diagram, below it the numbers joined to the lengths](../figures/zero_three_piles.png)

*Method and credit.* Numbers mod P with pairs x, P−x at two piles, halves and paths of three: F. Folz, in the form of [Theorem F](proofs/few_nonleaves_number_B.md) and [Theorem P](zero_many_piles.md). Free shift: [our middle repair](zero_middle_repair.md). The three rows grew from a lead in referee A's report. That only D(a,b) has nodes that cannot carry 0 is Van Bussel's conjecture (2004).
*Prior work.* No paper was opened for this page; the nearest on our pages is Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), §5.2. *Not used:* the [one-pile lemma](proofs/theoremOP_B.md).

## 2. Words

| handle | meaning | example |
|---|---|---|
| q, p, u | three giant piles ("pile" means giant pile from here on): q on 0, p on P, u on 1 (once on P+1) | picture: 0, 13, 1 |
| M, T | 1..M are the numbers, and the lengths, that the ends leave over; T = M−P | 16, 3 |
| class of x | x up to sign and up to multiples of P; the classes are 0..P/2 | 3, P−3, P+3 |
| Q | the way from v, the node that gets 0, to q, a nearest pile | |
| ends | the nodes of Q take numbers from the two ends in turn: q is 0, then M+1, −1, M+2, −2, … back to v. *Lows* are 0, −1, …; *tops* are M+1, M+2, …. Moving all up, or turning over, puts v on 0 | q 0, x M+1, v −1 |
| W | the nodes of even degree in the whole tree | |
| step | a leaf of u with number x has length x−1 | 7 → 6 |
| owed | the class of a length that is missing and that the next edge has to make | |
| stop | a pile, or a node where the ways to two piles part | |
| left over | a child that stays alone when the children are put in groups | |
| triple | three nodes of a way with x, x−h, 2x−h | h = 2: x, x−2, 2x−2 |
| move by one | one free node gets one more than the rule says | |

## 3. The tools

**Leaves.** A leaf with number x has length x at q, |P−x| at p, x−1 at u. So p changes x into P−x without leaving the class. A leaf c → c−1 of u moves one unit down a class, and P−c → P−c−1 moves one unit up. *Each class lets one unit through; two debts on overlapping classes block each other.*

**Length P** can be made by a leaf of u only, from the number P+1. So some edge of the rest must be longer than P: its number is then spare and walks down to P. Or p hangs directly at a low −j: that edge has length P+j, and P+j walks down j steps.

**Groups** ([Theorem P, §4](zero_many_piles.md)). Children at a number g go in groups, x and g−x and so on mod P. They cost nothing. A left-over child gets half of g (mod P), at a number g that is not small. At a small g it stands free on some x; then its length x−g costs |g| steps. At the nodes of Q two left-over children are taken together, x at g and g−x at g′: |g−g′| steps.

**Owed class h, next node y** (away from p or from u):

| y | number |
|---|---|
| three inner nodes in a row, no stop among them | a triple: lengths x−h, h, x. No steps |
| one node | 2h, or **2h−1** (one step). After h = 1, 2: 2h or 2h+1. (If h stands for a number just below P, read all this turned over) |
| one node with a left-over child, h not small | 2h−1, as half of 2h would be h again. If the number must be even: 2h−2, and the child gets h−4, not h−1, which would block the steps from h to h−2. For P even: 2h, with half (2h+P)/2 |
| a stop, h not small | a fresh small number g, four times the largest small one, or g+1. Costs g steps, next to h |
| the stop next to u | 2 or 3, unless u lies on the way to p |

*Where the way to u leaves from a stop a on the way to p,* the length a is needed twice. Then the way to p goes on with 2a−1 (or a triple made with h = a−1), and the way to u ends with a+h, whose length is a.

*Room.* Halves and thirds that left-over children need are reserved when the number of their parent is given. All x are the least that fit above fixed fractions of P. So all numbers of triples lie in a bounded number of clusters, each O(r) wide. The last triple before a stop starts from another fraction, one for which the steps at that stop meet no cluster. There are at most 2k stops, so this is possible with P ≥ C(k)·r.

## 4. The roles: three rows

Sizes: l = a constant (depending on k) times r, c = 3l, T between 12l and 12l+30 with P = M−T prime to 3 and 5 and of the parity wanted. Small numbers other than these start at 4(T+r).

| row | when | numbers |
|---|---|---|
| **1** | a pile hangs directly at q (or at another low, §6 item 4) | it is **p**. Nothing else is needed; u on 1 |
| **2** | else, some pile hangs beyond a top s | it is **u**. The first node e of its way gets **l** (or l+1); the edge s–e has length s−l > P |
| **3** | else, all ways leave from lows | any pile is **u** if its way does not go through p before its second node. First node **x = P+c**, second node **e = l**; the edge x–e has length P+c−l > P |

The numbers c and l may be one larger. If e is u itself, e has 1. If e is next to u and u is not on the way to p, e has 2 or 3.

**These rows always fit.** A pile next to a node of Q hangs at q, or at the innermost top s = M+1; otherwise it would be nearer to v than q is. *Row 2:* if e = u then s = M+1 and the length is M, which is free. If e = p, exchange the names p and u; then e = u. *Row 3:* x is no pile. If the second node is p, exchange the names.

**The way to p** starts at a node with small number (or class) a:

| start | p next to it | else, first node |
|---|---|---|
| a low −j (then l is still unpaid) | row 1 | P−j−l or one less |
| a top, x, or e | length T+j, c, or P−l: a debt between this class and l, paid in steps (none for e; with u on P+1 a debt down to class 0) | a+l or one more; at e 2l, or 2l−1 if the way to u leaves here too |

After that "owed". **The way to u,** if it is not placed yet, is numbered from u outwards: 1, then "owed" with h = 1. **Further piles** get fresh small numbers, and their ways are numbered from the pile outwards in the same way.

*Example: row 3, p next to x, u next to e* (the picture: P = 13, x = 16, e = 2). Lengths P+3, 3, P+1, 1; numbers P+3, 2, 1, P. Spare: numbers P+1, P+2 and 3; missing numbers for P, P+2 and 2. P+1 → P and 3 → 2 at u, P+2 at q.

*Example: row 2, p from q over one node, u next to e.* s = M+1, e = 2, first node P−2. Lengths s−2, P−2, 2, and 1 from e to u. Classes 1 and 2: the numbers 1, 2, P−2 and the lengths 1, 2, P−2. Number s−2 is spare and walks down to P.

## 5. Branches

What is no end and lies on no way is a branch. Branches are numbered after the ways, from the top down, in groups. Each free number has O(r) forbidden values; P is prime to 3 and 5, so thirds and fifths exist.

Zones of steps: at most |Q| together for the left-over children at the ends; at most one zone at each small number elsewhere. There are O(k) small numbers, each O_k(r). **So used classes and steps together are at most B = O_k(r).**

## 6. Parity

**The leaves can be dealt out exactly if, and only if, the numbers of W have an even sum S.** Only if: the lengths have sum N(N+1)/2, and each number counts as often as its degree. If: §7.

Let P be odd and S odd. One of the following gives S even.

1. **Some node w of W lies off Q and is not p or u.** Take a lowest one. If it is a single node of the "owed" table, or x, e or a stop, take the other one of its two numbers. If it is in a triple or in a branch, *move it by one*. Each edge at w and w itself then miss by one class: a bounded number of steps. (In a triple x gets +1, x−h gets −1, 2x−h gets +1. After h = 1 the first gets +3, as +1 would repeat a length.) All others of W keep their parity: each has two numbers, or can be moved too. Nothing below w is in W.
   *Row 1 is used whenever a pile hangs at q. So the one place with a forced number, item 3 below, does not occur here.*
2. **Else p is in W.** Take P even. Only p changes parity. No other node needs P odd: every node off Q other than p, u has odd degree, so an even number of children, and nothing is left over below Q. Ways: the rule starts with even h (after 1 comes 2), so triples with even x work.
3. **Else u is in W, p is not.** Exchange p and u and take P even as in 2.
   * *If p hung at q,* it is u now and also hangs at q. Then u is on **P+1**: length P is a leaf 1 → P, and the way to p starts P−1, P−2. These two are forced, but no inner node is in W here.
   * *If the new u lies beyond the new p:* at a low, p hangs at q and is in row 1. In row 3 the first node x is off Q, so of odd degree, and has another child for e. At the top s = M+1, take another child of s as e. If there is none, give q's role to the pile p at s, which is equally near to v. The old q now hangs at s. If the old q is in W, it becomes p, item 2. If not, W lies on the new Q, item 4.
4. **Else W lies on Q = x₀…x_m,** x₀ = v, x_m = q. By the [free-shift lemma](zero_middle_repair.md) there is k such that x_(k−1) has a neighbour n off Q and the number of nodes of W among x_k, x_(k+2), … is odd.
   * *n is no pile:* n takes the number of x_k, and x_k, x_(k+2), … move by one. S is even. Now read §4 again with n as one more end. A pile can hang at n only if k ≥ m−1. For k = m, n is a low: row 1. For k = m−1, n is a top, but not the innermost one: take the pile at n as p and the other pile as u. If the other pile also hangs at n, or lies beyond p: let p take q's role instead, without a shift; it is equally near to v. Then x_(m−1) is off the new Q and is in W, as it is the only node counted for k = m−1: item 1.
   * *n is a pile:* then k = m and q is in W. Give q's role to n; it is not in W. The old q hangs at the innermost top and becomes u (row 2, e = u). Its number changes from 0 to 1, and no other number of W changes: S is even. ∎

## 7. Exact sizes, linear for every k

q holds all leaves that are not needed elsewhere. Call a class c *clean* if the numbers and lengths c, P−c are free and at q. All but B classes are clean.

**A pile y at small g.** Look at the classes c, c+g, c+2g, … below P/2. For two clean neighbours y takes **c+g → c and P−c → P−c−g**. A run of j clean classes in such a chain gives y 2(j−1) leaves. At its ends p takes two leaves: P−(top) → top, and bottom → P−(bottom).
A used class breaks **one** chain. So there are at most g+B runs, however the used classes lie. *The cost is 2(g+B) leaves of p for the pile y, and g+B classes.* (The [older page](zero_giant_piles.md#6-exact-sizes) worked stretch by stretch and paid 2g for each.)

At u = P+1: P−c → c+1 and c+1 → P−c, at no cost.

* The piles y other than p, q work in separate ranges of classes, one below the other. Needed: half their leaves plus (k−2)(G+B) classes, where G = O_k(r) is the largest small number. Present: P/2 ≥ (all leaves − T)/2. So it is enough that the piles at p and q together have more than T+2(k−2)(G+B) leaves.
* p needs at least 2(k−2)(G+B) leaves and the steps, O_k(r).
* *One leaf more.* A further pile of odd size first gives one leaf to the rest. For u with P odd, the two middle numbers: (P+1)/2 → (P−1)/2 at u and (P−1)/2 → (P+1)/2 at p.
* p takes pairs c, P−c, and P/2 if P is even. q has the remainder. Its number is right by the count; that of p by S even. ∎

Everything is O_k(r), so H(k) exists. The small numbers grow by a factor 4 at most 2k times, so H(k) is exponential in k. Theorem MP needs only that it is finite.

## 8. Checks

`build.py` takes the roles in a fixed order, the least free number each time, computes **one** matching and **one** dealing, and tests the labelling from the edges. If a matching or a dealing fails, it reports a failure.

**What it does try more than once:** numberings of the rest before any matching, until S is even (§6), and those where no number has the wanted parity. It counts them. It tries P even first, then single nodes, then "move by one", then other roles; so it shows that an even sum is found, not that it is found by the item §6 names.

| command (in [`run.sh`](../src/glue/three_piles/run.sh)) | cases | not labelled |
|---|---|---|
| `all 3 3`, `all 4 3`, `all 5 3`, `all 6 3`: every rest of 3 to 6 nodes, every place of three piles and of v, every parity of the sizes | 14 + 80 + 374 + 1,556 | 0 |
| `all 4 4`: rests of 4 nodes, four piles | 52 | 0 |
| `all 5 4 0 0 3`: rests of 5 nodes, four piles, every third case | 142 of 427 | 0 |
| `200 1`, `200 2`: random rests of 6 to 24 nodes, 3 to 5 piles | 400 | 0 |
| `linear 80 1`, `linear 80 2`: random rests of 40, 80, 160 nodes, 3 or 4 piles | 160 | 0 |
| `200 3`, `linear 60 3`: **the same with a seed first used after the last change** | 260 | 0 |

*Read with care.* Seeds 1 and 2 were used while the list was repaired, so only seed 3 is an independent test. The other 285 cases of `all 5 4` were labelled by a version a few changes older and were not run again. Every rest of 5 nodes with five piles was not finished (too slow); five piles occur in the random runs only. Trees with more than 5 or 6 million nodes were passed over, 143 in all in these random runs. In each exhaustive case one size was taken for each parity.

*Linear size.* The most forced leaves at p or u, divided by r: at most 379 for r = 6 with three piles; at most 1,181 in all runs (four and five piles, small rests); at most 527 for r = 40 to 160. It does not grow with r in these runs.

*Repeats.* 791 of the 1,556 cases with r = 6 are labelled by the first numbering; about half is to be expected, as half of all sums are odd. The longest search for an even sum took 19 numberings. Four times, all at large rests, the rule found no free number although no parity was asked for, and the next roles were taken: the constants in *Room* are not worked out in the program.

*What the program found wrong while the list was written* (each is now a rule above): 2h with a left-over child; 2h+1 after h = 1 with u on P+1; the length a used twice at a stop; u directly at a top that is not innermost; a triple whose last number is small; steps at a stop crossing an earlier number, also when one more doubling follows; 2h−2 with the child on h−1; a later number on the half that an earlier left-over child needs; +1 in a triple after h = 1. Several of these showed only at rests of 24 to 160 nodes.

## 9. The old page, item by item

| referee's item | now |
|---|---|
| 1. §5 point 3, one family unlabelled | **Mended:** the near pile beyond the top is u (row 2) |
| 2. "2h or 2h−1 or 2h+1" | **Mended:** 2h−1; 2h+1 only after h = 1, 2; a triple after e is made with h−1 where the length is needed |
| 3. "s low, more": P+11l > M | **Gone:** the row is not needed |
| 4. §5 point 4, ways read again after the shift | **Done** in §6, item 4 |
| 5. further piles more than double | **Done:** factor 4, above T |
| 6. size for k ≥ 4 only H·r² | **Mended:** chains, §7. Linear |
| P prime to 3, 5; which i in "small i"; P even has no halves | **Done:** §4; "small i" is gone; §6, item 2 |
| §§3, 4, 5, 6 of the old page | replaced by this page. §§7, 8 (two piles, one pile) are not touched |

**What stands on an argument only:** that there is always room and the steps never overlap (§3, *Room*), and that one of the four items of §6 always works. A referee should press there first, then on "These rows always fit".

## 10. Guess and result

Written before the work (09:10 UTC), against what came:

* *"One rule for every position with a pile beyond a top; a short table for the rest."* Better: three rows in all.
* *"A program without a second try will find rows that fail on rests of 5 or 6 nodes, each with a mend."* Yes, but most showed only at 7 to 24 nodes, and some only at 40 to 160.
* *"Linear size for four or more piles: I expect to fail."* Wrong: the chains were in the program before they were seen in the text.

**Lead (own fifth).** The chains of §7 cost 2 leaves per used class. The same count should apply wherever an earlier page pays per stretch, for example for two piles with q on 0 and p on a number other than 1. Not tried.
