# 0 on a named node next to a very large pile of leaves (1 January 2027 UTC)

Brief: [zero anywhere, large trees](briefs/2027-01-01_zero_anywhere_large.md).

*[Referee A](../tools/meet/referee/theoremZ_A.md), 2 Jan: the argument holds. **Proved;** the clean text is [reader B's](proofs/theoremZ_B.md). **Credit to add:** Superdock ([arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Theorem 5.9, Corollary 5.10) has v = p for every tree and large b, and his proof gives v next to p for infinitely many b (the referee's reading). New here: every large b, and exactly which trees fail.*

## Answer first

> **Theorem Z** (**Proved**, see above). *Take any tree, a node p of it and a neighbour v of p, and hang b more leaves at p. For all b from some size on, which depends only on the tree we started from, v can carry 0. The one exception: v has just one neighbour besides p, and the whole tree is two stars joined by v, that is D(a,b) with v in the middle.*

For D(a,b) itself the divisor rule ([README §15](../README.md)) says when v can carry 0. So next to one huge pile, Van Bussel's list of exceptions (2004) is right, and the proof shows **why two stars are alone**:

* Turn the labelling over: p on 0, v on N. A leaf of p then has its number as its length, so the pile takes whatever is left. **All that is needed is a set of numbers for the other nodes that is also the set of their lengths.**
* A node on h with two children can give them y and h−y: each number is the other one's length, with y free. Only a node with an *odd* number of children is left with one child over. That child can take h/2 if h is even.
* If h is odd it needs help, and **any other loose end helps**: a second node with a child over, a path of three edges down, a leaf and a leg at one node, three legs at one node, two children anywhere else.
* In two stars, v has one child over (the middle of the other star), and below that are only leaves of one node. Nothing is left that could help. Then only arithmetic decides.

**What this gives for the aim.** It settles the shape of the exceptional case for v next to the pile, for each fixed tree. Combined with the leaf rule it covers v = p, v next to p, and the far end of a bare path hung at either. **Not reached:** (1) v at distance 2 or more from p; (2) a size linear in the number of nodes off the pile, which the [third case](proofs/few_nonleaves_number_B.md) needs (here the size is exponential); (3) trees with two or many piles; (4) the other two cases. So the theorem for all large trees is open, see §6.

**No counterexample to Van Bussel's conjecture.** *Observation:* exact search over all trees with a pile at p and v any other node (not a leaf, and with no leaf beside it), at any distance from p: D(a,b) is the only tree that fails, for 3 to 6 nodes off the pile with 2 to 14 leaves in it (5 and 6 nodes: to 30), 7 nodes with 2 to 24, 8 nodes with 2 to 16. (p and v count among the nodes off the pile.)

![Two trees with 14 nodes: two stars, where v can not be 0, and the tree with two leaves of p moved onto a path, where it can, with its linear diagram](../figures/zero_anywhere.png)

*Real trees* ([script](../src/figs/zero_anywhere.py)). Left: D(1,10), 13 edges, v fails (divisor rule, and an exact search). Middle and right: the orange path is the help. Turned over (a → 13−a) the nodes off the pile have the numbers 2, 1, 9, 11, and their lengths are 11, 1, 9, 2: the same set.

**Credit.** "A large pile on 0 fills any gaps that the two lists share", and the pairs y, h−y, the halves and the path of three are Folz's (*The Graceful Tree Conjecture for Large Trees*, §9; our [reading](proofs/few_nonleaves_number_B.md), §2). The exceptions and the conjecture are Van Bussel's. Ours: the crossing, the three-leg and leaf-and-leg moves as used here, v on N with c on −1, and the list of kernels. Dumas' Theorem 8.1 does not cover these trees: it asks for many nodes of degree 8 or more.

## Words

| word | meaning | example |
|---|---|---|
| pile | the leaves at p that are not counted in the tree we start from | 8 leaves in the figure |
| turned over | every number a replaced by N−a | p on 0, v on N |
| child, below | seen from p; for v's side: p – v – children of v – … | |
| leg | a child with exactly one child, a leaf | 11 – 12 in the figure |
| self-paid | a set of nodes whose numbers, as a set, are the lengths of their edges upward | 2, 1, 9, 11 |
| unit | one of the small pieces in §2, which can be put back at any node with a large number | two leaves |
| crossing X | two nodes a < b of equal parity, each with one child left: a's child gets (a+b)/2, b's child gets (b−a)/2 | a = 3, b = 9: child of 3 on 6, child of 9 on 3; lengths 3, 6 |
| odd node | a node other than p with an odd number of children | |
| D(a) | on v's side only: v, its one child c, and a leaves at c; p has only leaves | D(1) = v – c – leaf |
| kernel | a tree from which no unit can be taken without falling into a bad class | |

N is the number of edges. "Large" means: at least a fixed share (depending on the starting tree) of N. **"y free"** means: y may be any whole number in some interval of length a fixed share of N, in some fixed remainder class. Then finitely many values are forbidden by clashes with other numbers (two different linear formulas in y agree at most once), so for large N there is always a choice. This is used at every step without mention.

## 1. Set-up

*Leaves of v first.* If v has leaf children, take them all away. If the rest can have v on 0, put the leaves back one by one: each gets the next number up. If the rest is D(a), keep one leaf l: c = y, l = N−y, and the a leaves of c pair up, with c/2 (y even) for an odd one. So from now on **v has no leaf child, and the tree is not D(a)**. If v has no child at all, v on N and everything below p as in §2 is enough.

*Children of p* have number = length, so they are free.

## 2. Units: what can always be put back

Let u have a large number h > 0. Each of these is self-paid, for every h, with y, x free.

| unit at u | numbers | lengths, in the same order |
|---|---|---|
| two leaves | y, h−y | h−y, y |
| leaf l and leg a–b | l = h−y, a = y, b = y/2 | y, h−y, y/2 |
| three legs aᵢ–bᵢ | a₁+a₂+a₃ = h; bᵢ = h−aᵢ₋₁ (i mod 3) | h−aᵢ; h−aᵢ₋₁−aᵢ = aᵢ₊₁ |
| tail 1: path x–a–b | x, h−x, h−2x | h−x, h−2x, x |
| tail 2: x with two legs | x, h−x, h−2x, x/2, x/4 | h−x, h−2x, x, x/2, x/4 |

At p itself: a leaf, a leg (x, x/2), tail 1 (x, x/2, x/4), tail 2 (x; y, x−y; their halves).

**Lemma 1.** *If no unit can be taken away, p has only leaves and v has: no child, or one leaf, or one leg, or two legs.* *Proof.* Take a node u whose children are leaves or have only leaves. No two leaves together: each child is a leaf or a leg, with at most one leaf, not a leaf and a leg, at most two legs. So u has one leaf, one leg or two legs. If u ≠ v, p then u, or u with its leaf, is part of a unit: with one or two legs it is a tail at the node above; with one leaf it is a leg, and we look at the node above it instead. ∎

These last trees with p on 0, v on N: no child, fine. One leaf: N/2. One leg: N/2, N/4. Two legs: y, N−y and halves. So **everything is done if 4 | N.**

## 3. The bad classes

Call a tree *bad for N* if it is

* for N ≡ 2 mod 4: D(a) with a odd;
* for N odd: (B1) a tree whose only odd node is v; (B2) D(a) with a odd; (B3) v with exactly two legs, p with leaves only.

**Lemma 2.** *If the tree is not bad for N, and N is large, then p on 0, v on N, and large self-paid numbers for the rest exist.* *Proof.* Induction on the number of nodes off the pile. If some unit can be taken away and the rest is not bad, do that, and put it back. If there is no unit, Lemma 1 applies: N odd leaves only "no child" (the other three are B1, B2, B3), N ≡ 2 mod 4 all but the leg, which is D(1). Otherwise the tree is a kernel: T = T′ + unit U with T′ bad, whichever unit we take.

*N ≡ 2 mod 4.* T′ = D(a). If a ≥ 3, take instead two leaves of c that do not carry U: what is left is not D, since T is not. So a = 1.

*N odd, T′ in B2.* T has another odd node than v (even if U is put at v: it then brings odd nodes). If a ≥ 3, take two leaves of c as before: what is left has the same odd nodes as T, and is not D; and it is not B3. So a = 1.

*N odd, T′ in B1.* As T is not B1, U is not "two leaves". If T′ has two leaves at one node, neither carrying U, take them: the odd nodes stay, so what is left is bad only if it is B2 or B3, and then T is that tree plus the unit "two leaves", treated there. Otherwise: each node of T′ other than v and p that has children has at least two. A deepest one has only leaves, so exactly two, one of them carrying U. So there is one such node per depth, all on one path, each with one leaf beside the path; and v has one child only. Hence T′ is v – c with c a leaf, and one **chain**: a path from c or from a child of p down to the node u that carries U, with one leaf beside each node above u (or U sits at v or p).

*The chain.* The numbers on the path go down from node to node, y₁ > y₂ > …, with the leaf yᵢ − yᵢ₊₁. So the number of u is free, unless u = c. In the rows "u free" below, c has number (N−y)/2 with y free: u is taken smaller than c, and the chain is put in between. (If the chain starts at a child of p, that is free anyway; then c is the leaf of the row.)

So what remains is a finite list: U at v, c, z (the leaf of D(1)) or at either of the two legs, at p, or at a leaf of the pile. **Each has a row in §7.** ∎

Rows: every formula is a linear system in N and the free numbers, with whole solutions for every remainder of N mod 48 and with room; [`rows.py`](../src/glue/zero_large/rows.py) checks each row in each class, and each can be checked by hand in a minute. *Example,* D(1) and a leg at p (the figure): e = N−2y, f = N−y, c = y, z = y/2. Lengths: e, |e−f| = y, N−c = N−y, c−z = y/2. The same four numbers.

## 4. What is left: N odd

**(B3) Two legs.** Put M = N−2 and p on 0, v on M+1, c₁ on −1. Its leaf gets M−1; c₂ = M with leaf 1. Lengths: v–p M+1, v–c₁ M+2, then M, 1, M−1. The pile takes 2, …, M−2, which are its lengths. Done.

**(B1) v is the only odd node.** Here p on 0, v on N is *impossible*: numbers and lengths have the same sum, number+length of a node has the parity of the node above, so Σ (number of children)·(number), over all nodes but p, would be even; but it is ≡ N.

So again p = 0, v = M+1, and **one child c of v on −1** (M = N−2); lengths M+1 and M+2 are paid, and 1..M is left in both lists. Every node but v has an even number of children, and a child x of c has length x+1. Let c have k children, k even, k ≥ 2. All other nodes with large numbers give pairs to their children, at any parity. Only c's children need help, and one node with two children is enough:

1. *Help outside.* Let e be a child of p with at least two children (e = y free), or another child of v (v has an odd number of children; if there are three or more, e = y is one and its partner gets M+1−y, the others in pairs). Put k/2 children of c on x, …, x+k/2−1 and k/2 on w, …, w+k/2−1 with w = y−x−k/2, and two children of e on x+k/2 and w+k/2. Lengths of the first k: x+1, …, x+k/2 and w+1, …, w+k/2; of the last two: w and x. Good.
2. *Help below c.* Otherwise v has only the child c and p only leaves. The tree is not D(a), so some child g of c has children, at least two. Let t = k/2 and choose two children f, f′ of g, f′ with at most as many children as f. Put the k children of c on g−t, …, g+t−1 (g is one of them), f on g+t and f′ on t. Lengths: g−t+1, …, g+t, then t, then g−t. Good. *Example,* k = 2, g = 30: c's children 29, 30, f = 31, f′ = 1; lengths 30, 31, 1, 29. The number t may be small, so the children of f′ come in twos together with two children of f: with h = g+t and z free, f′ gets z and h−z+t, f gets z−t and h−z; lengths z−t, h−z, h−z+t, z. Good.

The remaining children are paired: y, h−y. ∎ This proves Theorem Z. For even N the class B1 needs nothing special (Lemma 2 with D(a), a even, included).

**Corollary.** With the leaf rule (README §15): for b large, v can carry 0 if v is p, is next to p, or is the far end of a bare path hung at one of these, except in D(a,b) and with a path hung at its middle node.

## 5. Checks

* [`build.py`](../src/glue/zero_large/build.py) is the proof as a program: it takes units away, uses the rows and §4, and checks the finished labelling from scratch. All 2,025 pairs (v's side, p's side) with at most 10 nodes off the pile, one N in each class mod 4: 8,100 cases, 7,988 labelled, the other 112 are two stars. Also 1,500 random trees with up to 40 nodes on each side: 1,479 labelled, 21 two stars. It stops with an error if a kernel has no row; that never happened.
* A separate check of all numbers and lengths one by one, N near 20,000, to 8 nodes off the pile: 1,188 labellings, all right (scratch run, not in the repository).
* [`pile.py`](../src/glue/zero_large/pile.py): the exact search in the answer above. It knows nothing of the proof.
* **The [small-case scan](zero_anywhere_scan.md)**, made separately, reaches further (up to 7 nodes besides p, every pile to 40 leaves) and agrees in two points the proof predicts. (1) It looked for p on N with v next to p, at N of both parities: three trees miss it at one of them. They are v with one leaf, v with three leaves, and v with one leaf where p also has a child with two leaves: in each v is the only odd node, which is class B1, where §4 shows p on N is impossible for odd N. (2) It found that numbers near 0 and N alone are not enough: p – v – a – b with two leaves at b needs a number near N/2. Here that tree is the row "D(1), z, two leaves": a = x, b = N−x, leaves N−2x and (N−x)/2. The numbers in this proof are spread over 0..N on purpose.
* [`kernel.py`](../src/glue/zero_large/kernel.py) found eight of the harder rows. No step is machine-only. All: [`run.sh`](../src/glue/zero_large/run.sh).

## 6. The map: who gets 0 in the three cases

| case | who gets 0 as written | can a named v get it? |
|---|---|---|
| few leaves ([Theorem L](proofs/long_stretches_number_B.md)) | the first place of the outer opening: an inner node of an *auxiliary path* (§6.3, squares), so some node of degree 2 in a long stretch | Not as written. The principal nodes get places from P₀ > h² on (§6.4). Needed: a new start of the outer opening with v on place 0 of X and a neighbour on place 0 of Y, and (I1), (I4), the width (W1) proved again for it. Lemma O stands in the way, nothing after it (wrong, 2 Jan: the inner opening had to change too, see [few leaves](zero_few_leaves.md) §5) |
| middle ([Theorem](proofs/middle_case_B.md)) | route A: a busy node (the first feeder). Route B: the middle node q₃ of a path of five, not busy. Route C: the first node of a path | E, the nodes given in advance, only get *low* numbers (item 6: at most 20jΛ′), not 0. Needed: a start for [Lemma O2](proofs/opening_B.md) with v on left 0 and a neighbour on right 0. This looks the easiest to change: everything after the opening uses only items 1 to 8. Dumas does this for his trees: the four longest edges at the root, after removing leaves at v |
| few non-leaves ([Theorem F](proofs/few_nonleaves_number_B.md)), one pile | the pile node | **Yes for v = p; v next to p: Theorem Z, without the linear size** |
| same, two piles | one of the two pile nodes | The reduction of §3.1 there contracts the two pile nodes; a third node on 0 needs one more case |
| same, many piles | a site u, with w on P and x on 1 (Folz's path u, w, x) | u must have spare leaves (it pays the deficits below 2²⁰). For a v without leaves these must be paid from elsewhere |

*Folz and Long, looked at again for a chosen node:* a word search of both papers (every vertex, given vertex, rotatable, Van Bussel, label 0) finds no such statement. Not a full reading.

**Why distance 2 from p is harder.** With p on 0 the path p, q₁, q₂, … gets M+1, −1, M+2, −2, …, and v must be the last. Nodes on −i give children x the length x+i, as c did in §4, and now there are several. For v at distance 2 with one child c there is a clean start: v on −1, q₁ on M+1, c on M+2; one of the two large numbers is even. I did not finish the list of kernels. The exact search sees no exception there.

**Next, in this order:** (1) the start for Lemma O2 with a named v; (2) distance 2 and more, same method; (3) Theorem Z with a linear size, by Folz's paths (§2 of Theorem F) below v instead of units.

## Guess against result

| guess before running | result |
|---|---|
| in the few-leaves and middle cases a named v costs an extra start | that is where it stands; not proved |
| easiest: v the pile node, then v next to it | yes, and v next to it is the case that holds all the arithmetic |
| everything outside D(a,b) has a free edge that breaks the divisor condition | right for v next to p; the help is a second node with a child over, or any other pair |
| no counterexample | none |

## 7. The rows

p on 0, v on N. A shape lists children in brackets; the pile is left out. x, y, q are free (in a fitting remainder class); X as in Words, X(a,b) is the number of a's child. "u free": see the chain in §3.

**N odd**

| bad tree T′, place | unit | shape | numbers |
|---|---|---|---|
| v – leaf; at v | leaf+leg | `v(c l a(b))` | a=y, c=(N-y)/2, b=(N+y)/2, l=N-y |
| v – leaf; at v | 3 legs | `v(c a1(b1) a2(b2) a3(b3))` | a1=y, a2=N-y, b2=a2/2, a3=x, c=N-x, b1=X(a1,a3), b3=X(a3,a1) |
| v – leaf; at v | tail 1 | `v(c t(a(b)))` | t=y, a=y/2, b=y/4, c=N-y |
| v – leaf; at v | tail 2 | `v(c t(a(b) d(e)))` | t=y, c=N-y, a=x, d=y-x, b=x/2, e=(y-x)/2 |
| v – leaf; at c | leaf+leg | `v(c(l a(b)))` | a=y, c=(N-y)/2, b=(N+y)/2, l=c-y |
| v – leaf; at c | 3 legs | `v(c(a1(b1) a2(b2) a3(b3)))` | a1=y, c=(N-y)/2, b1=(N+y)/2, a2=c-y, a3=c/2, b2=X(a2,a3), b3=X(a3,a2) |
| v – leaf; at c | tail 1 | `v(c(t(a(b))))` | c=y, t=2·y, a=N-y, b=N-3·y |
| v – leaf; at c | tail 2 | `v(c(t(a(b) d(e))))` | a=y, c=(N-y)/2, b=(N+y)/2, t=c/2, d=t-y, e=d/2 |
| v – leaf; u free | leaf+leg | `v(c) p(u(l a(b)))` | u=x, a=y, l=x-y, c=(N-y)/2, b=(N+y)/2 |
| v – leaf; u free | 3 legs | `v(c) p(u(a1(b1) a2(b2) a3(b3)))` | u=x, a1=y, c=(N-y)/2, b1=(N+y)/2, a2=x-y, a3=x/2, b2=X(a2,a3), b3=X(a3,a2) |
| v – leaf; u free | tail 1 | `v(c) p(u(t(a(b))))` | a=y, u=4·y, t=2·y, c=(N-y)/2, b=(N+y)/2 |
| v – leaf; u free | tail 2 | `v(c) p(u(t(a(b) d(e))))` | a=y, t=x, u=2·x, d=x-y, e=d/2, c=(N-y)/2, b=(N+y)/2 |
| v – leaf; at p | leg | `v(c) p(e(f))` | e=y, c=(N-y)/2, f=(N+y)/2 |
| v – leaf; at p | tail 1 | `v(c) p(e(f(g)))` | f=y, e=2·y, c=(N-y)/2, g=(N+y)/2 |
| v – leaf; at p | tail 2 | `v(c) p(e(f(g) h(i)))` | f=y, e=x, h=x-y, i=h/2, c=(N-y)/2, g=(N+y)/2 |
| D(1); v | 2 leaves | `v(c(z) l k)` | c=y, l=(N-y)/2, z=(N+y)/2, k=N-y |
| D(1); v | leaf+leg | `v(c(z) a(b) l)` | l=y, c=(2·N-y)/3, z=(N+y)/3, a=N-y, b=(N-2·y)/3 |
| D(1); v | 3 legs | `v(c1(z1) c2(z2) c3(z3) c4(z4))` | c1=y, c2=N-y, c3=x, c4=N-x, z2=c2/2, z4=c4/2, z1=X(c1,c3), z3=X(c3,c1) |
| D(1); v | tail 1 | `v(c(z) t(a(b)))` | t=y, c=N-y, a=y/2, z=X(c,a), b=X(a,c) |
| D(1); v | tail 2 | `v(c(z) t(a(b) d(e)))` | d=x, c=N-2·x, z=2·x, t=N-x, a=4·x-N, b=5·x-2·N, e=x/2 |
| D(1); c | leaf+leg | `v(c(z l a(b)))` | c=x, a=N-x, b=N-2·x, z=y, l=x-y |
| D(1); c | 3 legs | `v(c(z a1(b1) a2(b2) a3(b3)))` | a1=y, c=(N-y)/2, b1=(N+y)/2, z=c-y, a2=x, a3=c-x, b2=x/2, b3=a3/2 |
| D(1); c | tail 1 | `v(c(z t(a(b))))` | t=2·y, a=y, c=(N-y)/2, b=(N+y)/2, z=c-t |
| D(1); c | tail 2 | `v(c(z t(a(b) d(e))))` | a=y, t=x, d=x-y, e=d/2, c=(N-y)/2, b=(N+y)/2, z=c-x |
| D(1); z | 2 leaves | `v(c(z(l k)))` | c=x, z=N-x, l=N-2·x, k=z/2 |
| D(1); z | leaf+leg | `v(c(z(l a(b))))` | c=x, z=N-x, l=N-2·x, a=z/2, b=z/4 |
| D(1); z | 3 legs | `v(c(z(a1(b1) a2(b2) a3(b3))))` | c=x, z=N-x, a1=N-2·x, a2=y, a3=z-y, b3=a3/2, b1=X(a1,a2), b2=X(a2,a1) |
| D(1); z | tail 1 | `v(c(z(t(a(b)))))` | b=y, c=N-2·y, z=N-y, t=2·y, a=3·y-N |
| D(1); z | tail 2 | `v(c(z(t(a(b) d(e)))))` | c=y, z=N-y, t=(N-y)/2, a=N-3·y, b=N-2·y, d=(5·y-N)/2, e=d/2 |
| D(1); p | leg | `v(c(z)) p(e(f))` | e=N-2·y, c=y, f=N-y, z=y/2 |
| D(1); p | tail 1 | `v(c(z)) p(e(f(g)))` | f=y, e=2·y, c=(N-y)/2, g=(N+y)/2, z=c/2 |
| D(1); p | tail 2 | `v(c(z)) p(e(f(g) h(i)))` | f=y, e=x, h=x-y, i=h/2, c=(N-y)/2, g=(N+y)/2, z=c/2 |
| D(1); pile leaf | 2 leaves | `v(c(z)) p(e(f h))` | c=y, e=(N-3·y)/2, f=N-y, h=(N+y)/2, z=2·y |
| D(1); pile leaf | leaf+leg | `v(c(z)) p(e(l f(g)))` | f=y, e=x, l=x-y, c=(N-y)/2, g=(N+y)/2, z=c/2 |
| D(1); pile leaf | 3 legs | `v(c(z)) p(u(a1(b1) a2(b2) a3(b3)))` | u=x, a1=y, c=(N-y)/2, z=c/2, b1=(N+y)/2, a2=x-y, a3=x/2, b2=X(a2,a3), b3=X(a3,a2) |
| D(1); pile leaf | tail 1 | `v(c(z)) p(u(t(a(b))))` | a=y, u=4·y, t=2·y, c=(N-y)/2, z=c/2, b=(N+y)/2 |
| D(1); pile leaf | tail 2 | `v(c(z)) p(u(t(a(b) d(e))))` | a=y, t=x, u=2·x, d=x-y, e=d/2, c=(N-y)/2, z=c/2, b=(N+y)/2 |
| two legs; v | 2 leaves | `v(c1(z1) c2(z2) l k)` | c1=y, l=N-y, c2=x, k=N-x, z1=y/2, z2=x/2 |
| two legs; v | leaf+leg | `v(c1(z1) c2(z2) c3(z3) l)` | c1=y, l=N-y, c2=x, c3=N-x, z3=c3/2, z1=X(c1,c2), z2=X(c2,c1) |
| two legs; v | 3 legs | `v(c1(z1) c2(z2) c3(z3) c4(z4) c5(z5))` | c1=y, c2=N-y, c3=x, c4=N-x, z2=X(c2,c4), z4=X(c4,c2), c5=(N-y)/2, z1=(N+y)/2, z3=X(c3,c5), z5=X(c5,c3) |
| two legs; v | tail 1 | `v(c1(z1) c2(z2) t(a(b)))` | c1=y, c2=N-y, t=(N-y)/2, z1=(N+y)/2, a=X(t,c2), z2=X(c2,t), b=a/2 |
| two legs; v | tail 2 | `v(c1(z1) c2(z2) t(a(b) d(e)))` | c1=y, c2=N-y, t=(N-y)/2, z1=(N+y)/2, a=x, d=t-x, z2=X(c2,a), b=X(a,c2), e=d/2 |
| two legs; c | 2 leaves | `v(c1(z k l) c2(w))` | w=y, c1=N-2·y, z=2·y, k=N-3·y, l=2·N-4·y, c2=4·y-N |
| two legs; c | leaf+leg | `v(c1(z l a(b)) c2(w))` | c1=y, c2=N-y, a=x, l=y-x, z=y/2, w=X(c2,a), b=X(a,c2) |
| two legs; c | 3 legs | `v(c1(z a1(b1) a2(b2) a3(b3)) c2(w))` | c1=y, c2=N-y, w=c2/2, a1=x, z=y-x, a2=q, a3=y-q, b3=a3/2, b1=X(a1,a2), b2=X(a2,a1) |
| two legs; c | tail 1 | `v(c1(z t(a(b))) c2(w))` | c1=y, c2=N-y, w=c2/2, t=x, z=y-x, a=x/2, b=x/4 |
| two legs; c | tail 2 | `v(c1(z t(a(b) d(e))) c2(w))` | c1=y, c2=N-y, w=c2/2, t=x, z=y-x, a=q, d=x-q, b=q/2, e=d/2 |
| two legs; z | 2 leaves | `v(c1(z(l k)) c2(w))` | c2=y, c1=2·y, z=N-2·y, l=N-4·y, k=N-y, w=y/2 |
| two legs; z | leaf+leg | `v(c1(z(l a(b))) c2(w))` | c1=y, c2=N-y, w=c2/2, a=x, z=(y-x)/2, b=(y+x)/2, l=z-x |
| two legs; z | 3 legs | `v(c1(z(a1(b1) a2(b2) a3(b3))) c2(w))` | c1=y, c2=N-y, w=c2/2, a1=x, z=(y-x)/2, b1=(y+x)/2, a2=z-x, a3=z/2, b2=X(a2,a3), b3=X(a3,a2) |
| two legs; z | tail 1 | `v(c1(z(t(a(b)))) c2(w))` | a=y, c1=8·y, z=4·y, t=2·y, c2=N-8·y, w=X(c2,a), b=X(a,c2) |
| two legs; z | tail 2 | `v(c1(z(t(a(b) d(e)))) c2(w))` | t=y, z=2·y, c1=4·y, c2=N-4·y, a=x, d=y-x, e=d/2, w=X(c2,a), b=X(a,c2) |
| two legs; p | leg | `v(c1(z1) c2(z2)) p(e(f))` | e=x, c1=y, c2=N-y, z2=c2/2, z1=X(c1,e), f=X(e,c1) |
| two legs; p | tail 1 | `v(c1(z1) c2(z2)) p(e(f(g)))` | e=x, c1=y, c2=N-y, z2=c2/2, z1=X(c1,e), f=X(e,c1), g=f/2 |
| two legs; p | tail 2 | `v(c1(z1) c2(z2)) p(e(f(g) h(i)))` | e=x, f=q, h=x-q, i=h/2, c1=y, c2=N-y, z2=c2/2, z1=X(c1,f), g=X(f,c1) |
| two legs; pile leaf | 2 leaves | `v(c1(z1) c2(z2)) p(e(f h))` | f=y, h=x, c1=N-y, c2=N-x, e=x+y-N, z1=c1/2, z2=c2/2 |
| two legs; pile leaf | leaf+leg | `v(c1(z1) c2(z2)) p(e(l f(g)))` | e=x, f=q, l=x-q, c1=y, c2=N-y, z2=c2/2, z1=X(c1,f), g=X(f,c1) |
| two legs; pile leaf | 3 legs | `v(c1(z1) c2(z2)) p(u(a1(b1) a2(b2) a3(b3)))` | u=x, a1=q, a2=x-q, a3=x/2, c1=y, c2=N-y, z2=c2/2, z1=X(c1,a1), b1=X(a1,c1), b2=X(a2,a3), b3=X(a3,a2) |
| two legs; pile leaf | tail 1 | `v(c1(z1) c2(z2)) p(u(t(a(b))))` | a=q, t=2·q, u=4·q, c1=y, c2=N-y, z2=c2/2, z1=X(c1,a), b=X(a,c1) |
| two legs; pile leaf | tail 2 | `v(c1(z1) c2(z2)) p(u(t(a(b) d(e))))` | a=q, t=x, u=2·x, d=x-q, e=d/2, c1=y, c2=N-y, z2=c2/2, z1=X(c1,a), b=X(a,c1) |

**N ≡ 2 mod 4**

| bad tree T′, place | unit | shape | numbers |
|---|---|---|---|
| D(1); v | 2 leaves | `v(c(z) l k)` | c=y, l=N-y, k=N/2, z=y/2 |
| D(1); v | leaf+leg | `v(c(z) a(b) l)` | l=N/2, c=y, a=N-y, z=y/2, b=a/2 |
| D(1); v | 3 legs | `v(c1(z1) c2(z2) c3(z3) c4(z4))` | c1=y, c2=N-y, c3=x, c4=N-x, z1=y/2, z2=c2/2, z3=x/2, z4=c4/2 |
| D(1); v | tail 1 | `v(c(z) t(a(b)))` | t=y, a=y/2, b=y/4, c=N-y, z=c/2 |
| D(1); v | tail 2 | `v(c(z) t(a(b) d(e)))` | t=y, c=N-y, z=c/2, a=x, d=y-x, b=x/2, e=d/2 |
| D(1); c | leaf+leg | `v(c(z l a(b)))` | c=x, a=N-x, b=N-2·x, z=y, l=x-y |
| D(1); c | 3 legs | `v(c(z a1(b1) a2(b2) a3(b3)))` | c=x, a1=N-x, b1=N-2·x, a2=y, a3=x-y, b2=y/2, b3=a3/2, z=x/2 |
| D(1); c | tail 1 | `v(c(z t(a(b))))` | c=x, t=N-x, a=N-2·x, b=a/2, z=x/2 |
| D(1); c | tail 2 | `v(c(z t(a(b) d(e))))` | c=x, t=N-x, a=N-2·x, b=a/2, d=t/2, e=t/4, z=x/2 |
| D(1); z | 2 leaves | `v(c(z(l k)))` | c=x, z=N-x, l=N-2·x, k=z/2 |
| D(1); z | leaf+leg | `v(c(z(l a(b))))` | c=x, z=N-x, l=N-2·x, a=z/2, b=z/4 |
| D(1); z | 3 legs | `v(c(z(a1(b1) a2(b2) a3(b3))))` | c=x, z=N-x, a1=N-2·x, b1=a1/2, a2=y, a3=z-y, b2=y/2, b3=a3/2 |
| D(1); z | tail 1 | `v(c(z(t(a(b)))))` | c=x, z=N-x, t=N-2·x, a=t/2, b=t/4 |
| D(1); z | tail 2 | `v(c(z(t(a(b) d(e)))))` | c=x, z=N-x, t=N-2·x, a=y, d=t-y, b=y/2, e=d/2 |
| D(1); p | leg | `v(c(z)) p(e(f))` | e=N-2·y, c=y, f=N-y, z=y/2 |
| D(1); p | tail 1 | `v(c(z)) p(e(f(g)))` | e=N-2·y, c=y, f=N-y, z=y/2, g=f/2 |
| D(1); p | tail 2 | `v(c(z)) p(e(f(g) h(i)))` | c=y, e=(N-3·y)/2, f=N-y, h=(N+y)/2, z=2·y, g=f/2, i=h/2 |
| D(1); pile leaf | 2 leaves | `v(c(z)) p(e(f h))` | c=y, e=(N-3·y)/2, f=N-y, h=(N+y)/2, z=2·y |
| D(1); pile leaf | leaf+leg | `v(c(z)) p(e(l f(g)))` | c=y, e=(N-3·y)/2, f=N-y, l=(N+y)/2, z=2·y, g=f/2 |
| D(1); pile leaf | 3 legs | `v(c(z)) p(u(a1(b1) a2(b2) a3(b3)))` | c=y, z=y/2, u=N-2·y, a1=N-y, b1=a1/2, a2=x, a3=u-x, b2=x/2, b3=a3/2 |
| D(1); pile leaf | tail 1 | `v(c(z)) p(u(t(a(b))))` | c=y, z=y/2, u=N-2·y, t=N-y, a=t/2, b=t/4 |
| D(1); pile leaf | tail 2 | `v(c(z)) p(u(t(a(b) d(e))))` | c=y, z=y/2, u=N-2·y, t=N-y, a=x, d=t-x, b=x/2, e=d/2 |
