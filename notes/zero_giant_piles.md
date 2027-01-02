# 0 on a named node: a few giant piles (2 January 2027 UTC)

**Repaired in [three or more giant piles](zero_three_piles.md) (2 Jan 2027):** after referee A, §§3 to 6 do not stand as written here; read that page in their place. §§7 and 8 stay.

A *pile* is the set of leaves at one node; the *rest* is the tree without the piles.

## 1. Answer first

**After [referee A](../tools/meet/referee/theoremT_A.md), 2 Jan 2027:** no counterexample, but §§4 and 5 do not stand as written. For three piles there are mends; for four or more the size H times the rest is not shown, only H times its square. [Repair](briefs/2027-01-02_theoremT_repair.md) under way.

> **Theorem T** (argument, not standing as written, see above). *For every k ≥ 3 there is H = H(k): if a tree has exactly k giant piles, each with at least H times as many leaves as the rest has nodes, then **every node that is no leaf can carry 0**. No exception, no condition on the shape, on the place of the node, or on N.*

**What it does for the whole question.** Put together with [Theorem MP](proofs/theoremG_B.md) (k₀ stays as large as it is there; T needs no bound on k): in trees with few non-leaves **only one or two giant piles are left** (take H there as the largest H(k), 3 ≤ k ≤ k₀). That is where the exceptions D(a,b) are.

> **Two giant piles** (§7). A recipe of sixteen rows labels every position met. **Observation:** every rest with 3 to 8 nodes, every place of the two piles and of the node, all sizes mod 4, size ratios 1:1, 1:3, 3:1: 102,144 cases, all labelled, D(a,b) itself left out. Also 4,998 of 5,000 random trees with rests up to 24 nodes, ratios up to 12. *Each row* is checked by hand; *that some row always fits, with the right parity,* is not proved.

**Why D(a,b) stands alone** (§7). With the two piles on 0 and 1, seen from one end, one node anywhere off the way that is not a leaf of a node on the piles' side acts as a tuning screw: it sets how many leaves each pile gets. D(a,b) has no such node.

**One giant pile** is open as before; §8 says why T's method stops there.

![Left: a tree with two piles of four leaves, v between them on 0 and a branch at one pile. Right: its linear diagram. Below: the list of numbers and the list of lengths, joined by the leaves](../figures/zero_giant_piles.png)

*In the picture:* seen from p (reflect the linear diagram), p is 0, q is 1, v is 13. A leaf of p with number x has length x; a leaf of q has length x−1. Going down from 13, the orange stretch begins at a length that is used without its number, and ends at a number that is used without its length. Here q gets 2 + 2 leaves. Moving f moves the ends of the stretches, so it changes how many q gets.

**Method and credit.** Numbers mod P with pairs x, P−x at two piles, halves and paths of three are F. Folz's, in the form of [Theorem F](proofs/few_nonleaves_number_B.md) and [Theorem P](zero_many_piles.md); the free shift is from [our middle repair](zero_middle_repair.md). That every node but those of D(a,b) can carry 0 is Van Bussel's conjecture (2004). Ours here: the third pile as a helper for single steps, the placing of the ways, the row with two piles on 0 and 1.

**Prior work.** No paper was opened and no search was made for this page. Nearest as recorded on our pages: Superdock, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), §5.2.

## 2. Words

| handle | meaning | example |
|---|---|---|
| N, P, T, M | N edges; the pile p is on P; 1..M are the numbers, and lengths, left after the ends; T = M−P, a constant times the rest | N = 1000, P = 900 |
| class of x | x up to sign and up to multiples of P | P−3, 3, P+3 |
| Q | the way from v to the nearest pile q | v, x₁, x₂, q |
| zigzag, ends | nodes of Q get numbers at the two ends in turn, v outermost, q on 0: lows 0, −1, −2, …; tops M+1, M+2, … (coordinates; at the end all are moved up, or reflected, so that v is on 0) | q 0, x₂ M+1, x₁ −1, v M+2 |
| free shift | a child of a node of Q takes the next number of Q on the other end; that and every second later node move by one | |
| W | the nodes of even degree in the whole tree | |
| u, U | the third pile, on U = 1 (sometimes P+1) | |
| single step | a leaf of u with number x has length x−1 | 7 → 6 |
| owed | the class of a length that the next edge must supply | |
| left over | a child that stays alone when the children are taken in pairs | |
| tiny, mid, large | sizes r < 30r < 300r, r a constant times the length of Q | |
| inner node | a node of a way that is not an end of the way | |

## 3. The two lists (k ≥ 3)

Every leaf joins a free number to a free length:

| at | number x gives length |
|---|---|
| q = 0 | x |
| p = P | P−x, or x−P |
| u = 1 | x−1 |

So class by class the numbers and the lengths of the rest must balance. If they do not, single steps move one unit from class c to c−1 (a leaf c → c−1 of u) or to c+1 (P−c → P−c−1, of class c+1). **Each class can pass one unit at a time. So stretches that are in use must not overlap.** A debt between classes c and c+d costs d steps.

*The upper row.* Numbers above P can only go down: P+i → P+i−1 at u, or P+i → i at p. Length P itself can be made only from P+1 at u. So **some edge inside the tree must be longer than P, by j ≥ 1:** then the number P+j is spare and walks down to P. Spare units above this are dropped by p to their class i.

**What can be attached at a number g at no cost.** The groups of [Theorem P, §4](zero_many_piles.md) work at any g mod P: pairs x, g−x and so on. A left-over child gets half of g if P is odd. Or it stands free on c; then its length c−g costs |g| steps, for small g. On Q, left-over children are taken two at a time: c at g and g−c at g′ cost |g−g′| steps. All these together cost at most the length of Q. So the number of steps is linear in the rest.

**Along a way** (owed class h, next node x): one node gets 2h, or 2h−1 or 2h+1 with one step; three nodes in a row get x, x−h, 2x−h with x free. So a long way uses free numbers only. *"small i"*: the first two inner nodes get x and x+i, x free; they pay class i, then class x+i is owed.

## 4. Where p and u go

Roles: q is a nearest pile, so a pile hangs at a node of Q other than q only if that node is the one before q, a top. s is the node where the way to p leaves what is placed; likewise for u. In the table t, t′ are tiny, l is mid. "0, 1, ≥2" is the number of inner nodes of the way.

**p and u leave apart.** p's own way:

| s, inner nodes | numbers | supplies the long length? |
|---|---|---|
| q, 0 | nothing; length P | P is paid at once |
| top, ≥ 1 | first inner node s−P−t, then owed | yes, P+t |
| low, ≥ 2 | P+l+t, l, then owed | yes, P+t |
| low, 1, which has a branch e | P+l+t, e = l | yes, P+t |
| top, 0 | nothing; length s−P, large | **no** |
| low, 1, bare | P−t | **no** |

If p does not, u does:

| s, inner nodes | numbers | |
|---|---|---|
| top, any | first inner node s−P−t, owed | u near 0: length about P+t |
| low, 1 | P+t | length to u: P+t−1 |
| low, ≥ 2 | P+l+t, l, owed | |
| q, 0 | U = P+1 in place of 1 | the leaf 1 of u has length P |

If p does supply it, u needs nothing: its ways are paid by "small".

**One way passes the other pile.** v…u…p always works: u by the second table, then p hangs below u (0 inner: length P−1; 1: a tiny number; ≥ 2: small). v…p…u works if p is in one of the first four rows. By the exchange of the names p and u one is always in the first case.

**A fork z off Q,** with a and b inner nodes from z to p and to u:

| from Q to z | z | a = 0 | a = 1 | a ≥ 2 | b = 1 | b ≥ 2 |
|---|---|---|---|---|---|---|
| s low, z next to s; (a,b) = (0,·), (2,0), (2,1) | P+K, K between tiny and mid | – | – | small | tiny | owed from tiny |
| s low, z next to s; other (a,b) | P+l+t | – | owed from l | owed from l | tiny | small |
| all other | z = l mid, with a long edge before it: s−l itself (s top, z next to it), s−P−3l (s top), P+5l (s low, one node), or P+11l, 8l (s low, more) | length P−l | P+l+t, or P−t if b = 1 | small | P+l+t | small |

In the last row the surplus 3l, 4l in the upper row is larger than the debt l of z: it passes first.

**Further piles** go to numbers near 0, 2 at a time more than doubling, together with the nodes where their ways part: at most 2k numbers, each a constant times the rest. Ways between them by "small", or by 2K−1 with one inner node. This is the only place where H depends on k.

*Each row is a subtraction.* Example: s = −1 low, one inner node x with a branch e. x = P+l+t, e = l. Lengths: x to s P+l+t+1, x to p l+t, x to e P+t. Numbers P+l+t and l. Upper row: lengths P+l+t+1 and P+t are used, number P+l+t is used: one step, then P+t steps down to P. Lower row: number l, length l+t: t steps. The stretches do not meet.

## 5. Parity

**The leaves can be dealt out exactly when the numbers of W have an even sum.** Needed: clear (the sum of all lengths is N(N+1)/2, each node counts with its degree). Enough: below.

The sum is set right as follows.

1. *A node of W that is not on Q and is not p or u.* It can take either parity: off the ways it stands free near its place at a cost of a few steps; on a way its number holds t, l, a free x, or 2h against 2h−1.
2. *Else p is in W.* Take P one larger or smaller. Only p moves, unless U = P+1 and u is in W too. Then exchange p and u: p hangs at q now, in the first row, and U = 1.
3. *Else u is in W, p is not.* Exchange p and u. This gives case 2 if the roles fit. Way v…p…u becomes v…u…p. Way v…u…p needs the old u in the first four rows: a bare inner node would be in W (case 1); if u hangs at the node before q, both are equally near v: exchange u and q, and give p the old q or, if that is not in W, go to 4. All forks fit both ways.
4. *Else W lies on Q.* The [free-shift lemma](zero_middle_repair.md): some k has an odd number of nodes of W among x_k, x_(k+2), …, and x_(k−1) has a neighbour off Q. If that neighbour is not a pile, shift. If it is a pile, then k is the place of q and q is in W: exchange q with that pile; now the old q is off Q and in W, name it p: case 2.

P odd is used when something is left over at a number of fixed class. P must be even only in case 2, and then either there are free left-over children with even numbers, or none is left over.

## 6. Exact sizes

After the core, the ways and the steps, which take a constant times the rest from each pile, all lower classes outside used stretches are untouched: numbers and lengths c and P−c. q has them all.

* *A pile at small g* (u: g = 1): take a stretch [A, B] and its mirror image [P−B, P−A]. In each the pile takes x → x−g for the numbers above the first g, and p takes the first g numbers, x → P−x: these meet, as the stretch and its image are exchanged. So it gets 2(B−A+1−g) leaves, at a cost of 2g leaves of p.
* *A pile at P+d:* x → P+d−x, both images; same count, no cost for p.
* *One leaf* more for u with P odd: the two middle numbers (P+1)/2 → (P−1)/2 at u, (P−1)/2 → (P+1)/2 at p. A further pile with an odd number left gives one leaf to the rest beforehand.
* p then takes pairs {c, P−c}; with P even also P/2. q has the remainder. Its number is right by the count, p's by parity.

Room: a pile with m leaves needs m classes-and-images, and P = N − (a constant times the rest), so all piles fit, whatever their ratios. ∎

*Linear size.* The fixed numbers are O(rest), the free ones each avoid O(rest) values out of P, the steps are O(rest) by §3 and the 2k numbers near 0 are O_k(rest). So H depends on k only.

## 7. Two giant piles

Now there is no u, so no single steps: **classes must balance exactly.** q is a nearest pile, Q as before, P odd where halves are needed.

| row | where | numbers |
|---|---|---|
| edge | p next to q | P free |
| two | q and p with ≥ 2 inner nodes | P+c, c, then owed |
| helper | one inner node x with a branch e | x = P+c, e = c |
| mirror | x bare, v ≠ q, g the number of v | a child f of v on g±P; x ≡ −g. Or a child h of v or f with nothing left over on 2g, x ≡ ∓2g |
| at q | x bare, v = q, a branch e–z at q | P+c, c; x = P−c |
| near | x bare, v = q with leaves only | q 0, p 1, the branches of p seen from p alone, then x, then q's leaves |
| twin | the way to p leaves Q at s ≠ q, ≥ 1 inner node | first inner node s±P, owed s. If it has a child: child 2s, second node 3s |
| helper z | both piles next to the top z, z has a branch e | e = z−P |
| deep q; longer | z bare, z = P+y; a branch e–f at q (e–f–l) | e = 2P−y, f = P−y; (3P−2y, P−y, 2P−y) |
| deep p; longer | z bare, z = 2P+y; a branch e–f at p (e–f–l) | e = P+y, f = y; (2y, y, P+y) |
| half | z = P+2k; e at q with two children | P+k; k and 2k |
| low branch | a child f of a low node g of Q | f = g+P, z ≡ g; or z ≡ 2g and one more child on 2g |
| leaves | nothing off Q but leaves | explicit: z = 2P, or piles on 0 and d ≤ 2 |
| **next** | one node between the piles, and a tuner | piles on 0 and 1, below |

Here also "twin" and "helper z" with the first inner node, or one child, put on the ends by a free shift.

*Each row balances:* for "half", with e hanging at q = 0: z has lengths P+2k, 2k; e has P+k; e–f P; e–f′ P−k. Classes of numbers 2k, k, k, 2k; of lengths 2k, 2k, k, 0, k. ✓

**The row "next".** Let the two piles have a common neighbour z. Zigzag from v, the piles last, on 0 and 1; z and every second node of the way are tops. A leaf on x has length x at 0, x−1 at 1. Go down from M with one bit: is a number waiting? If so it pays the next length from 1. The bit starts at 1, because z uses two lengths and only one pile number is used.

| event | bit |
|---|---|
| a number is used, not its length | 1 → 0 |
| a length is used, not its number | 0 → 1 |
| a child of 0, or a pair x, g−x below a node g | both used: bit must be 0 |
| a child of 1, or a pair x, g+1−x | bit must be 1 |
| a single child below g: half of g, or a little beside it | both are possible |

*The tuner* is a child t of a top, or of any node that is not low, with number g: the bit is 1 above t, 0 between g−t and t, 1 below g−t. So the pile on 1 gets about N−(2t−g) leaves, with t free in (g/2, g): **every size comes up, without any class mod P.** In D(a,b) there is no t: the bit stays 1 all the way, and nothing can be tuned.

*Why it is needed.* Let v = z be bare, one branch at the pile h with more than N/2 leaves, N odd and W = {v, h}. Then h may not be on 0. On P > N/2 it can not be either: length P needs an edge (i, P+i) inside the branch, then length P+i, which the number P+i can not pay, needs an edge with a still higher number, and so on without end. So h stands low, and the steps are short. "next" has h on 1.

**What is not proved.** (a) That in each position some row fits with an even sum over W. (b) The size: "next" and "near" halve numbers along a branch, so a long bare path at a pile wants a pile of 2^(length); all other rows are linear. Both misses in the random runs have such a long branch at a pile; in one it is a bare path of more than 15 nodes.

Near the exceptions the [second reader's scan](../tools/meet/referee/theoremG_A.md) agrees: D(a,b) with one to four more nodes near the middle always lets the middle carry 0, 4,380 trees, N ≤ 24 (his **Observation**).

## 8. One giant pile

Not reached beyond this remark. With p on 0 there is no second pile to reflect at or to step with; leaves of v (v on N) give lengths N−x, so a small pile of a leaves at v moves at most a units. With many leaves at v it is §7 with the smaller pile at v's side. With few, every length is paid by p at its own number, and the core must balance exactly, number by number. T's helper does not exist there.

## 9. What was checked

[`run.sh`](../src/glue/giant_piles/run.sh). In every program the tree is given first, then labelled by the recipe, then tested from its edges alone. **Observation** throughout.

| program | what | result |
|---|---|---|
| [`three.py`](../src/glue/giant_piles/three.py) `all n 8` | all rests with 3, 4, 5, 6 nodes, all places of three piles and of v, all parities: 14, 80, 374, 1,556 cases, piles 32,000 to 96,000 | all labelled |
| `three.py 100 7`, `300 8` | random rests with 3 to 40 nodes, 3 to 5 piles of 40,000 upwards | 400 of 400 |
| `three.py linear` | rests of 25 to 200 nodes, 3 to 5 piles of 2,500(k−2)² times the rest | 24 of 24 |
| [`two.py`](../src/glue/giant_piles/two.py) `all n 1` | rests with 3 to 8 nodes: 144, 558, 1,992, 6,732, 22,032, 70,686 cases, piles of 1,600 to 4,800 | all labelled; one of them only with more than 600 tries |
| `two.py 2500 2`, `2500 5` | random rests with 6 to 24 nodes | 4,998 of 5,000 |
| [`leaves.py`](../src/glue/giant_piles/leaves.py) | the explicit row "leaves", way odd, up to 13 edges, piles 1 to 24 | 25,344 trees; fails only if the smaller pile has at most 3 leaves |

The programs choose free numbers at random and try again after a clash, so a failure would not show that a tree has no labelling. No tree outside D(a,b) was found that fails for unboundedly many sizes.

## 10. Guess against result

**Guess, written before any program or proof of this unit** (read by then: the brief, the pages of Theorem G and Theorem P):
(1) Three or more giant piles, bounded rest: true for every v, no exception but small sizes; the third pile on a number 1 or 2 away from an end repairs the lists (75%). Linear size follows from fixed rest as in Theorem P′ (60%).
(2) Two giant piles: a way without a list of positions exists only partly; the close positions need a labelling with an odd class or a free half (35% for all positions).
(3) One pile, v far: a reduction to two piles with v's own leaves as the small pile works for many leaves at v, not for few (25% for all).

**Result.** (1) came true, both halves; what I had not seen is that one edge longer than P is the crux, and that the left-over children of Q must be paired for a linear size. (2) The list of positions stays, but the hard, close positions fall to the one row without classes, which I had not guessed. (3) Not tried in earnest.

## 11. For the next reader

* Press first: §4, the flux in the rows with U = P+1 and in the last row of the fork table; §5, points 3 and 4; §3, that stretches can be kept apart when P is even.
* *Lead for two piles:* prove that "next" fits when one node is between the piles, there is a tuner, and some node of W is off the way from v to the piles. Its parity is easy to change then: a half may be a little off. Used alone it labelled 209 of 216 such cases with 5 or 6 nodes (piles of 400); in the misses I looked at the only branch is a path of two nodes, so the tuner hangs at the node of W. Without such a node it often fails, and the rows with P free have to help.
* *Linear size for two piles:* "next" needs a way to hang a long path at a large number without halving: x, g−x, g−2x with x small goes down by 2x only, so paths are no trouble in principle; a branch in which every node has two children is.
