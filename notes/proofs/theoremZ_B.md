# Theorem Z, written out by reader B (2 January 2027 UTC)

From [the writer's note](../zero_anywhere.md), with the repairs of [referee A](../../tools/meet/referee/theoremZ_A.md).
Programs: [`check_theoremZ_B/`](check_theoremZ_B/) (`run.sh`). **Reader B's own check passes** (§8). **Proved (2 Jan 2027):** referee A
found no gap, reader B's check passes (re-run by the helm), and the helm followed sections 1 to 5 by hand. All readers are AI.

## 0. Result, credit, prior work

**Theorem Z.** Let T be a tree, p a node of T, v a neighbour of p, and T_b the tree T with b new leaves hung at p.
For every b from some bound on, which depends only on T, p and v, T_b has a graceful labelling with 0 on v, unless
T_b is D(a,b′) with v as its middle node (v is joined to p, which has b′ ≥ 1 leaves, and to one other node c,
which has a ≥ 1 leaves). In that case v cannot carry 0 whenever the number of edges is a prime, so it fails for
infinitely many b.

**Corollary.** For every large b, node v of T_b can carry 0 if v is p, is a neighbour of p, or is the far end of a
bare path hung at p or at a neighbour of p; except where the node the path hangs at (v itself if there is no path)
is the middle of a D(a,b′) after the path is removed. In that case v can carry 0 exactly when that D(a,b′) passes
the divisor rule ([README §15](../../README.md)).

**Credit and method.**

* P. Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), §5.2: for every tree T and node p, and all
  large b, T_b has a graceful labelling (Theorem 5.9, Corollary 5.10), with 0 on p by his Lemma 5.4. His *consistent range-relaxed
  graceful labelling* with 0 on p is what is called a self-paid numbering below, turned over; Lemma 5.4 is the
  step "the leaves take what is left"; the pair q, g(u)−q and the half g(u)/2 are the two steps of his Theorem 5.7.
* His proof also gives 0 on a neighbour v of p for infinitely many b (§6 below). This is a reading of the proof;
  he does not state it.
* F. Folz, *The Graceful Tree Conjecture for Large Trees*, §9, has the pairs y, h−y, the halves and the path of
  three (as recorded in [our earlier reading](few_nonleaves_number_B.md); not opened for this file).
* The exceptions and the conjecture on which nodes can carry 0 are Van Bussel's (2004); the leaf peel and the
  divisor rule are as in README §15.

**Prior work.** Superdock has v = p for every large b and v next to p for infinitely many b. "v next to p for
every large b" and the list of trees that fail were not found in what we have read. For this file one source was
fetched and read: Superdock's PDF from arXiv, §5.2 only (pages 71–78, Lemma 5.4 to Corollary 5.10). Van Bussel 2004
and Folz were not opened, and no new literature search was made.

## Words

| word | meaning | example |
|---|---|---|
| pile | the b new leaves at p | |
| turned over | every number g replaced by N − g | 0 on v becomes N on v |
| numbering | distinct numbers on the nodes of T other than p | |
| length of a node | the distance from its number to the number of the node above it (towards p) | |
| self-paid | the set of lengths equals the set of numbers | p on 0; 2, 1, 9, 11 on nodes with lengths 11, 1, 9, 2 |
| leg | a child with exactly one child, which is a leaf | |
| unit | a small set of whole branches at one node that can be put back with any large number on that node | two leaves |
| D(a) | v has one child c, c has a ≥ 1 leaf children and no others; every other child of p is a leaf | D(1) is p – v – c – leaf |
| odd node | a node other than p with an odd number of children | |
| bad | one of the classes of §3 for which the induction does not give a self-paid numbering | |
| kernel | a tree with a unit, from which no unit can be removed without leaving a bad tree | |

## 0.1 Set-up

N is the number of edges of T_b, and "large N" is the same as "large b". All trees are seen from p: a node's
children are its neighbours away from p.

A **numbering** of T puts distinct numbers from 1..N on the nodes other than p, with N on v. With 0 on p, the
length of a node u is |f(u) − f(parent)|. It is **self-paid** if the set of lengths (all distinct) equals the set
of numbers. Then T_b is labelled: p gets 0, the b leaves get the N − |E(T)| = b numbers of 1..N not yet used, and
each such leaf has its number as its length. This is graceful with p on 0 and v on N, so g → N − g puts 0 on v.

## 1. Leaves of v

Let T° be T without the leaf children of v, j of them, and N° = N − j.

*Putting them back.* If T°_b (with N° edges) has a graceful labelling with 0 on v, hang the j leaves on v one at a
time: the i-th gets the number N° + i, and its edge has that length. So v still carries 0 in T_b.

*The one case needing its own labelling:* j ≥ 1 and T° is D(a) with a ≥ 1. Keep one of the j leaves, l, with T°;
this tree with its pile has M = N° + 1 edges. Number p = 0, v = M, c = y, l = M − y, and the a leaves of c in pairs
z, y − z, with one leaf on y/2 if a is odd (y even). Lengths: c has M − y, l has y, each pair has y − z and z, the
odd leaf y/2. This is self-paid. Turn over and add the other j − 1 leaves as above.

So **from now on v has no leaf child.** If T is then D(a), a ≥ 1, it is the exception of the theorem (j = 0).

## 2. Units

Let u ≠ p carry a number h that is a fixed share of N. Each of the following, hung at u, has numbers whose lengths
are the same set. The last column gives a range for the free number in which all the new numbers are distinct,
between fixed shares of h and below h.

| unit at u | numbers | lengths, in the same order | range |
|---|---|---|---|
| two leaves | y, h−y | h−y, y | y in (h/5, 2h/5) |
| leaf l and leg a–b | l = h−y, a = y, b = y/2 | y, h−y, y/2 | y even, in (h/5, 2h/5) |
| three legs aᵢ–bᵢ | a₁ + a₂ + a₃ = h; b₁ = h−a₃, b₂ = h−a₁, b₃ = h−a₂ | aᵢ has h−aᵢ; b₁, b₂, b₃ have a₂, a₃, a₁ | a₁ in (.15h, .2h), a₂ in (.25h, .3h) |
| path of three x–a–b | x, h−x, h−2x | h−x, h−2x, x | x in (h/8, h/4) |
| x with two legs | x; h−x, h−2x; x/2, x/4 | h−x; h−2x, x; x/2, x/4 | x in (h/8, h/5), 4 divides x |

At p itself: a leaf (any y); a leg x, x/2; a path of three x, x/2, x/4; a node x with two legs y, y/2 and x−y,
(x−y)/2. For the last take x in (.4N, .45N), y in (.1N, .12N), both even; for the others x in (N/5, 2N/5)
divisible as needed. At p every length is a number of the same unit.

**Choosing the free numbers.** There are at most |T| numbers already in use, each new number is a non-constant
linear expression in the free numbers, and no two of the expressions in a unit are identical. So each possible
clash rules out at most one value of the free number (one line of values when there are two free numbers). A range
of length a fixed share of N, in a fixed residue class, has more values than that once N is large. The same
argument is used for every free choice below, after checking that no two expressions are identical. Since the
numbers are distinct and the lengths are the same set, the lengths are distinct.

## 3. Bad trees and the induction

A unit of T means: at a node u ≠ p, a set of whole branches at u, not containing v, of one of the five shapes
above; or at p, one child of p other than v whose branch is a leaf, a leg, a path of three, or a node with two
legs. T − U is T with the unit removed.

**Lemma 1.** If T has no unit, then v is the only child of p, and v has no child, or one leaf child, or one leg,
or two legs (and nothing else).

*Proof.* Call the height of a node the length in edges of the longest path from it down to a leaf. Suppose p has a
child q ≠ v. If q is a leaf it is a unit. If q has height 1 with one child it is a leg; with two or more, two of
them are a unit "two leaves". If q has height at least 2, take u in the branch of q with height exactly 2. Its
children are leaves or have only leaf children. Two leaf children anywhere would be a unit, so each child of u is
a leaf or a leg, and at most one is a leaf; a leaf and a leg, or three legs, are units. So u has one or two legs.
If u = q then q is a path of three or a node with two legs, a unit at p; otherwise u is a unit of one of the last
two shapes at its parent. So q does not exist. In the branch of v, if v has height at least 3, a node u ≠ v of
height 2 gives a unit in the same way at its parent. So v has height at most 2, and the count of leaves and legs
above, applied to v, leaves the four cases (no two leaves, not a leaf and a leg, not three legs). ∎

**Bad trees.** Which trees are bad depends on N modulo 4.

* N ≡ 2 (mod 4): D(a) with a odd.
* N odd: **B1**, v is the only odd node; **B2**, D(a) with a odd; **B3**, v has exactly two children, each a leg,
  and every other child of p is a leaf.
* N ≡ 0 (mod 4): none.

None of these changes when leaf children are added to p or removed from it.

**Lemma 2.** For every T there are η > 0 and N₀ such that for all N ≥ N₀: if T is not bad for N, it has a
self-paid numbering with every number at least ηN.

*Proof.* Induction on the number of nodes of T. Only finitely many trees and residue classes occur, so η and N₀
are taken as the worst of finitely many.

**(a) Some unit U has T − U not bad.** Number T − U by induction and put U back by §2. The node carrying U has a
number at least ηN, or is p.

**(b) T has no unit.** By Lemma 1:

| v has | numbering | needs | the other N |
|---|---|---|---|
| no child | v = N | nothing | |
| one leaf l | v = N, l = N/2 | N even | N odd is B1 |
| one leg c–d | v = N, c = N/2, d = N/4 | 4 divides N | N ≡ 2 is D(1); N odd is B2 |
| two legs c₁–d₁, c₂–d₂ | v = N, c₁ = y, c₂ = N−y, d₁ = y/2, d₂ = (N−y)/2, y even in (.1N, .2N) | N even | N odd is B3 |

In the last row the lengths of c₁, c₂, d₁, d₂ are N−y, y, y/2, (N−y)/2.

**(c) T is a kernel:** it has a unit and T − U is bad for every unit U. Then p has no leaf child (removing one
does not change whether a tree is bad). There are three cases.

**(c1) Some T − U is D(a) with a odd** (N ≡ 2 mod 4, or class B2). Suppose a ≥ 3. U sits at one node, so c has two
leaf children z, z′ in T − U that do not carry U. They are a unit of T, so T − {z, z′} is bad. It is not D(a′):
then T = D(a′+2) would be bad. For N ≡ 2 mod 4 that is all the bad trees. For N odd, T − {z, z′} has the same odd
nodes as T, which is not in B1; and it is not B3: that needs c to have one child, so a = 3 and U would be a single
leg hung at v, which is not a unit. Contradiction. So a = 1, and T = D(1) + U. The unit is at v, c, the leaf z of
c, a leaf child q of p in T − U (the only one, as p has no leaf child in T), or p. All are rows of §7 ("D(1)"),
except two leaves at c, which gives D(3), and a leaf at p, which gives D(1): both are bad, so not T.

**(c2) Some T − U is B3.** Then T − U is p – v with two legs c₁–z₁, c₂–z₂, plus at most one leaf child q of p
(carrying U). U is at v, c₁ or c₂ (the same by symmetry), z₁ or z₂, q, or p: rows "two legs" of §7.

**(c3) Every T − U is B1.** Put T′ = T − U, and let u be the node carrying U.

* U is not "two leaves": that unit changes no node's parity, so T would be B1.
* No node w ≠ p of T′ has two leaf children other than u: they would form a unit L of T, and T − L has the same
  odd nodes as T, so is not B1.
* Let S be the nodes of T′ other than p and v that have children; each has an even number of them, at least 2. A
  node w of S with no node of S below it has only leaf children, at least two, and at most one of them is not u.
  So it has exactly two, one of them u: w is the parent of u. Hence every node of S is the parent of u or an
  ancestor of it: S is a single path w₁, …, w_k going down (k ≥ 0), w_k the parent of u, w₁ a child of v or of p.
  Each w_i has exactly two children: the next one (u for w_k) and one leaf l_i. If u is not p or v, then u is a
  leaf of T′. If u is p or v, then S is empty.
* v has an odd number of children in T′. Its leaf children other than u number at most one. If k ≥ 1 and w₁ is a
  child of v, the count is 1 or 2, so v has only the child w₁. If k ≥ 1 and w₁ is a child of p, v has just one
  leaf child. If k = 0, all of v's children are leaves, at most one besides u, and an odd count is 1. So **v has
  exactly one child c**; and p has no other child except w₁ or, when k = 0, possibly u itself.

So T′ is p – v – c with, possibly, a **chain** w₁, …, w_k from w₁ = c or from a child w₁ of p, down to u.

*No chain (k = 0).* u is v, c, p, or a leaf child q of p. These are the rows "v – leaf" of §7: at v (four units),
at c (four), "u free" (u = q, four), at p (three).

*Chain (k ≥ 1).* Take the "u free" row for U: it numbers p – v – c (c a leaf) and a child u of p carrying U, with
h = f(u). Insert the chain between p and u (if it starts at p), or between c and u (if w₁ = c, c then stops being a
leaf): choose y₁ > y₂ > … > y_k > h, set w_i = y_i and l_i = y_i − y_{i+1}, with y_{k+1} = h. When the chain starts
at c, y₁ = f(c) is already fixed by the row, and the row is taken with h < f(c); when it starts at p, y₁ is free.
Lengths: the edge to w_{i+1} has y_i − y_{i+1}, the number of l_i; the edge to l_i has y_{i+1}, the number of
w_{i+1}. So numbers and lengths still agree as sets: each pair {w_{i+1}, l_i} is self-paid, and w₁ either has
length y₁ (child of p) or keeps c's edge to v. All numbers can be taken distinct and a fixed share of N: the row
leaves room between h and f(c) (or N); y₂, …, y_k are free there; no two of the expressions are identical
(for k = 1 from c the one new expression is f(c) − h, which differs from every expression of the four "u free"
rows). ∎

## 4. N odd: the two families left

Here p is kept on 0, but the numbers are the N + 1 integers −1, 0, …, N−1 (add 1 to every number to get 0..N). Put
M = N − 2, v = M+1 (the largest number) and **one child c of v on −1**. The lengths of v and c are M+1 and M+2 = N.
It is enough to give the other nodes distinct numbers in 1..M whose lengths are the same set: the pile takes the
rest of 1..M, each leaf's number being its length. Then v carries the largest number, and turning over puts 0 on it.
A child of c with number x has length x+1.

**B3** (two legs c₁–d₁, c₂–d₂; c = c₁). d₁ = M−1, c₂ = M, d₂ = 1. Lengths of d₁, c₂, d₂: M, 1, M−1, the same set
as their numbers. Done.

**B1**, with v having no leaf child and T not D(a). Every node other than v and p has an even number of children.
Take any child c of v; it has k ≥ 2 children, k even; t = k/2. All numbers below are large, so every node not
mentioned below gives its children numbers in pairs z, h−z (h its number; v, on M+1, does this with its children
other than c and e), and the children of p have number = length. v has an odd number of children.

1. *v has at least three children, or p has a child other than v that is not a leaf.* Let e be such a child of p,
   or a child of v other than c; it has at least two children. Put e = y with y in (.55M, .65M). If e is a child of
   v, its partner (another child of v) gets M+1−y; the remaining children of v go in pairs z, M+1−z. Give the k
   children of c the numbers x, …, x+t−1 and w, …, w+t−1, and two children of e the numbers x+t and w+t, where x
   is in (.1M, .15M) and w = y−x−t. Lengths: c's children x+1, …, x+t and w+1, …, w+t; e's two children
   y−(x+t) = w and y−(w+t) = x. The same set.
2. *Otherwise* v has only the child c, and every other child of p is a leaf. T is not D(a), so some child g of c
   has children, at least two. Take two of them, f and f′, where f′ has no more children than f. Give the k
   children of c the numbers g−t, …, g+t−1 (g is one of them), with g in (.3M, .4M); f = g+t; f′ = t. Lengths:
   c's children g−t+1, …, g+t; f has t; f′ has g−t. The same set as the numbers. The number t of f′ is small, so
   its children are treated together with f's: for two children of f′ and two of f, choose z in (.1M, .15M), and
   with h = g+t give the children of f′ the numbers z and h−z+t and those of f the numbers z−t and h−z. Lengths:
   z−t, h−z, h−z+t, z. The same set. The other children of f go in pairs. ∎

## 5. Proof of the theorem and the corollary

Let N be large. By §1 it suffices to take v without leaf children, and T not D(a) (the case D(a) with leaves at v
was done in §1). If T is not bad, Lemma 2 gives a self-paid numbering. If T is bad it is not D(a), so N is odd and
T is B1 or B3: §4. ∎

**The exception really fails.** Let v = 0 in D(a,b′) with a, b′ ≥ 1 and N = a + b′ + 2 prime. The edge of length N
joins 0 and N, so one neighbour r′ of v has N; let the other, r, have y, and let Z be the numbers of the leaves at
r. The leaves at r′ have the numbers left over, W = [1, N−1] \ (Z ∪ {y}), and lengths N−w. The lengths N (edge to
r′), y (edge to r), N−w (w in W) and |y−z| (z in Z) are 1..N once each. Comparing with W, this says
{y} ∪ |y−Z| = {N−y} ∪ (N−Z), that is, φ(z) = N − |y−z| maps Z ∪ {0} one to one onto Z ∪ {y}. Since 0 is not in the
image and y is not in the domain, the chain 0, φ(0), φ(φ(0)), … ends at y. Below y, φ adds d = N−y. If the chain
reaches y by such steps, d divides y, hence N, so d = 1, and Z contains 1..N−2: too many leaves, since r has a or
b′ ≤ N−3 of them. Otherwise some element z of the chain is above y first. There φ(z) = N+y−z is again above y, and
φ(φ(z)) = z. But z is already φ of the element before it, which is below y: φ is not one to one. ∎

**Corollary.** *Leaf peel* (README §15): a leaf ℓ with neighbour w carries 0 in a tree iff w carries 0 in the tree
without ℓ (the longest edge is ℓ – w, so w has the largest number; delete ℓ, lower the numbers by 1 and turn
over; and back). Applied along a bare path from its far end v to the node u where it starts: v carries 0 iff u
carries 0 in the tree with the path removed. So u = p or a neighbour of p reduces to the theorem, and to v = p.
For v = p: this is Superdock's Corollary 5.10; it also follows by hanging one more leaf ℓ at p (ℓ is a neighbour of
p, and p carries 0 iff ℓ does; ℓ has no second neighbour, so the exception does not occur). ∎

## 6. The reading of Superdock's Theorem 5.9, checked against the text

Referee A read in his proof that v next to p gets 0 for infinitely many b. It is right. In his names our p is his
root v, and our v is a neighbour of it.

1. Theorem 5.7 (his root a leaf, neighbour n_v) starts with g = 0, 1 on the root and n_v, and every later value is
   g(u)/2, q or g(u)−q with 0 < q < g(u). So n_v keeps the largest value. **He does not state this**; it is read off
   the construction.
2. The induction of Theorem 5.9 takes any branch as H₂. Take the branch at p that contains v. In it p is a leaf,
   so its labelling f₂ is the one of Lemma 5.8 (Theorem 5.7 times a constant), largest on v.
3. He puts f = f₁ on H₁ and (m+1)·f₂ on H₂, m the largest value of f₁. So the largest value L of f is on v. (If p
   has one neighbour, H₁ is p alone and nothing changes.)
4. k·f is again consistent, largest value kL on v. Lemma 5.4 with exactly kL edges (he asks for more than the
   largest value; equality works, the unused numbers being as many as the new leaves) gives a graceful labelling
   with p on 0 and v on the number of edges. Turned over, v has 0. This holds for b = kL − |E(T)|, every k ≥ 1.

[`superdock.py`](check_theoremZ_B/superdock.py) runs this construction on small trees.

## 7. The rows, and what is machine-only

Each row is a numbering of one kernel: p on 0, v on N. A shape lists children in brackets; the pile is not shown.
"Lengths" are those of the nodes in the order they appear in the shape (v and p left out), as expressions: for a row
to be right they must be, as a set, the numbers of those nodes. The witness gives y, x, q as shares of N; there all
numbers are distinct, strictly between 0 and N, the lengths have the signs written, and in "u free" rows u < c. So
the same holds for all parameters near the witness. The last column is a residue class, depending on N, in which all
the expressions are whole numbers. Hence for every large N of the row's class there are parameters, and all numbers
are a fixed share of N.

**Nothing in the theorem is machine-only**, in this sense: each row is an identity that a reader can check by
substitution (numbers and lengths as sets, one evaluation at the witness, one at the residues). *Example,* R75, D(1)
with a leg at p: the shape lists c, z, e, f; numbers y, y/2, N−2y, N−y; lengths N−y, y/2, N−2y, y. The same set. All
82 rows were checked from this table by [`rows.py`](check_theoremZ_B/rows.py) and, as printed in the writer's note,
by referee A's own program; they have not all been gone through by hand here. The rest of the argument is written
out above. The exact-search *Observation* in the writer's note (which trees fail for small N) is machine-only and is
no part of the theorem.

| row | N; bad tree, place of U; unit | shape | numbers | lengths, in the order of the shape | witness | residues |
|---|---|---|---|---|---|---|
| R1 | odd; v – leaf; at v; leaf+leg | `v(c l a(b))` | a=y, c=(N-y)/2, b=(N+y)/2, l=N-y | (N+y)/2, y, N-y, (N-y)/2 | y=3/4 | y ≡ 1 (mod 2) |
| R2 | odd; v – leaf; at v; 3 legs | `v(c a1(b1) a2(b2) a3(b3))` | a1=y, a2=N-y, b2=a2/2, a3=x, c=N-x, b1=(a1-a3)/2, b3=(a3+a1)/2 | x, N-y, (y+x)/2, y, (N-y)/2, N-x, (y-x)/2 | y=5/6, x=1/3 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R3 | odd; v – leaf; at v; tail 1 | `v(c t(a(b)))` | t=y, a=y/2, b=y/4, c=N-y | y, N-y, (y)/2, (y)/4 | y=1/4 | y ≡ 0 (mod 4) |
| R4 | odd; v – leaf; at v; tail 2 | `v(c t(a(b) d(e)))` | t=y, c=N-y, a=x, d=y-x, b=x/2, e=(y-x)/2 | y, N-y, y-x, (x)/2, x, (y-x)/2 | y=2/3, x=1/2 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R5 | odd; v – leaf; at c; leaf+leg | `v(c(l a(b)))` | a=y, c=(N-y)/2, b=(N+y)/2, l=c-y | (N+y)/2, y, (N-3·y)/2, (N-y)/2 | y=1/4 | y ≡ 1 (mod 2) |
| R6 | odd; v – leaf; at c; 3 legs | `v(c(a1(b1) a2(b2) a3(b3)))` | a1=y, c=(N-y)/2, b1=(N+y)/2, a2=c-y, a3=c/2, b2=(a2+a3)/2, b3=(a3-a2)/2 | (N+y)/2, (N-3·y)/2, (N-y)/2, y, (-N+5·y)/8, (N-y)/4, (3·N-7·y)/8 | y=1/4 | y ≡ N+4 (mod 8) |
| R7 | odd; v – leaf; at c; tail 1 | `v(c(t(a(b))))` | c=y, t=2·y, a=N-y, b=N-3·y | N-y, y, N-3·y, 2·y | y=1/6 | none |
| R8 | odd; v – leaf; at c; tail 2 | `v(c(t(a(b) d(e))))` | a=y, c=(N-y)/2, b=(N+y)/2, t=c/2, d=t-y, e=d/2 | (N+y)/2, (N-y)/4, (N-5·y)/4, (N-y)/2, y, (N-5·y)/8 | y=1/6 | y ≡ N+4 (mod 8) |
| R9 | odd; v – leaf; u free; leaf+leg | `v(c) p(u(l a(b)))` | u=x, a=y, l=x-y, c=(N-y)/2, b=(N+y)/2 | (N+y)/2, x, y, -y+x, (N-y)/2 | y=1/8, x=3/8 | y ≡ 1 (mod 2); x ≡ 0 (mod 2) |
| R10 | odd; v – leaf; u free; 3 legs | `v(c) p(u(a1(b1) a2(b2) a3(b3)))` | u=x, a1=y, c=(N-y)/2, b1=(N+y)/2, a2=x-y, a3=x/2, b2=(a2-a3)/2, b3=(a3+a2)/2 | (N+y)/2, x, -y+x, (N-y)/2, y, (-2·y+3·x)/4, (x)/2, (-2·y+x)/4 | y=1/8, x=3/8 | y ≡ 1 (mod 4); x ≡ 2 (mod 4) |
| R11 | odd; v – leaf; u free; tail 1 | `v(c) p(u(t(a(b))))` | a=y, u=4·y, t=2·y, c=(N-y)/2, b=(N+y)/2 | (N+y)/2, 4·y, 2·y, y, (N-y)/2 | y=1/10 | y ≡ 1 (mod 2) |
| R12 | odd; v – leaf; u free; tail 2 | `v(c) p(u(t(a(b) d(e))))` | a=y, t=x, u=2·x, d=x-y, e=d/2, c=(N-y)/2, b=(N+y)/2 | (N+y)/2, 2·x, x, -y+x, (N-y)/2, y, (-y+x)/2 | y=1/8, x=3/16 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R13 | odd; v – leaf; at p; leg | `v(c) p(e(f))` | e=y, c=(N-y)/2, f=(N+y)/2 | (N+y)/2, y, (N-y)/2 | y=3/4 | y ≡ 1 (mod 2) |
| R14 | odd; v – leaf; at p; tail 1 | `v(c) p(e(f(g)))` | f=y, e=2·y, c=(N-y)/2, g=(N+y)/2 | (N+y)/2, 2·y, y, (N-y)/2 | y=1/4 | y ≡ 1 (mod 2) |
| R15 | odd; v – leaf; at p; tail 2 | `v(c) p(e(f(g) h(i)))` | f=y, e=x, h=x-y, i=h/2, c=(N-y)/2, g=(N+y)/2 | (N+y)/2, x, -y+x, (N-y)/2, y, (-y+x)/2 | y=2/5, x=3/5 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R16 | odd; D(1); v; 2 leaves | `v(c(z) l k)` | c=y, l=(N-y)/2, z=(N+y)/2, k=N-y | N-y, (N-y)/2, (N+y)/2, y | y=1/4 | y ≡ 1 (mod 2) |
| R17 | odd; D(1); v; leaf+leg | `v(c(z) a(b) l)` | l=y, c=(2·N-y)/3, z=(N+y)/3, a=N-y, b=(N-2·y)/3 | (N+y)/3, (N-2·y)/3, y, (2·N-y)/3, N-y | y=1/4 | y ≡ 2N (mod 3) |
| R18 | odd; D(1); v; 3 legs | `v(c1(z1) c2(z2) c3(z3) c4(z4))` | c1=y, c2=N-y, c3=x, c4=N-x, z2=c2/2, z4=c4/2, z1=(c1-c3)/2, z3=(c3+c1)/2 | N-y, (y+x)/2, y, (N-y)/2, N-x, (y-x)/2, x, (N-x)/2 | y=3/4, x=5/8 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R19 | odd; D(1); v; tail 1 | `v(c(z) t(a(b)))` | t=y, c=N-y, a=y/2, z=(c+a)/2, b=(a-c)/2 | y, (-2·N+3·y)/4, N-y, (y)/2, (2·N-y)/4 | y=3/4 | y ≡ 2 (mod 4) |
| R20 | odd; D(1); v; tail 2 | `v(c(z) t(a(b) d(e)))` | d=x, c=N-2·x, z=2·x, t=N-x, a=4·x-N, b=5·x-2·N, e=x/2 | 2·x, -N+4·x, x, -2·N+5·x, N-x, N-2·x, (x)/2 | x=5/12 | x ≡ 0 (mod 2) |
| R21 | odd; D(1); c; leaf+leg | `v(c(z l a(b)))` | c=x, a=N-x, b=N-2·x, z=y, l=x-y | N-x, -y+x, y, N-2·x, x | y=3/10, x=2/5 | none |
| R22 | odd; D(1); c; 3 legs | `v(c(z a1(b1) a2(b2) a3(b3)))` | a1=y, c=(N-y)/2, b1=(N+y)/2, z=c-y, a2=x, a3=c-x, b2=x/2, b3=a3/2 | (N+y)/2, y, (N-3·y)/2, (N-y)/2, (N-y-2·x)/2, (x)/2, x, (N-y-2·x)/4 | y=1/8, x=3/8 | y ≡ N (mod 4); x ≡ 0 (mod 4) |
| R23 | odd; D(1); c; tail 1 | `v(c(z t(a(b))))` | t=2·y, a=y, c=(N-y)/2, b=(N+y)/2, z=c-t | (N+y)/2, 2·y, (N-5·y)/2, y, (N-y)/2 | y=1/6 | y ≡ 1 (mod 2) |
| R24 | odd; D(1); c; tail 2 | `v(c(z t(a(b) d(e))))` | a=y, t=x, d=x-y, e=d/2, c=(N-y)/2, b=(N+y)/2, z=c-x | (N+y)/2, x, (N-y-2·x)/2, -y+x, (N-y)/2, y, (-y+x)/2 | y=1/10, x=2/5 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R25 | odd; D(1); z; 2 leaves | `v(c(z(l k)))` | c=x, z=N-x, l=N-2·x, k=z/2 | N-x, N-2·x, x, (N-x)/2 | x=1/4 | x ≡ 1 (mod 2) |
| R26 | odd; D(1); z; leaf+leg | `v(c(z(l a(b))))` | c=x, z=N-x, l=N-2·x, a=z/2, b=z/4 | N-x, N-2·x, x, (N-x)/2, (N-x)/4 | x=1/4 | x ≡ N (mod 4) |
| R27 | odd; D(1); z; 3 legs | `v(c(z(a1(b1) a2(b2) a3(b3))))` | c=x, z=N-x, a1=N-2·x, a2=y, a3=z-y, b3=a3/2, b1=(a1-a2)/2, b2=(a2+a1)/2 | N-x, N-2·x, x, (N+y-2·x)/2, N-y-x, (N-y-2·x)/2, y, (N-y-x)/2 | y=3/8, x=1/8 | y ≡ 1 (mod 2); x ≡ 0 (mod 2) |
| R28 | odd; D(1); z; tail 1 | `v(c(z(t(a(b)))))` | b=y, c=N-2·y, z=N-y, t=2·y, a=3·y-N | 2·y, y, -N+3·y, N-y, N-2·y | y=3/8 | none |
| R29 | odd; D(1); z; tail 2 | `v(c(z(t(a(b) d(e)))))` | c=y, z=N-y, t=(N-y)/2, a=N-3·y, b=N-2·y, d=(5·y-N)/2, e=d/2 | N-y, N-2·y, (N-y)/2, (-N+5·y)/2, y, N-3·y, (-N+5·y)/4 | y=3/10 | y ≡ N (mod 4) |
| R30 | odd; D(1); p; leg | `v(c(z)) p(e(f))` | e=N-2·y, c=y, f=N-y, z=y/2 | N-y, (y)/2, N-2·y, y | y=1/4 | y ≡ 0 (mod 2) |
| R31 | odd; D(1); p; tail 1 | `v(c(z)) p(e(f(g)))` | f=y, e=2·y, c=(N-y)/2, g=(N+y)/2, z=c/2 | (N+y)/2, (N-y)/4, 2·y, y, (N-y)/2 | y=1/4 | y ≡ N (mod 4) |
| R32 | odd; D(1); p; tail 2 | `v(c(z)) p(e(f(g) h(i)))` | f=y, e=x, h=x-y, i=h/2, c=(N-y)/2, g=(N+y)/2, z=c/2 | (N+y)/2, (N-y)/4, x, -y+x, (N-y)/2, y, (-y+x)/2 | y=2/5, x=3/5 | y ≡ N (mod 4); x ≡ 1 (mod 4) |
| R33 | odd; D(1); pile leaf; 2 leaves | `v(c(z)) p(e(f h))` | c=y, e=(N-3·y)/2, f=N-y, h=(N+y)/2, z=2·y | N-y, y, (N-3·y)/2, (N+y)/2, 2·y | y=1/4 | y ≡ 1 (mod 2) |
| R34 | odd; D(1); pile leaf; leaf+leg | `v(c(z)) p(e(l f(g)))` | f=y, e=x, l=x-y, c=(N-y)/2, g=(N+y)/2, z=c/2 | (N+y)/2, (N-y)/4, x, y, -y+x, (N-y)/2 | y=1/4, x=3/4 | y ≡ N (mod 4); x ≡ 0 (mod 4) |
| R35 | odd; D(1); pile leaf; 3 legs | `v(c(z)) p(u(a1(b1) a2(b2) a3(b3)))` | u=x, a1=y, c=(N-y)/2, z=c/2, b1=(N+y)/2, a2=x-y, a3=x/2, b2=(a2+a3)/2, b3=(a3-a2)/2 | (N+y)/2, (N-y)/4, x, -y+x, (N-y)/2, y, (2·y-x)/4, (x)/2, (-2·y+3·x)/4 | y=1/2, x=5/6 | y ≡ N (mod 4); x ≡ 2 (mod 4) |
| R36 | odd; D(1); pile leaf; tail 1 | `v(c(z)) p(u(t(a(b))))` | a=y, u=4·y, t=2·y, c=(N-y)/2, z=c/2, b=(N+y)/2 | (N+y)/2, (N-y)/4, 4·y, 2·y, y, (N-y)/2 | y=1/6 | y ≡ N (mod 4) |
| R37 | odd; D(1); pile leaf; tail 2 | `v(c(z)) p(u(t(a(b) d(e))))` | a=y, t=x, u=2·x, d=x-y, e=d/2, c=(N-y)/2, z=c/2, b=(N+y)/2 | (N+y)/2, (N-y)/4, 2·x, x, -y+x, (N-y)/2, y, (-y+x)/2 | y=1/10, x=2/5 | y ≡ N (mod 4); x ≡ 1 (mod 4) |
| R38 | odd; two legs; v; 2 leaves | `v(c1(z1) c2(z2) l k)` | c1=y, l=N-y, c2=x, k=N-x, z1=y/2, z2=x/2 | N-y, (y)/2, N-x, (x)/2, y, x | y=1/5, x=3/5 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R39 | odd; two legs; v; leaf+leg | `v(c1(z1) c2(z2) c3(z3) l)` | c1=y, l=N-y, c2=x, c3=N-x, z3=c3/2, z1=(c1-c2)/2, z2=(c2+c1)/2 | N-y, (y+x)/2, N-x, (y-x)/2, x, (N-x)/2, y | y=1/3, x=1/6 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R40 | odd; two legs; v; 3 legs | `v(c1(z1) c2(z2) c3(z3) c4(z4) c5(z5))` | c1=y, c2=N-y, c3=x, c4=N-x, z2=(c2+c4)/2, z4=(c4-c2)/2, c5=(N-y)/2, z1=(N+y)/2, z3=(c3-c5)/2, z5=(c5+c3)/2 | N-y, (N-y)/2, y, (y-x)/2, N-x, (N-y+2·x)/4, x, (2·N-y-x)/2, (N+y)/2, (-N+y+2·x)/4 | y=5/6, x=1/3 | y ≡ N+2 (mod 4); x ≡ 1 (mod 4) |
| R41 | odd; two legs; v; tail 1 | `v(c1(z1) c2(z2) t(a(b)))` | c1=y, c2=N-y, t=(N-y)/2, z1=(N+y)/2, a=(t+c2)/2, z2=(c2-t)/2, b=a/2 | N-y, (N-y)/2, y, (3·N-3·y)/4, (N+y)/2, (N-y)/4, (3·N-3·y)/8 | y=1/4 | y ≡ N (mod 8) |
| R42 | odd; two legs; v; tail 2 | `v(c1(z1) c2(z2) t(a(b) d(e)))` | c1=y, c2=N-y, t=(N-y)/2, z1=(N+y)/2, a=x, d=t-x, z2=(c2-a)/2, b=(a+c2)/2, e=d/2 | N-y, (N-y)/2, y, (N-y+x)/2, (N+y)/2, (N-y-2·x)/2, (N-y-x)/2, x, (N-y-2·x)/4 | y=3/8, x=1/4 | y ≡ N (mod 4); x ≡ 0 (mod 4) |
| R43 | odd; two legs; c; 2 leaves | `v(c1(z k l) c2(w))` | w=y, c1=N-2·y, z=2·y, k=N-3·y, l=2·N-4·y, c2=4·y-N | 2·y, -N+4·y, y, N-2·y, 2·N-4·y, N-3·y | y=3/10 | none |
| R44 | odd; two legs; c; leaf+leg | `v(c1(z l a(b)) c2(w))` | c1=y, c2=N-y, a=x, l=y-x, z=y/2, w=(c2+a)/2, b=(a-c2)/2 | N-y, (y)/2, x, y-x, (N-y+x)/2, y, (-N+y+x)/2 | y=5/6, x=1/3 | y ≡ 0 (mod 2); x ≡ 1 (mod 2) |
| R45 | odd; two legs; c; 3 legs | `v(c1(z a1(b1) a2(b2) a3(b3)) c2(w))` | c1=y, c2=N-y, w=c2/2, a1=x, z=y-x, a2=q, a3=y-q, b3=a3/2, b1=(a1-a2)/2, b2=(a2+a1)/2 | N-y, x, y-x, (x+q)/2, y-q, (x-q)/2, q, (y-q)/2, y, (N-y)/2 | y=9/10, x=7/10, q=2/5 | y ≡ 1 (mod 2); x ≡ 1 (mod 2); q ≡ 1 (mod 2) |
| R46 | odd; two legs; c; tail 1 | `v(c1(z t(a(b))) c2(w))` | c1=y, c2=N-y, w=c2/2, t=x, z=y-x, a=x/2, b=x/4 | N-y, x, y-x, (x)/2, (x)/4, y, (N-y)/2 | y=5/6, x=1/2 | y ≡ 1 (mod 4); x ≡ 0 (mod 4) |
| R47 | odd; two legs; c; tail 2 | `v(c1(z t(a(b) d(e))) c2(w))` | c1=y, c2=N-y, w=c2/2, t=x, z=y-x, a=q, d=x-q, b=q/2, e=d/2 | N-y, x, y-x, x-q, (q)/2, q, (x-q)/2, y, (N-y)/2 | y=3/4, x=7/16, q=3/8 | y ≡ 1 (mod 2); x ≡ 0 (mod 2); q ≡ 0 (mod 2) |
| R48 | odd; two legs; z; 2 leaves | `v(c1(z(l k)) c2(w))` | c2=y, c1=2·y, z=N-2·y, l=N-4·y, k=N-y, w=y/2 | N-2·y, N-4·y, 2·y, y, N-y, (y)/2 | y=1/8 | y ≡ 0 (mod 2) |
| R49 | odd; two legs; z; leaf+leg | `v(c1(z(l a(b))) c2(w))` | c1=y, c2=N-y, w=c2/2, a=x, z=(y-x)/2, b=(y+x)/2, l=z-x | N-y, (y+x)/2, x, (y-3·x)/2, (y-x)/2, y, (N-y)/2 | y=3/5, x=1/10 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R50 | odd; two legs; z; 3 legs | `v(c1(z(a1(b1) a2(b2) a3(b3))) c2(w))` | c1=y, c2=N-y, w=c2/2, a1=x, z=(y-x)/2, b1=(y+x)/2, a2=z-x, a3=z/2, b2=(a2-a3)/2, b3=(a3+a2)/2 | N-y, (y+x)/2, (y-3·x)/2, (y-x)/2, x, (3·y-7·x)/8, (y-x)/4, (y-5·x)/8, y, (N-y)/2 | y=3/5, x=1/10 | y ≡ 1 (mod 8); x ≡ 5 (mod 8) |
| R51 | odd; two legs; z; tail 1 | `v(c1(z(t(a(b)))) c2(w))` | a=y, c1=8·y, z=4·y, t=2·y, c2=N-8·y, w=(c2-a)/2, b=(a+c2)/2 | N-8·y, 4·y, 2·y, y, (N-9·y)/2, 8·y, (N-7·y)/2 | y=1/20 | y ≡ 1 (mod 2) |
| R52 | odd; two legs; z; tail 2 | `v(c1(z(t(a(b) d(e)))) c2(w))` | t=y, z=2·y, c1=4·y, c2=N-4·y, a=x, d=y-x, e=d/2, w=(c2-a)/2, b=(a+c2)/2 | N-4·y, 2·y, y, y-x, (N-4·y-x)/2, x, (y-x)/2, 4·y, (N-4·y+x)/2 | y=5/24, x=1/8 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R53 | odd; two legs; p; leg | `v(c1(z1) c2(z2)) p(e(f))` | e=x, c1=y, c2=N-y, z2=c2/2, z1=(c1+e)/2, f=(e-c1)/2 | N-y, (-y+x)/2, y, (N-y)/2, x, (y+x)/2 | y=3/5, x=4/5 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R54 | odd; two legs; p; tail 1 | `v(c1(z1) c2(z2)) p(e(f(g)))` | e=x, c1=y, c2=N-y, z2=c2/2, z1=(c1+e)/2, f=(e-c1)/2, g=f/2 | N-y, (-y+x)/2, y, (N-y)/2, x, (y+x)/2, (-y+x)/4 | y=3/5, x=4/5 | y ≡ 1 (mod 4); x ≡ 1 (mod 4) |
| R55 | odd; two legs; p; tail 2 | `v(c1(z1) c2(z2)) p(e(f(g) h(i)))` | e=x, f=q, h=x-q, i=h/2, c1=y, c2=N-y, z2=c2/2, z1=(c1-f)/2, g=(f+c1)/2 | N-y, (y+q)/2, y, (N-y)/2, x, x-q, (y-q)/2, q, (x-q)/2 | y=7/8, x=5/8, q=1/4 | y ≡ 1 (mod 2); x ≡ 1 (mod 2); q ≡ 1 (mod 2) |
| R56 | odd; two legs; pile leaf; 2 leaves | `v(c1(z1) c2(z2)) p(e(f h))` | f=y, h=x, c1=N-y, c2=N-x, e=x+y-N, z1=c1/2, z2=c2/2 | y, (N-y)/2, x, (N-x)/2, -N+y+x, N-x, N-y | y=3/8, x=7/8 | y ≡ 1 (mod 2); x ≡ 1 (mod 2) |
| R57 | odd; two legs; pile leaf; leaf+leg | `v(c1(z1) c2(z2)) p(e(l f(g)))` | e=x, f=q, l=x-q, c1=y, c2=N-y, z2=c2/2, z1=(c1-f)/2, g=(f+c1)/2 | N-y, (y+q)/2, y, (N-y)/2, x, q, x-q, (y-q)/2 | y=7/8, x=5/8, q=1/4 | y ≡ 1 (mod 2); x ≡ 0 (mod 2); q ≡ 1 (mod 2) |
| R58 | odd; two legs; pile leaf; 3 legs | `v(c1(z1) c2(z2)) p(u(a1(b1) a2(b2) a3(b3)))` | u=x, a1=q, a2=x-q, a3=x/2, c1=y, c2=N-y, z2=c2/2, z1=(c1+a1)/2, b1=(a1-c1)/2, b2=(a2+a3)/2, b3=(a3-a2)/2 | N-y, (-y+q)/2, y, (N-y)/2, x, x-q, (y+q)/2, q, (-x+2·q)/4, (x)/2, (3·x-2·q)/4 | y=5/8, x=7/8, q=3/4 | y ≡ 1 (mod 4); x ≡ 2 (mod 4); q ≡ 1 (mod 4) |
| R59 | odd; two legs; pile leaf; tail 1 | `v(c1(z1) c2(z2)) p(u(t(a(b))))` | a=q, t=2·q, u=4·q, c1=y, c2=N-y, z2=c2/2, z1=(c1-a)/2, b=(a+c1)/2 | N-y, (y+q)/2, y, (N-y)/2, 4·q, 2·q, q, (y-q)/2 | y=9/10, q=1/5 | y ≡ 1 (mod 2); q ≡ 1 (mod 2) |
| R60 | odd; two legs; pile leaf; tail 2 | `v(c1(z1) c2(z2)) p(u(t(a(b) d(e))))` | a=q, t=x, u=2·x, d=x-q, e=d/2, c1=y, c2=N-y, z2=c2/2, z1=(c1-a)/2, b=(a+c1)/2 | N-y, (y+q)/2, y, (N-y)/2, 2·x, x, x-q, (y-q)/2, q, (x-q)/2 | y=3/4, x=5/12, q=1/3 | y ≡ 1 (mod 2); x ≡ 1 (mod 2); q ≡ 1 (mod 2) |
| R61 | 2 mod 4; D(1); v; 2 leaves | `v(c(z) l k)` | c=y, l=N-y, k=N/2, z=y/2 | N-y, (y)/2, y, (N)/2 | y=3/4 | y ≡ 0 (mod 2) |
| R62 | 2 mod 4; D(1); v; leaf+leg | `v(c(z) a(b) l)` | l=N/2, c=y, a=N-y, z=y/2, b=a/2 | N-y, (y)/2, y, (N-y)/2, (N)/2 | y=1/4 | y ≡ 0 (mod 2) |
| R63 | 2 mod 4; D(1); v; 3 legs | `v(c1(z1) c2(z2) c3(z3) c4(z4))` | c1=y, c2=N-y, c3=x, c4=N-x, z1=y/2, z2=c2/2, z3=x/2, z4=c4/2 | N-y, (y)/2, y, (N-y)/2, N-x, (x)/2, x, (N-x)/2 | y=1/8, x=3/8 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R64 | 2 mod 4; D(1); v; tail 1 | `v(c(z) t(a(b)))` | t=y, a=y/2, b=y/4, c=N-y, z=c/2 | y, (N-y)/2, N-y, (y)/2, (y)/4 | y=3/4 | y ≡ 0 (mod 4) |
| R65 | 2 mod 4; D(1); v; tail 2 | `v(c(z) t(a(b) d(e)))` | t=y, c=N-y, z=c/2, a=x, d=y-x, b=x/2, e=d/2 | y, (N-y)/2, N-y, y-x, (x)/2, x, (y-x)/2 | y=5/8, x=1/8 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R66 | 2 mod 4; D(1); c; leaf+leg | `v(c(z l a(b)))` | c=x, a=N-x, b=N-2·x, z=y, l=x-y | N-x, -y+x, y, N-2·x, x | y=1/10, x=2/5 | none |
| R67 | 2 mod 4; D(1); c; 3 legs | `v(c(z a1(b1) a2(b2) a3(b3)))` | c=x, a1=N-x, b1=N-2·x, a2=y, a3=x-y, b2=y/2, b3=a3/2, z=x/2 | N-x, (x)/2, N-2·x, x, -y+x, (y)/2, y, (-y+x)/2 | y=1/4, x=5/16 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R68 | 2 mod 4; D(1); c; tail 1 | `v(c(z t(a(b))))` | c=x, t=N-x, a=N-2·x, b=a/2, z=x/2 | N-x, (x)/2, N-2·x, x, (N-2·x)/2 | x=1/5 | x ≡ 0 (mod 2) |
| R69 | 2 mod 4; D(1); c; tail 2 | `v(c(z t(a(b) d(e))))` | c=x, t=N-x, a=N-2·x, b=a/2, d=t/2, e=t/4, z=x/2 | N-x, (x)/2, N-2·x, x, (N-2·x)/2, (N-x)/2, (N-x)/4 | x=1/6 | x ≡ 2 (mod 4) |
| R70 | 2 mod 4; D(1); z; 2 leaves | `v(c(z(l k)))` | c=x, z=N-x, l=N-2·x, k=z/2 | N-x, N-2·x, x, (N-x)/2 | x=1/4 | x ≡ 0 (mod 2) |
| R71 | 2 mod 4; D(1); z; leaf+leg | `v(c(z(l a(b))))` | c=x, z=N-x, l=N-2·x, a=z/2, b=z/4 | N-x, N-2·x, x, (N-x)/2, (N-x)/4 | x=1/4 | x ≡ 2 (mod 4) |
| R72 | 2 mod 4; D(1); z; 3 legs | `v(c(z(a1(b1) a2(b2) a3(b3))))` | c=x, z=N-x, a1=N-2·x, b1=a1/2, a2=y, a3=z-y, b2=y/2, b3=a3/2 | N-x, N-2·x, x, (N-2·x)/2, N-y-x, (y)/2, y, (N-y-x)/2 | y=7/10, x=1/5 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R73 | 2 mod 4; D(1); z; tail 1 | `v(c(z(t(a(b)))))` | c=x, z=N-x, t=N-2·x, a=t/2, b=t/4 | N-x, N-2·x, x, (N-2·x)/2, (N-2·x)/4 | x=2/5 | x ≡ 1 (mod 2) |
| R74 | 2 mod 4; D(1); z; tail 2 | `v(c(z(t(a(b) d(e)))))` | c=x, z=N-x, t=N-2·x, a=y, d=t-y, b=y/2, e=d/2 | N-x, N-2·x, x, N-y-2·x, (y)/2, y, (N-y-2·x)/2 | y=1/8, x=1/4 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R75 | 2 mod 4; D(1); p; leg | `v(c(z)) p(e(f))` | e=N-2·y, c=y, f=N-y, z=y/2 | N-y, (y)/2, N-2·y, y | y=1/4 | y ≡ 0 (mod 2) |
| R76 | 2 mod 4; D(1); p; tail 1 | `v(c(z)) p(e(f(g)))` | e=N-2·y, c=y, f=N-y, z=y/2, g=f/2 | N-y, (y)/2, N-2·y, y, (N-y)/2 | y=1/4 | y ≡ 0 (mod 2) |
| R77 | 2 mod 4; D(1); p; tail 2 | `v(c(z)) p(e(f(g) h(i)))` | c=y, e=(N-3·y)/2, f=N-y, h=(N+y)/2, z=2·y, g=f/2, i=h/2 | N-y, y, (N-3·y)/2, (N+y)/2, (N-y)/2, 2·y, (N+y)/4 | y=1/4 | y ≡ 2 (mod 4) |
| R78 | 2 mod 4; D(1); pile leaf; 2 leaves | `v(c(z)) p(e(f h))` | c=y, e=(N-3·y)/2, f=N-y, h=(N+y)/2, z=2·y | N-y, y, (N-3·y)/2, (N+y)/2, 2·y | y=1/4 | y ≡ 0 (mod 2) |
| R79 | 2 mod 4; D(1); pile leaf; leaf+leg | `v(c(z)) p(e(l f(g)))` | c=y, e=(N-3·y)/2, f=N-y, l=(N+y)/2, z=2·y, g=f/2 | N-y, y, (N-3·y)/2, 2·y, (N+y)/2, (N-y)/2 | y=1/4 | y ≡ 0 (mod 2) |
| R80 | 2 mod 4; D(1); pile leaf; 3 legs | `v(c(z)) p(u(a1(b1) a2(b2) a3(b3)))` | c=y, z=y/2, u=N-2·y, a1=N-y, b1=a1/2, a2=x, a3=u-x, b2=x/2, b3=a3/2 | N-y, (y)/2, N-2·y, y, (N-y)/2, N-2·y-x, (x)/2, x, (N-2·y-x)/2 | y=1/10, x=3/10 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |
| R81 | 2 mod 4; D(1); pile leaf; tail 1 | `v(c(z)) p(u(t(a(b))))` | c=y, z=y/2, u=N-2·y, t=N-y, a=t/2, b=t/4 | N-y, (y)/2, N-2·y, y, (N-y)/2, (N-y)/4 | y=1/4 | y ≡ 2 (mod 4) |
| R82 | 2 mod 4; D(1); pile leaf; tail 2 | `v(c(z)) p(u(t(a(b) d(e))))` | c=y, z=y/2, u=N-2·y, t=N-y, a=x, d=t-x, b=x/2, e=d/2 | N-y, (y)/2, N-2·y, y, N-y-x, (x)/2, x, (N-y-x)/2 | y=1/8, x=1/2 | y ≡ 0 (mod 2); x ≡ 0 (mod 2) |

## 8. Reader B's check

[`run.sh`](check_theoremZ_B/run.sh), Python 3, one thread, about 70 seconds; written from this file, without reading
or running the writer's or the referee's programs. No failure.

| program | what it did | result |
|---|---|---|
| [`rows.py`](check_theoremZ_B/rows.py) | reads the table of §7: identity, witness, u < c and c − u, whole numbers for every residue of N mod 48 in the class, and one complete labelling per row with N near 20,000 | 82 rows pass |
| [`build.py`](check_theoremZ_B/build.py) | §§1–5 as a program, asserting each claim of cases (b), (c1)–(c3) and checking each labelling of T_b with 0 on v; N near 10¹², and near 20,000 to 7 nodes with the pile written out | all 36,059 trees with at most 13 nodes off the pile (p counted) and 6,000 random larger ones, one N in each class mod 4: 168,332 labellings; the 400 cases left out are all the exception. 74 of the 82 rows were used; the other 8 rest on rows.py |
| [`exception.py`](check_theoremZ_B/exception.py) | every labelling of D(a,b) with 0 on v, to 19 edges | agrees with the divisor rule; all 27 cases with N prime fail |
| [`superdock.py`](check_theoremZ_B/superdock.py) | the construction of §6 | all recursive trees to 9 nodes, every p and v: v holds the largest value; 115,565 labellings with 0 on v |
