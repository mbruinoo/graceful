# One giant pile: a linear size next to it, and at distance two or more (2 January 2027)

Brief: [one giant pile](briefs/2027-01-02_one_giant_pile.md). Before this: [Theorem Z](proofs/theoremZ_B.md) (v next to p, fixed rest),
[distance two and more](zero_distance_finish.md), [Theorem F](proofs/few_nonleaves_number_B.md). Programs: [`src/glue/one_pile/`](../src/glue/one_pile/) (`run.sh`, 2 minutes).

## 0. Result

The pile is the set of leaves hung at one node p; the *rest* is the tree without them, s nodes.

> **Theorem 1 (v next to p, linear size).** *There is a constant H: if p has at least H·s leaves, every neighbour v of p that is no leaf can carry 0,
> unless the tree is two stars D(a, b) joined at v.* Theorem Z had a size that depends on the rest in an unknown way.

> **Theorem 2 (v at distance two or more).** *There is a constant H: let v be no leaf, at distance at least two from p, and let p have at least H·s
> leaves. If the other branches at p contain at least t independent absorbers, v can carry 0. Here t is the number of top nodes left open (§4), at most
> the number of nodes on the way from p to v plus the number of branches at them.* The smallest absorber is a bare path of 4 nodes hung at p.

So for every tree and every v that is no leaf, at distance two or more: hang t paths of 4 nodes at p, and *every* large pile works, with no exception. If t = 0
nothing need be hung.

**Status.** **Theorems 1 and 2 are Proved in [reader B's version](proofs/theoremOP_B.md); read that one.** (Together: Theorem OP. [Referee A](../tools/meet/referee/theoremOP_A.md), 2 Jan: both stand once Lemma 1, false as written, is mended; the mends are outlines so far.) A complete argument by one author; the word Proved is not used. The step to read first is Lemma 1 (§2), given as a list of changes to the
proof of Theorem F. Lemmas 2 to 4 and both theorems were also run as programs on random trees (rest to 299 nodes, every N mod 12), each labelling tested from its
edges; these runs use very large N and do not test the constant H.

> **Observation.** For every rest with at most 9 nodes and every v that is no leaf, at distance two or more, v can carry 0 for each of the twelve sizes
> N = 16,000,080, …, 16,000,091 (11,484 cases). No exception showed.

So **no family outside the exceptions was found to fail.** The full aim of the brief (v anywhere) is open for trees with few absorbers: §6.

**The exceptions when the smaller star is small.** By the [divisor rule](../README.md) (README §15), for fixed a and large b the middle of D(a, b), with
m = a+b+2 edges, carries 0 exactly when some k from 2 to a+2 divides m, with a−k even or m/k even. For a = 1: 3 or 4 divides m. For a = 2: m is even. For every a it fails at
all large primes m.

![a tree of Theorem 2 with a graceful labelling](../figures/zero_one_pile.png)

*A real tree of Theorem 2, 22 edges, v at distance two. The orange top node has the number 21 counted from p, and one leaf; alone that leaf would need half of 21.
The green path of 4 nodes at p is the absorber: orange and green together have distances from p 3, 4, 7, 10, 17 and edge lengths 3, 4, 7, 10, 17.*

**Method and credit.** p on 0 and "the pile takes what is left": P. Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), Corollary 5.10. Pairs, halves,
paths of three: F. Folz, §9, as on our pages. Long paths with debts and the constants: [Theorem F](proofs/few_nonleaves_number_B.md). The units, the 82 rows and the
cases with one odd node: [Theorem Z](proofs/theoremZ_B.md). The start bottom/top for larger distance: [zero, few nodes that are not leaves](zero_few_nonleaves.md). New
here: Lemmas 2 to 4. The conjecture on which nodes carry 0 is Van Bussel's (2004).
**Prior work.** Nothing beyond the sources named in the brief was known to us; for this page no paper was opened and no search was made.

## 1. Words

Numbers are counted from p: p has 0, other nodes may be negative, and a pile leaf with number x > 0 has an edge of length x. Every node is seen from p; its *kids* are its
neighbours away from p.

| word | meaning | example |
|---|---|---|
| self-paid | a set of nodes whose numbers are, as a set, the lengths of the edges to their parents | y, h−y below h |
| odd node, even node | odd or even number of kids | a leaf is even |
| even branch | a branch in which every node is even | a leaf; a star with 2 leaves |
| deep branch | it has an odd node at distance ≥ 2 from its root | bare path of 4 nodes |
| shallow branch | neither: below its root only even branches and *legs* | |
| leg (here) | a node with an odd number of even branches and nothing else | node with one leaf |
| head | a node with a large number G, no condition on its remainders | a top node |
| single | a node z whose edge has length G−z for a head G, where neither is paid yet: the number z has no length, the length G−z no number | the orange leaf |
| content of a head | what is left of its branches after closing what closes alone (§4): nothing, one even branch (1), one leg (P), two legs (2) | |
| absorber | (u, m, w): w odd with nothing odd below it, m its parent, u the parent of m, all in a branch at p away from v | on y–m–w–l: u = y |
| independent | the m are different, and no m is a u of another | |

## 2. Linear size with many starting nodes

Δ is a large fixed power of 2. Call a number *round* if it is a multiple of Δ.

**Lemma 1.** *There are constants Λ, c > 0 as follows. Given a forest with s nodes in all, whose roots have different round numbers, one of them 0 and the others at least
c·N, with N ≥ Λs, and at most 20s forbidden numbers of size at least cN. Then the other nodes can get different numbers, none forbidden, self-paid, each a multiple of Δ/2⁵⁵.
A root number may be fixed during the process, after numbers in other trees are known.*

*Proof: changes to [Theorem F, Lemma 1](proofs/few_nonleaves_number_B.md#2-one-node-with-nearly-all-leaves).* There one root has 0; paths of 14 nodes are cut off, each joined to a
number H by a *connection* of 7 new nodes that pays one debt; the heads H and debts x come from cuts x, h−x, h−2x.

1. *Paths of any tree go into one list,* ordered by weight as there. A connection may start at any marked node, and a head may be used in any tree: both are numbers. For a start
   p > 5000F the formula with ϵ = −1 is used and v is chosen so that x = p−3v−2d lies in (1600F, 8400F).
2. *Paths of 17 nodes,* with two ways to fill them: 7 nodes of the connection, head, cuts at places 9, 11, 13, and a path of three; or connection, path of three, head, cuts at places 12, 14, 16. So for
   any one place k there is a filling in which k is no cut node x. Short forests have height at most 51.
3. *First head.* If some tree has a downward path of 20 nodes from its root, begin there: with a₁ = 10⁴F at the root 0, or with H₀ = ρ at a root ρ. If there is none, all trees are short forests.
4. *Order.* First the cut numbers x_j, from light to heavy, with the forests below them. These are the only small numbers; everything else is at least 3⁻⁵¹F and is chosen later, where there is room for
   many times s choices because F = 2²⁰⁰s. Then root numbers and everything below them, tree by tree from the top; connections as soon as their start is known.
5. The counting in §2.6 there has the same slopes; the ratios 2^a to avoid now have |a| ≤ 80, and the forbidden numbers add 20s excluded values. All counts are linear in s. ∎

*Not optimised;* H is a power of 2 in the hundreds.

In what follows gadgets cut a tree at some edges: a node gets a prescribed round number and becomes a new root, or a number that is not round and becomes a head with only even branches
below. For a node m whose two lowest kids get numbers by Lemma 2, the filling in step 2 is chosen so that m is not below a cut node; each tree has at most one such m.

## 3. Even branches close at any number

**Lemma 2.** *Two even branches at a head G close: numbers can be given so that they are self-paid. So does every even number of even branches.*

*Proof.* If one is a leaf or a star, its root gets G−y and the other root y, with y round. Lengths y and G−y. The leaves of the star lie in pairs x, (G−y)−x. Below y use Lemma 1.

Otherwise take in the first branch A a lowest node w that is no leaf. Its kids are leaves, an even number. Its parent m has another kid w*, which is a leaf or such a star. Give the root of
A a round y and number A without the branches w and w*. Now choose w between m/8 and m/4 with y′ = G−y−w round, and put

w* = m−w, the root of the second branch y′, two leaves of w on l = G−y and l′ = G−y′.

Lengths: the two roots G−y = l and G−y′ = l′; w and w* have m−w = w* and w; l and l′ have l−w = y′ and l′−w = y. The same set. Other leaves of w and w* lie in pairs; the rest of the second branch
by Lemma 1. ∎

## 4. Heads

**Lemma 3 (a deep branch pays for one single).** *Let A be a tree with a round number on its root, w an odd node in it with nothing odd below, m the parent, u the parent of m. Let z be a single at
a head G, outside what hangs below m. If z > 0 is not too large (2z+u < G), put*

**m = z+u, w = G−z, one kid of w on l = G−2z−u.**

*The lengths are m−u = z, |m−w| = l, |w−l| = m and, at the single, G−z = w.* So z, m, w, l are self-paid. The other kids of w, and those of l, are even sets of even branches: Lemma 2. Choose z
with z+u round; then everything else below m is numbered by Lemma 1. ∎

*A deep branch at a head closes alone.* Its root y is the single, z = y. If u = y and m is even, one kid e of m is left over and its half would be y again. Then take m freely between y and 2y, e = m−y,
w = G−y, l = G−y−m: lengths G−y = w, m−y = e, |m−w| = l, m−e = y, |w−l| = m.

**Content.** At a head, these close alone, by Theorem Z §2 (with Lemma 2 for the even branches hung on): two even branches; an even branch and a leg; three legs; a node with one leg left over; a
node with two legs left over. What remains at a head without a deep branch is nothing, 1, P or 2. A branch whose own content is 1, P, 2, nothing counts as a leg, a path of three, a node with two legs, an even branch.

**Lemma 4.** *If one of the branches at a head G is deep, all branches at G close, for every G.*

*Proof.* Let A be deep with root y; other deep branches close alone. Content nothing: Lemma 3. Content 1: y and G−y. Content P, a leg a–b: a = G−y, b = z a round single at a, and Lemma 3 with
(z, a) in A. Content 2, legs a₁–b₁, a₂–b₂: y = (G−a₁)/2, b₁ = (G+a₁)/2, a₂ = G−a₁, and b₂ a round single at a₂, paid by A; lengths G−a₁ = a₂, |a₁−b₁| = y, G−a₂ = a₁, G−y = b₁. ∎

**Lemma 5 (an open head leaves one single).** *Content 1, P or 2 at a head can be numbered so that one single is left.*

*Proof.* 1: the root z. P: a = z even, b = z/2. 2: a₁ even, b₁ = a₁/2, a₂ = G−a₁; then b₂ is a single at the head a₂. ∎

## 5. The two theorems

**Theorem 1.** Take v on N and peel the leaves of v (Theorem Z §1). At v: a deep branch among its branches closes everything (Lemma 4); the branches at p get round numbers and close by Lemma 1. Otherwise v has
content nothing (done), 1, P or 2. If a branch at p has an odd node w at distance at least three from p, it is an absorber: Lemmas 5 and 3. What is left has only shallow branches at p and at v. Now Theorem Z's
induction is read with "even branch" for "leaf" and "leg" as above. Its chains (case c3, k ≥ 1) carry an odd node at distance ≥ 2 inside a branch, so they do not occur. So either the content of v closes at N,
or a tree that is bad for N carries one more unit and one of the 82 rows numbers the kernel, or the tree itself is bad.

* *Rows.* The numbers of a row are fixed shares of N. What is hung on is an even number of even branches at each node: Lemma 2. If D(1) has anything below the leaf of c, that is a unit there.
* *Bad itself.* D(a) with leaves only is the exception. Two bare legs at v with N odd: Theorem Z §4, B3. Only v odd and N odd: Theorem Z §4, B1. There v is on M+1 and one kid c on −1, the kids of c (and two more nodes) lie in two
  blocks of consecutive numbers that pay for each other. The blocks are at most s long, so there is room; they are placed first, and all nodes in them have even sets of even branches: Lemma 2. ∎

**Theorem 2.** *The start.* Let p = q₀, q₁, …, q_L = v, L ≥ 2. Put q₂, q₄, … on −1, −2, …, −r: bottom nodes. All their kids, and q₁, are *top nodes*: they get the t₀ consecutive numbers N−r−t₀+1, …, N−r, in the order q₁, kids of q₂ with
q₃ last, kids of q₄ with q₅ last, and so on. The edges between bottom and top nodes, p included, have the lengths N−r−t₀+1, …, N, each once. So the top numbers and the lengths N−r+1, …, N are paid. If L is even, v is on −r, the
smallest number; if L is odd, v is on N−r, the largest. Turned over or shifted, v carries 0 once all other nodes are self-paid. The pile takes the free numbers from 1 to N−r.

*The heads.* The top nodes are heads. Close those with a deep branch (Lemma 4) and those without content. Let t be the number of the others; at each leave one single z (Lemma 5), with z between N/20 and N/10.
Number the other branches at p by Lemma 1 from the top down, with root numbers that are small against N; for each single use one absorber (Lemma 3). When its u has a number, choose z with z+u round. *Size:* u is a small number
or lies strictly below another m; being no m itself it gets at most two thirds of that m (a pair, a half, or the first nodes of a connection), so by induction u ≤ N/4, and 2z+u < G. ∎

**Corollary.** *Bare paths of at least 4 nodes at p are absorbers, one each.* So for every tree with v at distance two or more, no leaf, t such paths at p are enough.

## 6. What is left for v anywhere

**Exactly this:** v at distance at least two, at least one top node open, and fewer absorbers in the other branches at p than open top nodes. Every other tree is done, at linear size. In particular:

* *No odd node away from the way, wrong parity.* Example: p–q₁–v–c with a star c with two leaves closes, since c has content nothing; if c has one leaf, the number of c must be even. In any graceful labelling the
  numbers of the nodes with an even number of neighbours add to an even number, so a repair must move such a node. The small cases do it with the numbers 1, 2, −1 on the way.
* *Long bare way.* From v downwards the lengths N, N−1, … force the order of the start, unless v is on the smallest number and has a kid on a lower top number than the way has. So a long bare way is no help by itself. With v on −1, the
  way through N−1 (or another top number), then 1, the rest of the way is free again; the debt 1 then needs its own payment. This was not carried out.
* *Two even branches at two heads with odd numbers* close if one of them contains a star: y = (G−w)/2, y′ = (G′−w)/2, l = (G+w)/2, l′ = (G′+w)/2. Two single leaves do not: the needed number (G+G′)/2 is a top number. Two such heads are therefore
  really different from one.

**What a fixed rest needs.** By §§3 and 4, for a fixed rest only the contents 1, P, 2, the order of the top nodes and N mod 12 matter. That is a much shorter list than the trees themselves, but the length of the way is unbounded.

## 7. My own lead

*A deep branch at one top node often serves another top node too.* [`deeprows.py`](../src/glue/one_pile/deeprows.py) searches identities for a deep branch on g and one open branch on h, asking that the upper nodes be divisible by 4 (so that what hangs there
closes). For an open even branch on h: found for all 144 pairs (g, h) mod 12 if the parent m of w has a further kid, or w is one step deeper; for the path y–m–w–l 54 pairs are not reached. For an open leg on h: found for all pairs in the three
shapes tried. These are machine searches mod 12, not an argument. If it holds in general, *one* odd node in a deep place removes one open head wherever it is, and what is left is trees whose branches are all shallow: caterpillar-like trees around the way.

## 8. What was checked

| what | program | result |
|---|---|---|
| Lemmas 2 to 4: random sets of branches, 3,000 sets, all G mod 12 | `close.py 3000` | 27,228 closed and tested; 8,772 stop with one content and no deep branch; none fails otherwise |
| Theorem 1, rows with even branches hung on | `near.py 5 1` | all 82 rows, 1,715 labellings |
| Theorem 1, only v odd, N odd | `near.py 5 1` | 185 labellings |
| Theorem 2, random trees, distance 2 to 7, rest to 299 nodes | `far.py 300 1` | 3,348 built and tested, 5,316 absorbers used; 252 have too few absorbers |
| the same with v next to p | `far.py 100 2 1` | 1,200 built and tested |
| all rests with 4 to 9 nodes, distance ≥ 2, 12 sizes each | `small.py n` | 12+60+228+780+2,520+7,884 cases, all found |

The programs use numbers of thousands of digits with random free choices, so they test the identities, the case lists and the remainders, not Lemma 1. In `small.py` the sizes are the twelve N named above only. The
[closing program](../src/glue/zero_finish/closeup.cpp) is from an earlier unit.

*Weak points for a referee:* Lemma 1, steps 1 and 4 (one list for many trees; order of choices); the reading of Theorem Z's induction with even branches for leaves; in Theorem 2 the bound u ≤ N/4.

## 9. Guess against result

* Guess: large rests are easier because of long paths. Result: what helps is odd nodes away from the way, in any shape; a long bare way does not help by itself.
* Guess: a finite list of left-over kids, by parity. Result: yes, three contents, and one deep branch removes them all at its own head.
* Guess: exceptions at distance two or more might appear for small rests. Result: none to 9 nodes. At 7 and 9 nodes a first, narrower search left some cases; each was then solved with numbers 1, 2, 3 near p.
