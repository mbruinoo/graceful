# 0 on a named node: two big piles (2 January 2027 UTC)

**Found: with two big piles of leaves and any fixed rest, a node v near one pile carries 0 whenever that pile lies between v and the other one, and in two more families of positions (Theorem P).** One branch more at the middle of D(a,b) is enough, because it pays for two lengths at once. Some positions are left (§1); in small trees an exact scan of all positions finds no exception but D(a,b) itself.

**Status.** A complete argument by one author, not refereed. Many piles (item 2 of the brief) and linear size for one pile (item 3) were **not reached**.

![D(4,5), where v can not carry 0, and the same tree with one leaf more at v, where it can, with its linear diagram](../figures/zero_many_piles.png)

*In the picture*, left: v is the middle of D(4,5); 4 + 5 + 2 = 11 is prime, so v can not carry 0 ([divisor rule, README §15](../README.md)). Right: with the leaf c at v it does. The green edge gives length 10, and c takes the number 10, which, seen from q, is the number 2: exactly the two things that were missing (§2).

## 1. Statement

T is a fixed tree R with a further leaves at a node p and b further leaves at a node q (the two *piles*). v is a node of R, not p or q, with at least two neighbours. Let z be the node where the ways from v to p and to q part. A *branch* of a node is a piece hanging at it that contains none of v, p, q.

> **Theorem P.** *Let v be at most 3 edges from q. In each of these cases there is n₀, depending on R only, so that T has a graceful labelling with v on 0 for all a, b ≥ n₀:*
>
> 1. *z = q: the pile q lies between v and the other pile.*
> 2. *z ≠ q, z is an odd number of edges from q and at least 3 from p, and the neighbour of z on the way to p has an even number of branches.*
> 3. *z ≠ q, z is an odd number of edges from q and next to p, and z has a branch whose first node c satisfies: the branches of z without this one, and the branches of c, are together even in number.*

There is no other condition on R, and none on N. The names p and q may be exchanged.

*Smallest case of 3:* D(a,b) with one leaf more at its middle. Here the labelling is written out for all a + b ≥ 4, b ≥ 2. Let N = a+b+3, and y = 1 for N odd, y = 2 for N even. Put v = 0, q = N, p = y, c = N−y. To q go the numbers below y, the number 2y, and then pairs {x, N+y−x}; the other pairs go to p; the midpoint (N+y)/2 goes to the one with an odd number left.

**Not covered** (v at most 3 from q):

* z is no pile, and both piles are at most 2 edges from it, outside case 3. This contains D(a,b), where the statement **fails** for infinitely many a, b.
* z is no pile and an even number of edges from both piles.
* Case 2 or 3 with the wrong parity of branches. Here the recipe still works when its y (§4) is even.

**Observation** (exact, [`two_piles.cpp`](../src/glue/many_piles/two_piles.cpp)): for every R and v, in all positions, v carries 0 for all a, b ≥ 3, D(a,b) excepted: R with 4 to 6 nodes and N = 20..50; 7 nodes and N = 24..27; 8 nodes and N = 24, 25.

**Longer ways from v to q.** The bound 3 is used once (§5). It can be replaced by: at most one node of the way, other than q and at even distance from q, is *awkward* (§5), and R is not a *bare middle* (§4). Without any condition, for ways of 4 to 14 edges, the program labelled 99 of 100 random trees; for the other one it gave up after 60 values of P.

## 2. Why one change of D(a,b) is enough

Count from q: q = 0 and p = P, P even. A leaf with number x has length x at q and P−x at p. So a pair {x, P−x} of numbers, both at q or both at p, uses the lengths {x, P−x}. Hence:

> **(∗)** *Only the class of a number matters: x and P−x are one class, and so are x and x+P. If the rest of the tree uses, class by class, as many lengths as numbers, the leaves can be filled in for every a and b that are large enough.*

In D(a,b) the middle has number P+y. Its two lengths are P+y and y. The number P+y pays for the length P+y. So **the length y, and the length P (which no leaf can have), are not paid**. That is the obstruction, and it is why D(a,b) needs an accident of divisors.

A leaf c at the middle with number y has length P. It supplies the number y and the length P: both debts are paid, for every P. A branch elsewhere near the middle can do the same.

## 3. Words

| handle | meaning | example |
|---|---|---|
| *class* of x | x up to sign and up to multiples of P | P−3, 3 and P+3 are one class |
| *ends* | the numbers ≤ 0 and > M (below); they give the lengths above M | q = 0, next node of the way M+1, next −1 |
| *inside* | the numbers 1..M, all but those of the ends | |
| *paid back* | an edge of length P+t, whose length is not a number in use: a leaf of p gets the number P+t. Its length is t, so the edge counts as class t | |
| *first kind*, *second kind* | second kind: a node whose branches, after grouping, leave exactly one, a single first-kind branch with nothing left over itself; first kind: all others | a leaf is first kind; a node with one leaf is second kind |
| *left over* | the branches of a node that §4 does not put into groups with a free parameter | |
| *awkward* | a node where one or two second-kind branches are left over | a node whose one branch is a path of 2 nodes |
| *arm* | the way from z to p, without z | |
| *bare middle* | z = q, p is 2 edges from q, and the node between has no branch | |

## 4. The labelling

**Numbers of the ends.** Walk from q to v and give 0, M+1, −1, M+2, …: the distances are M+1, M+2, …, N, each once. In the same walk a node of the way may put one branch of its own on the opposite end, just before the next node of the way. v comes last but for such a branch: that branch goes outside on the other end, so v has the largest or smallest number. Reflecting x → N−x if needed, v is on 0. M is fixed by N and the number of nodes at the ends. P = p is even, no multiple of 3 or 5, and M−P lies between C/2 and C, with C a large constant (from R). The way uses no class: its numbers are ends and its lengths are above M.

**Groups with a free parameter.** Let a node have class g. The following sets of new nodes below it use as many lengths as numbers in each class. Here x, y are free; "1" is a child of the first kind, "2" a child of the second kind followed by its left-over child, which by definition has nothing left over itself.

| below g | numbers |
|---|---|
| 1, 1 | x ; g−x |
| 2, 1 | (2x, x) ; g−2x |
| 2, 2, 2 | (2x, x) ; (y, y−2x) ; (g−y, g−2x) |
| 1, with a 2 left over at it | x, (g−x, g−2x) |
| 1, with 2, 2 left over at it | 2x, then (x, 2x−g) and (x−g, −x−g) |

Every row is checked by subtraction; for example row 2: the lengths are g−2x, x, 2x. Group the branches of a node: first, if the number of 1s is odd and there is a 2, one group (2,1); then the 2s by threes and the 1s by twos. What remains is nothing, one 1 (only if the 1s are odd in number and there is no 2), one 2, or two 2s. If what remains is one 1 that has itself something left over, one of the last two rows applies. So left over are only:

| left over at g | numbers | condition |
|---|---|---|
| 1 | g/2 | g even |
| 2 | (g/3, 2g/3) | P no multiple of 3 |
| 2, 2 | (3g/5, 2g/5) ; (g/5, 4g/5) | P no multiple of 5 |

Fractions are taken mod P. No new node needs the first row: a node where a 1 is left over is of the second kind, and its left-over child was numbered with it. So inside, every branch can be numbered whatever g is. **The parity of g matters only at the start.** (A child of p or q may have any free number, as its own number pays its edge; take it even.)

**The start.** It must use the class of P once as a length and pay all else.

* *Case 1, p next to q.* The edge pq has length P.
* *Case 1, p at distance 2.* If the node s between has a branch, let e be its first node: s = P+c, e = c, c even and free. Lengths P+c, c, P. The other branches of s, and those of e, all see the class c: treat them as the branches of one node.
* *Case 1, bare middle.* v is no leaf, so it has a branch; let f be its first node and g the class of v. Put f = g: length P. The branches of f and the others of v are treated as those of one node. If nothing or 2s are left over: s = −g, with the two lengths P−g and g; 2s as in the table. If a 1, h, is left over: h = 2g and s = −2g. So two numbers of one class meet two lengths of one class, in reality r and P−r both times.
* *Case 1, p at distance ≥ 3.* The arm is s₁, s₂, …: s₁ = P+y, s₂ = y, y even and free. Lengths P+y and P. The next edge must have length of class y.
* *Case 2.* z is a high end, z = P+y, with y given by M and P. Put s₁ = y: length P. The next edge must have length of class y. If a 1 is left over at z it goes to the opposite end; 2s left over at z are treated with the branches of s₁. As these are even in number, no single 1 is left over.
* *Case 3.* z = P+y again; the edge zp has length y; c = y gives length P. The other branches of z and those of c are treated together; being even in number, no single 1 is left over.

**Along the arm.** If the last arm node has class h, the next edge must have class h. The next node gets 2h if nothing is left over at it. Otherwise it gets a free t, and one left-over child gets t−h (followed, if it is a 2, by (t−h)/2, with t ≡ h mod 2): the lengths are t−h, h, (t−h)/2. Another 2 at it gets thirds of t. The next edge must now have class t. The last edge, to p = P, has the class of the last arm node, as it should.

**The other nodes of the way.** At an end number a single left-over 1 goes to the opposite end; it is of the first kind with nothing left over, so it makes no new trouble. 2s get thirds or fifths.

**The leaves.** Lengths P+t of edges between an end, or s₁ = P+y (or P+c), and a node inside are paid back. The numbers in (P, M] not in use go to q. Of each class at most one number and one length are then missing singly: that leaf goes to q or p as fits. What remains is pairs {x, P−x} and P/2, which goes to the pile with an odd number left. ∎ (but for §5)

## 5. There is always a choice

All numbers must be different, and all lengths; 0 and P/2 must not be hit.

*Fixed numbers.* As y = G−P with G = M+1+(a constant), every number given without a parameter has the class of αG+β, where α, β are rational numbers from a finite list that depends on R only, with denominators dividing 15, times powers of 2 in the numerators. Cases 1 with c or y free have that free number in the place of G. Two classes agree only if P divides 15·((α∓α')G+(β∓β')). If the bracket is not 0, this number is at most a constant times N, so its quotient by P takes a bounded number of values, and only boundedly many P are excluded. C is chosen so that more than that many P are available. So it is enough that **the forms αG+β are different up to sign**:

* the ends at the high side have different β and the same α; their thirds, or fifths, differ;
* along the arm the values are y·2^k until the first free t, and the fractions of y occur only once, as z and s₁ were treated as one node;
* in the bare middle only g, −g or 2g, −2g and one set of fractions of g occur;
* at the low side the forms are constants. An awkward node with number −i gives thirds or fifths of i. **For i and 2i these meet. With v at most 3 from q there is only i = 1.** (This is the only use of the bound 3.)

*Free parameters.* Each new number, and each new length, is an affine form in the newest parameter or is fixed by it; in every row of the table the forms are different from each other, from g and from 0, up to sign. So each parameter excludes a bounded number of values, out of more than P/5.

*Paid back.* A number P+t used for this is ≤ M, as t is less than y+(a constant) − (the number inside), and only boundedly many P put a fixed number inside below a constant. Different lengths give different numbers.

*The piles.* At most C+(a constant) leaves of each pile are forced. So a, b ≥ n₀ is enough.

## 6. What was checked

[`src/glue/many_piles/run.sh`](../src/glue/many_piles/run.sh), 6 min 40 s, all pass:

* [`gadgets.py`](../src/glue/many_piles/gadgets.py): the five rows with a free parameter, as linear forms. They were found by this program; the check by hand is one line each. No step of the argument is machine-only.
* [`build.py`](../src/glue/many_piles/build.py): the tree is drawn at random first, with any branches, then labelled by §4, then tested from its edges alone. 1000 trees in the three cases, 4 to 90 nodes outside the piles, N from 22018 to 677085: all labelled with v on 0; at most 9 values of P were tried. Every row of both tables occurs at least 140 times.
* [`leaf.py`](../src/glue/many_piles/leaf.py): the formula for D(a,b) with a leaf at its middle: also tried for all a < 40, 2 ≤ b < 40 with a + b ≥ 4, no failure.
* `two_piles.cpp`: the Observation of §1. For R = the path p, v, q it finds missing sizes for 6 of the 8 values N = 20..27, as the divisor rule allows.

## 7. What is open, and where I would go on

* **Close positions.** For z−s₁−s₂−p with one leaf at s₁ and one at s₂ and y odd, there is no solution of the kind used here (searched completely: every one has a half of y). A new idea is needed, such as using a branch of v, as in the bare middle.
* **Size.** n₀ grows with R; along a long arm the numbers y·2^k make it at least quadratic as argued. Linear size would need the paths of Folz ([Theorem F, §2](proofs/few_nonleaves_number_B.md)).
* **Many piles.** Not started. The table of groups works at any node and any number, so it may serve there for the nodes put back at the end.

**Credit.** The reflection of pairs at P/2 and the payment by a leaf of length t at number P+t are Folz's, as in [Theorem F, §3](proofs/few_nonleaves_number_B.md); so are "pair", "half" and "path of three". The divisor rule is in README §15; Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), has a rule for two stars.

## 8. Guess against result

**Guess, written before any work** (known at that moment: the brief, the divisor rule for D(a,b), my own pages on the two other cases; no other page on few non-leaves opened):
(1) D(a,b) plus one change: for large a and b a labelling with v on 0 always exists, because one more edge or node gives one free shift, as the spare did in Theorem N. I expect small exceptions only. 75%.
(2) Many piles: Theorem F's start moves to v, with v next to the two largest piles as the worst place. 65%.
(3) Linear size for one pile: 50%, and I expect not to get to it.

**Result.** (1) Right where proved here, but the reason is different: not a free shift, but one branch that pays two debts. (2) and (3) not reached.
