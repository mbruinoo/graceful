# 0 on a named node: two giant piles (2 January 2027 UTC)

A *pile* is the set of leaves at one node; the *rest* is the tree without the piles.

## 1. Answer first

*Name from now on: Theorem TP (U is taken in the README).* *[Referee A](../tools/meet/referee/theoremTP_A.md), 2 Jan: passes, with nine mends not yet put in here; no clean proof by a second reader yet.*

> **Theorem U** (complete argument, one author, no referee). *For every n there is H = H(n): if a tree consists of a rest with n nodes and two piles, each with at least H leaves, then **every node that is no leaf can carry 0**, unless the tree is D(a,b) and the node is its middle.* No condition on the shape, on the place of the node, on the ratio of the piles, or on N.

The exception is real: the middle of D(a,b) can not carry 0 for infinitely many a, b ([divisor rule, README §15](../README.md)). So for two piles and a fixed rest this is Van Bussel's conjecture for all nodes that are no leaves, for large piles.

**What changed against the [page before](zero_giant_piles.md).** There: sixteen rows, one drawn at random until it fits. Here: **a list that says which row to take, and an argument that it then fits, parity included.** A program that follows the list with no second try had no failure (§8). Three things did it.

1. *If P is even there is no parity condition* (P is the number of the second pile, seen from the first): the leaf with number P/2 has length P/2 at either pile. So most rows simply take P even.
2. *If z, the node between the piles, is bare, and v is further out,* one short row does nearly all: a node f at distance P from its parent, and z = P + i or P + 2i. It needs no tuner.
3. *For the rows with piles on 0 and 1* there is a clean criterion (§5): numbers and lengths in use must alternate, and the size of a pile is then a linear sum.

![Left: a tree with two piles of four leaves, v next to z and with one leaf f. Right: its linear diagram. Below: numbers and lengths seen from q, the leaves of p crossing over](../figures/zero_two_piles.png)

*In the picture* (row F3 with i = 1): seen from q, v is −1, z is 11, p is 10. The edge v–f has length 10 = P, which no leaf can have; f has number 9, of class 1, and it pays for the edge z–p of length 1. Everything else goes in pairs x, 10−x.

**Linear size: half of it.** *In the class rows H = a constant times n is enough* (**Observation**: 1,000 of 1,000 trees with rests of 30 to 150 nodes, each pile 120 to 240 times the rest, free numbers drawn again after a clash; the argument is sketched in §9). In the rows with steps (B4, A1, D1, D2, E1 to E3, F5, F6) the proof gives an exponential H(n), because branches are halved.

**Method and credit.** Numbers mod P with pairs x, P−x at two piles, halves, and the paths of three are F. Folz's, in the form of [Theorem F](proofs/few_nonleaves_number_B.md); the groups of §3 and "one branch pays two debts" are from [Theorem P](zero_many_piles.md); the free shift is from [our middle repair](zero_middle_repair.md); the piles on 0 and 1, and the rows twin, mirror, helper, half, low branch are from [the page before](zero_giant_piles.md). Halving for one pile with 0 on the pile (row B4) is Superdock's, [arXiv:1403.1564](https://arxiv.org/abs/1403.1564), §5.2. The conjecture is Van Bussel's (2004). Ours here: the list, the choice of P even, the exchange at a low node when P is odd (§4), the criterion of §5, the piles on 0 and 2.

**Prior work.** No paper was opened for this page. One web search (0-rotatable trees, many leaves at two nodes) gave titles and summaries only; nothing there treats two piles. Superdock's §5.2 is as recorded on our pages.

## 2. Words

| handle | meaning | example |
|---|---|---|
| N; a, b | number of edges; sizes of the piles p, q | |
| clean counting | a leaf of the rest that hangs at a pile is counted to the pile | |
| way, arm | the path from v to the nearer pile q; the nodes between that path and the other pile p | v, x₁, q |
| low, top | the nodes of the way get numbers at the two ends in turn, v outermost. Coordinates: the innermost low node is 0, the others −1, −2, …; the innermost top node is M+1, then M+2, … At the end everything is moved, or reflected, so that v is on 0 | v −1, q 0, z M+1 |
| inside | the numbers 1..M, and the lengths 1..M: what is left after the ends | |
| push | a child of a node of the way goes to the opposite end, just before the next node of the way (Free shift) | |
| class of x | x up to sign and multiples of P | P−3, 3, P+3 |
| a 1, a 2 | §3: a 2 is a node where exactly one child is left over, and that child has nothing left over; all others are 1s | a leaf is a 1, a node with one leaf is a 2 |
| W | the nodes of even degree | |
| z | in the case "distance 2": the one node between the piles. *Bare*: no branch hangs at it | |
| deep | a child that has a child; a pile is deep if it has a deep child | |
| owed h | a number of class h is used and no length of class h yet: the next edge must supply it | |

## 3. Class rows: q on 0, p on P

A leaf with number x has length x at q and |x−P| at p. Put T = M+1−P.

**Dealing.** *Let T ≤ P (so no number is above 2P; for large piles this always holds), and let (i) in every class as many numbers as lengths be used, (ii) the length P be used, (iii) a number P+t be used only together with the length P+t. Then the leaves can be dealt; q can take any number free in both lists; and p can get every number of leaves between a constant and P minus a constant, if P is even, and every one of the right parity, if P is odd.* Proof: a length P+t whose number is free stands against the number P+t at p, of length t. Then each class has at most one number and one length left singly; they fit at q or at p. Untouched classes {x, P−x} go to either pile whole, and P/2 is a class of its own. ∎ *(The constants are about 4n + 2T.)* Right parity means: the numbers of W have an even sum. This is necessary for any labelling, and when P is odd one leaf more at p changes the sum by P, so it is sufficient.

**Groups.** At a node of class g, children can be attached in these sets, x and y free: every class is used as often by a number as by a length ([Theorem P, §4](zero_many_piles.md)).

| set | numbers |
|---|---|
| 1, 1 | x ; g−x |
| 2, 1 | (2x, x) ; g−2x |
| 2, 2, 2 | (2x, x) ; (y, y−2x) ; (g−y, g−2x) |
| a 1 where one 2 is left over | x, (g−x, g−2x) |
| a 1 where two 2s are left over | 2x, (x, 2x−g), (x−g, −x−g) |

So what is left over at a node is: nothing; one 1, itself with nothing left over (a 1 with something left over is grouped first, and a single one goes into row four or five); one 2; or two 2s. One 1: number g/2. One 2: (g/3, 2g/3), or (−g, −2g), or (g/2, g/4). Two 2s: (3g/5, 2g/5), (g/5, 4g/5). *Thirds and fifths do not ask for a parity* (P is prime to 15). *Only a left-over 1 does,* and the halves of a 2. At a pile (class 0) every child is free: a 1 on x, a 2 on (2x, x).

*Nodes of one class* (for example x and x+P) are treated as one node: their children are grouped together.

**Along an arm,** owed h. Nothing left over at the next node: it gets 2h, then 2h is owed. Left over a 1 or a 2: the node gets a free t, the left-over child t−h (≡ 0 mod 2 if it is a 2 and P is even; its own child has (t−h)/2), a second 2 gets thirds of t; then t is owed. The last edge, to p, supplies what is owed.

**Different numbers.** Free numbers avoid what is used. The others are fixed fractions of: M+1−P+i at the top nodes (that is T+i), the free even number c of a row, and small constants −j at low nodes. T is chosen first, large against n, then c: then the first two kinds do not meet anything. **Only constants can meet constants.** So:

*Rule for the ends.* A left-over 1 is pushed, at low and top nodes alike. Afterwards something is left over at a low node only if a 2 is. Call such a low node *awkward*.

> **P even, if no low node is awkward** (not counting the one or two nodes the row treats itself). Then no constant occurs outside the row, no half outside c and the row's own pairs, and there is no parity condition.
> **P odd, if some low node is awkward.** Then push all 2s left over at low nodes; they become top nodes y of class T+i, and the child left over there gets half of that. No constant is left. Halves are no trouble now. What is left is the parity: §4.

## 4. P odd: the parity can be changed

Let P be odd. Each group, and each left-over set, adds a fixed 0 or 1 to the parity of the number of leaves of p: the number of classes in which a single leaf is left and must go to p (used are number c and length P−c, so P−c pays c, at p). Call it the *sign*. Only needed when some low node is awkward. Let y run over the 2s left over at awkward low nodes.

**Signs by hand.** Representatives are between 0 and P, g is the class of the node.

* *1, 1:* numbers and lengths are the same two classes in the same places: 0.
* *(2x, x) in a group:* let r be the remainder of 2x. If r is even, x = r/2, and number and length of the child agree: 0. If r is odd, x = (r+P)/2 and its length is P−x: 1. The rest of the group depends on r only, and does not change when r moves by one. **So both signs occur.**
* *Row four:* for x < g/2 the numbers x, g−x, g−2x are also the lengths: 0. For g < x < (P+g)/2 the numbers are x, P+g−x, P+g−2x, the lengths x, x−g, P+g−2x: 1. **Both signs.**
* *Row five:* for x < g/2 numbers 2x, x, P−(g−2x), P−(g−x), P−x−g, lengths 2x, x, g−2x, P−(g−x), P−x−g: 1. For x just above g: if x+g < P and 2x < P, there are two mismatches (2x and x+g); if g > P/2, four: 0. **Both signs.**
* *At a top node* (number P+i, class i) only the length of the first child changes, by P. Then the signs of rows four and five are exchanged.
* *A 2 left over at a node with a number a that we can still choose:* if a+P is divisible by 3, put m = (a+P)/3: numbers m and 2m (or 2m−P), and one class has a mismatch: 1. If 4 divides a: a/2, a/4, numbers equal lengths: 0. *Two 2s left over:* one in thirds and one in halves: 1; fifths, with a divisible by 5: 0. **Both signs for one and the same a,** if a is chosen in the right class mod 60.

**Case 1: some y has no 2 below it.** Push all other 2s left over at awkward nodes, and keep this y, at the low node −j, with its child y′. Below y there are only groups 1, 1. Take P ≡ j mod 3 if 3 does not divide j.

| | y, y′ | lengths | sign |
|---|---|---|---|
| A | −j/3, −2j/3 | 2j/3, j/3 | 1 |
| B | j, 2j | 2j, j | 0 |

*A, j = 3:* y = P−1, y′ = P−2, lengths P+2 and 1. Numbers 1, 2, P+2 are left for lengths 2, P−2, P−1: all go to p. *A, P = 3m+j:* y = m, y′ = 2m, lengths m+j and m. P−m goes to q, m+j pays 2m at p. *B:* numbers and lengths agree. So the same P allows both signs, and nothing else has changed. These are the only constants outside the row; the row's own are checked in §6.

**Case 2: every y has a 2 below it.** Push all of them. Among all 2s below the y's take those at the greatest depth; let x be one, u its parent.
* *x is in a group at u:* then the group is (2x, x)-like, and it decides.
* *x is left over at u, and u is not the leading node of a row four or five:* then u sits in a group with a free number (a left-over child has nothing left over, so u is not one). Choose its number mod 60 as above; thirds or halves decide.
* *Otherwise,* for every deepest 2, x belongs to a row four or five one level up, and that group decides.

Number everything else first, the deciding piece last. **Below it there is no further 2,** by the choice of depth and of this order; so below it there are only groups 1, 1, of sign 0, and the decision stands. ∎

*Room:* in row four or five the side x < g/2 may be short. But g is then at least about T/2, and T is large against n.

## 5. Steps of one: the piles on 0 and 1

Here both piles are next to z, and v is not beyond a pile. Number v, …, z, then one pile on 0 and the other, u, on 1; z = M+1. So 1 is taken, and so is the length M. A leaf with number x has length x at 0, and x−1 at u.

> **Criterion.** *Let k nodes be placed inside, with numbers a₁ > a₂ > … and edges to their parents of lengths b₁ > b₂ > … The leaves can be dealt if* **a₁ > b₁ ≥ a₂ > b₂ ≥ … ≥ a_k > b_k.** *Then u gets M − 1 − Σ(aᵢ − bᵢ) leaves.*

*Proof.* Go down from M. The number M waits, since its length is used. While a number l+1 waits it pays the length l, at u, and l waits. At aᵢ no number is there to wait; below it each number pays itself, at 0, until the length bᵢ, which is used; then bᵢ waits if it is free, and if bᵢ = aᵢ₊₁ nothing waits and nothing changes. At the bottom 2 pays 1. Count the steps. ∎

The sum does not ask for the order: each node y with parent g < M+1… contributes its own number minus its own length: **2y − g** for a child of g with y < g; −i for a child of the low node −i; 1 for a child of u; 0 for a child of the pile on 0.

> **Lemma S.** *Suppose some top node has a child inside, or u has a deep child (the "tuner"). Suppose also that (a) some node inside has even degree, or (b) the numbers of W have an even sum. Then the labelling can be completed, for all piles that are large against n.*

*Proof.* Picture each placed node as the stretch between its number and its length. The criterion says: stretches are nested or apart; the outermost have the number above, those directly inside them the length above, and so on in turn.

*Where.* Put β = M−1−(leaves of u), so Σ(number − length) = β.

* The tuner t is a child of a top node g (or of a deep child c of u, with g = c just below M). Its stretch is (g−t, t), t > g/2, of length 2t−g, about β. So t lies between g/2 and g whatever the sizes of the piles are.
* Each other child y of a node g inside or on top: y = (g ± δ)/2, its stretch has length δ and its middle at g/2. The children of one node, and those of all top nodes together, get falling δ and signs in turn, so they are nested. The first sign is given by what surrounds g/2.
* A child of a low node −i, or of the pile on 0: anywhere inside the stretch of t. A child of u: anywhere outside it.

*Enough room.* Go through the nodes from the ends inwards, with δ's from windows that get smaller by a factor of order n with *every* node placed, brothers included; the first window is a small part, 1/(100n), of the smaller pile. To keep: the halves g/2 of the nodes still to be served stay away from all ends of stretches, by more than the next window. Each half belongs to a node with its own δ, or its own free place, and can be moved away by it. But t is determined by the others (Σ = β), so we look at speeds. If δ of y grows by 1, t moves by 1/2 the other way in the sum; y/2 moves by at least 1/8 in one direction, all numbers, and lengths other than g−t, below t move in the other direction or not at all, and g−t moves by 1/2. So no two move together, and each thing to avoid costs a small part of the window. The half of t itself has no δ of its own. It can meet only g−t. Then the first child of t does it: if t/2 ≥ g−t take the length above, then t grows by δ/2, and t/2 and g−t part by 3δ/4, more than the half stretch δ/2; if t/2 < g−t take the number above, then t falls, and the same holds.

*Exact values.* y = (g ± δ)/2 is an integer if δ ≡ g mod 2. Give each δ an even value and add 1 if g is odd. Children of one node in pairs (δ₁, δ₂), signs opposite: the ones cancel. So a node with an even number of children adds a fixed amount to Σ, whatever its number is.
(b), and no node inside is in W: every node inside has an even number of children, so all of Σ but the part of t is fixed, and t follows from Σ = β. Is t an integer? If not, 2t is odd. Move one leaf from one pile to the other: β changes by one, t becomes an integer, and we get a labelling of that other tree. So its nodes of even degree have an even sum. Going back, both piles enter or leave W, and the sum changes by 0 + 1: it is odd, against (b).
(a): take w in W, inside, with no node of W below it. It has an odd number of children; s is its first child. (If w = c and its only child is t: then t is fixed by Σ = β, and if the value is not an integer, move c by one.) Otherwise fix all others, t too, near the wanted places. Then δ of s is determined by Σ = β. If it has the wrong parity, move w by one (by its δ, its free place, or t = w itself): this changes Σ by an even number, so the parity of δ of s is as before, and that of w has changed. ∎

*Size.* About n windows, each of order n times smaller: H(n) = (Cn)ⁿ.

## 6. The list

*D* is the distance of the piles. q is a pile nearest to v; s is the node where the way to p leaves the path v…q.

### D ≠ 2, or D = 2 and v beyond q or on q: class rows

| row | when | numbers |
|---|---|---|
| C1 | D = 1 | the edge pq has length P |
| C2 | s = q, D ≥ 3 | arm P+c, c, then c is owed. Lengths P+c, P. The two nodes count as one |
| B1 | s = q, D = 2, z has a branch e | z = P+c, e = c. Lengths P+c, c, P. z and e count as one |
| B2 | v beyond q, z bare | a child f of v (v is no leaf), g the number of v: f = g∓P; length P. z ≡ −g: lengths of class g twice. v and f count as one. P even and one 1, h, left over: h = 2g, z ≡ −2g |
| B3 | v = q, z bare, q has a deep child e, f a child of e | e = P+c, f = c, z = P−c. Lengths P+c, P ; P−c, c. e and f count as one |
| B4 | v = q, z bare, q has leaves only | not a class row: q = 0, p = 1, then all that hangs at p, numbered from p; then z; then the leaves of q. At p: children on multiples of a high power of 2, pairs x, g−x, halves |
| C3 | s ≠ q, D ≥ 3 | the first arm node s₁ = s∓P, length P, then the class of s is owed. s and s₁ count as one |

c is even, so a 1 left over at a node of class c has its half. In C1, C2, B1, B3 nothing else is to check. (In B3 there are no ends but 0; P even.)

**B2, P odd** (an awkward low node other than v). If v is on top, g is T+i and §4 applies. If v is low, g = −i, push the 2s left over at all other low nodes; the constants are those of v only. The sign: f = P−i and z = i, or z = P+i. Lengths of z: i and P−i, or P+i and i. In the first case nothing of the class is left, in the second the number i for the length P−i, at p: **both signs.**

**C3, P even.** Left over at s, s₁ together may be a single 1. If s has a branch, push one of its children (all are 1s then). If s is bare:
* ≥ 2 arm nodes, and nothing left over at s₂: with σ the class of s, the left-over 1 gets 2σ, s₂ = 3σ, and 3σ is owed. Lengths P, σ, 2σ.
* ≥ 2 arm nodes, else: push s₁, and use the row from there: s₂ = s₁∓P. The children of s₁ are an odd number of 1s. So together with those of s₂ no single 1 is left.
* One arm node: push s₁; a child f of it gets s₁∓P; the edge to p has the class of s₁, which f pays. The children left at s₁ are even in number, and nothing is left over at f.

Constants: only those of this row, multiples 1, 2, 4, … or 1, 2, 3, 6, … or 1/3, 2/3 or k/5 of one number. They differ.

**C3, P odd** (an awkward low node other than s). If s is on top its class is T+i, and §4 applies. If s is low: with ≥ 2 arm nodes, or one that has a child, push s₁ and go on from there as above; its class is T+i, and s is an ordinary low node. With one bare arm node: s is low, so its distance from q is even, and at most its distance from p, which is 2. So D = 4. If the node between s and q has a branch, exchange the names p and q. Else s = −1 exactly, s₁ = P−1, and the row's only constant is 1. In §4 (case 1) take B (classes j, 2j, j ≥ 2), and A, whose classes j/3, 2j/3 contain 1 only if j = 3. For j = 3 take instead of A: y = (P−3)/2, y′ = y/2 with P ≡ 3 mod 4. Lengths (P+3)/2 and y/2: sign 1. ✓ The 2s left over at s are pushed.

### D = 2, v not beyond a pile, z not bare

| row | when | |
|---|---|---|
| A1 | a node of W lies off the way (and is no pile) | Lemma S (a), nothing pushed; a child of z is the tuner |
| A2 | else | every node off the way has an even number of children, all are 1s. T free, P even. A child e of z gets z−P; length P; the edge zp has the class of z, which e pays. Other ends: push one child where their number is odd |

### D = 2, v = z and bare (so W contains v)

Some pile is deep, or the tree is D(a,b). Here z = N, and the only other ends are the two piles.

| row | when | |
|---|---|---|
| D1 | a node of W is no pile and not v | Lemma S (a), a deep pile on 1 |
| D2 | else; N odd, and the only deep pile h is in W, or both are | Lemma S (b): N odd means that W has an even number of nodes, so W = {v, h}; sum N + 1 |
| D3 | else | a deep pile on 0, P = N−2k. e = P+k with children k and 2k. Lengths P+k, P, P−k, and 2k from v. Classes: numbers k, k, 2k, lengths k, k, 2k |

*D3, parity.* A deep child e is not in W, so it has at least two children, and all children left over can be paired. N even: P is even. N odd: W = {v, p} with p on P, sum N + P, even. (If both piles are deep and N is odd, one of them is not in W and goes on 0; D2 is then not needed.)

### D = 2, z bare, v further out

v has a child off the way. *Low* and *top*: z is top, so the nodes at odd distance from z are low. First, **a node of W lies off the way:**

| row | when | |
|---|---|---|
| E1 | a top node has a branch | Lemma S (a), nothing pushed |
| E2 | else, a pile is deep | Lemma S (a), that pile on 1, nothing pushed |
| E3 | else, a low node has a deep child y, and some node of W off the way is not y | push y; Lemma S (a) |
| E4 | else | exactly one node w of W is off the way, it is a child of a low node −i, and it is the only deep child of any low node. Push its brothers. **w = P−i, a child of w on P−2i, z = P+2i.** Lengths P, i, 2i; numbers i, 2i |

**No node of W off the way.** Every node off the way has an even number of children, all are 1s. At all ends push one child where the number is odd. So there are only groups of the first row, and only the constants of the row. The low node in question is −i.

| row | when | numbers | lengths |
|---|---|---|---|
| F1 | a low node has ≥ 2 children f, h | f = P−i, h = P−2i, z = P+2i | P, P−i, 2i |
| F2 | a top node has a deep child y | push y; it is a low node now, with ≥ 2 children: F1 | |
| F3 | a low node has one child f, and i is odd or a pile is in W | f = P−i, z = P+i | P, i |
| F4 | no pile in W, and every branch is a leaf | push all leaves; z = 2P, the smaller pile on P | P |
| F5 | no low node has a child, both piles in W, and the last top node x with a child has an even number of low nodes after it | steps of two, §7 | |
| F6 | else | Lemma S (b) | |

*F1 to F3 and E4, parity.* Here P is not free. Count the inside: M−1 = a + b + (nodes inside). A branch in which every node has an even number of children has an odd number of nodes; that of w in E4 has an even number. So, mod 2, with k the number of piles in W:

* F1, F2, E4: M−1 ≡ k, so P = M+1−2i ≡ k. F3: M ≡ k, so P = M+1−i ≡ k+i+1.
* P even: nothing to check.
* P odd in F1, F2, E4: k = 1. The sign is 1 in F1 and F2 (number P−2i against length 2i), 0 in E4 (also P−i against i). So in F1, F2 the pile in W goes on P, in E4 the other one.
* P odd in F3: i odd and k = 1, or i even and k = 2. The sign is 1: a pile in W goes on P.
* So F3 is missing only for k = 0, i even. ✓

*F4, every size.* a + b = M−1 = 2P−2 and both are even (k = 0). The pile on P takes its leaves in pairs {x, P−x}; a ≤ P−1, and a ≤ P−2 if P is even.

*F6: a tuner and an even sum can be had together.* Let c_k be the number of nodes of W among x_k, x_(k+2), … on the way; z has degree 3 and is not in W. Pushing one child of x_(k−1) changes the sum by c_k.

* *k = 1.* By F3 no low node has a child. A child of a top node is the tuner. Exchanging the piles changes the sum by 1. ✓
* *k = 2,* x (the last top node with a child) has an odd number of low nodes after it; no low node has a child, so v is top. The two piles add an odd number, so the nodes of W on the way must add an odd number, S. If S is odd with nothing pushed, push nothing. If S is even, push one child of a top node whose c is odd, and keep some other child of a top node as tuner. x itself has c odd. So this fails only if x is the only node with a child, and has one. Then S was odd already. *Proof:* number v = 0, so that x_(2t) is t and x_(2t+1) is N−t; let the way have U low nodes. If x = v then U is odd and all nodes of the way are in W, so N is odd, and S = UN + U(U−1) is odd. If x ≠ v, v would have no child and be a leaf. ✓
* *k = 0.* Some pile or a child of a low node is deep (F4, F2). By F1 and F3 every low node with children has one child, and i even; here i ≡ 1 + c, so its c is odd. By the [free-shift lemma](zero_middle_repair.md), if the sum is odd with nothing pushed, some node with a child has c odd. *A deep pile* goes on 1 and is the tuner; push one child, or none. *No deep pile:* let y be the deep child of a low node. Push y; its child is the tuner. If the sum is even, good. If another node with a child has c odd, push that too. Otherwise the sum with nothing pushed is even. If a top node has a child, push nothing. If not, all top nodes are bare; any other low node with a child would have c odd; so y hangs at v, the way is bare, and i is even. Then W has 1 + 2(i−1) nodes, N is even, and with y pushed the sum is (i−1)N, even. ✓ ∎

## 7. Steps of two: the piles on 0 and 2

Row F5. Push all children of nodes of the way, but for one leaf f of x. Then M−1 = a + b + 1 + (branches of the piles) is odd, so z = M+1 is odd, and so is g, the number of x, as g − z is the number of low nodes after x. Only the piles have further branches. Give all their nodes even numbers, and f an odd one. Put h = g − f, even.

* *Odd numbers:* z−2 waits, as its length is used. Above f each pays the length two below, at 2. Below f each pays itself, at 0. At the bottom 1 has length 1 at either pile.
* *Even numbers:* above h each pays itself. The length h is used; below it each pays the length two below, at 2. The last, 4, pays 2; the number 2 is the pile.
* *Branches:* a child of the pile on 0 above h; a child of the pile on 2 below h; children of u in pairs x, x′ with x + x′ = u if both are above h, x + x′ = u+2 if both are below. For this u/2 must not be close to h: choose u so.

With r nodes of the branches below h, the pile on 2 gets (z+g)/2 − f − 2 − r leaves, or one more with the number 1. As f runs through the odd numbers this takes every value. ∎

*Why one step would not do:* with the piles on 0 and 1, both in W, the sum is odd for every choice of pushes; on 0 and 2 they do not change it.

## 8. What was checked

[`run.sh`](../src/glue/two_piles/run.sh). All **Observation**. No step of the proof is machine-only.

**The list as written, without a second try:** [`written.py`](../src/glue/two_piles/written.py). One pass per tree; where the page fixes something, it is fixed; where it says "free", the first value is taken that avoids what is in use; a clash anywhere is counted as a failure. The piles have up to 10 to the power several hundred leaves, in all residues mod 4, with ratios up to 10²⁰. So leaves are not written down there; tested are the conditions of §3, §5 and §7, and the sign and size of p. In "full" the class rows are also written out leaf by leaf and tested from the edges.

| what | trees | failures |
|---|---|---|
| `all`: every rest of 3 to 7 nodes, every place of the piles and of v, sizes in every residue mod 4, five ratios | 53,840 | 0 |
| `random`: rests of 6 to 24 nodes | 2,000 | 0 |
| `ways`: long ways, to 11 edges | 4,000 | 0 |
| `odd`: aimed at P odd (§4) | 4,500 | 0 |
| `even`: aimed at F2 to F6 | 12,000 | 0 |
| `full`: class rows, every leaf written down | 150 | 0 |

Every row of §6 occurs. In §4 the sign was decided 1,414 times by A or B, 146 times by thirds or halves, 208 times by a group (2x, x), 143 times by a row four or five, 55 times by z in B2.

*This pass changed the page.* An earlier program took the row from the list, but drew free numbers, and for P odd one of several pushes, again until they fitted. It labelled everything, and hid two gaps in the text: **§4 had no case for a 2 left over at an inner node, nor said that the deciding piece must lie deepest;** and Lemma S (a) was silent when w is the parent of the tuner. Both are mended above, and the table is for the mended text. Several other stops were slips of the program (too narrow windows, a parity of δ), not of the list.

**Moderate piles, free numbers drawn again after a clash** ([`two_piles.py`](../src/glue/two_piles/two_piles.py)); the row is fixed by the list; every labelling is tested from the edges alone. This says that labellings of the row's kind exist at these sizes, no more.

| what | trees | not labelled |
|---|---|---|
| every rest of 3 to 8 nodes, piles from 200 times the rest, ratios 1:1, 1:3, 3:1 | 104,448 | 0 |
| random rests of 6 to 24 nodes / long ways | 1,500 / 4,000 | 0 / 0 |
| `linear`: rests of 30 to 150 nodes, piles 120 to 240 times the rest, class rows only | 1,000 | 0 |
| `small`: rest of 3 nodes, piles from 2 up to 16 | 675 | 0 |
| rest of 4, up to 20 | 4,332 | 72, smaller pile 2 or 3 |
| rest of 5, up to 14 | 7,267 | 274, smaller pile 2 to 5 |
| rest of 6, up to 8 | 7,056 | 688, smaller pile 2 to 6 |

Not labelled with piles of 2 to 6 leaves means: not by this row in 400 tries. The random numbers are seeded, so each command gives the same counts every time. By the exact search of [an earlier page](zero_many_piles.md) small exceptions other than D(a,b) were not seen for a, b ≥ 3.

## 9. Size

*Class rows, sketch.* T and c need to avoid O(n) values, as all their fractions have denominators at most 5; so they can be taken O(n). Each free number avoids O(n) values out of P. Only the doubling 2h along a bare arm is not linear; three bare nodes in a row get t, t−h, 2t−h instead, t free, and 2t−h is owed (Folz's path of three). The program does this. So piles of a constant times n are enough. F1 to F3, E4 and D3 have only free pairs; F4 needs no size.

*Rows with steps.* Without classes, numbers in a branch must add up: if every node has two children, the numbers below u have the sum u at each level. So a branch with m end nodes needs u of order m² with this method, and no linear size can come from it unless part of the branch is placed mod something. That is the next obstacle, and it is the same for one giant pile.

## 10. For the next reader

* *Press first:* the speeds in Lemma S; §4, case 2, the choice of the deciding piece; C3 with P odd.
* F6, k = 0: the last sub-case (push nothing, a child of a top node as tuner) never came up in the runs.
* *With [Theorem MP](proofs/theoremG_B.md) and the statement on three or more piles* ([referee A](../tools/meet/referee/theoremT_A.md): does not stand as written, mends given for three) this does not yet close "two giant piles" inside Van Bussel's conjecture for large trees: there H must be a constant, and the rows with steps give H(n). What is left is exactly: D = 2, and A1, B4, D1, D2, E1 to E3, F5 or F6.
* *Lead:* in A1 (z has a branch) P is free and a class row exists; only its parity is open (P even needs the number of z even if a single 1 is left over at z; P odd needs §4). I expect A1 to become a class row, and so linear.

### A shorter §4, if the lemmas of the one-pile page stand

[Lemmas 2 to 4 on one giant pile](zero_one_pile.md) (one author, no referee) number branches so that the numbers, as distances from the pile, are the same set as the lengths. This does not use that there is only one pile. Nothing above depends on it; it would shorten §4.

* *Why it fits here.* Count from p. The low node −j is then at distance P+j, a "head". Let its branches have distances d and lengths d, the same set, all between j and P. In our coordinates the numbers are P−d. So each class is used as often by a number as by a length, no number above P is used, and P may be even or odd.
* *What it saves.* By Lemma 4 a low node with a *deep* branch (an odd number of children at some node at distance 2 or more from the root of the branch) closes completely. So it is no longer awkward, and **P can be even unless some awkward low node has only shallow branches.**
* *What is left of §4.* If no branch at an awkward node is deep, a 2 below y is a child of y. As y has exactly one child left over, and that one has nothing left over, this 2 sits in a group at y. So only A or B, the group (2x, x), and z in B2 remain. The sub-cases "mod 60" and "row four or five", the ones a referee should press, disappear.
* *Count* ([`shallow.py`](../src/glue/two_piles/shallow.py) 1000, the case list only, not the lemmas): of 1,058 trees with P odd, 553 no longer need it; in the other 505 A or B decides 490 times, z 15 times.
* *Not saved:* F1 to F6 and D2, where P, or the sum over W, is forced by the count; and low nodes with shallow branches only.
* *Lead for the size of the step rows (not worked out).* Between the two ends of the tuner's stretch each free number pays itself at 0, outside it at u. So branches that are self-paid from u could be placed outside the stretch, x below it and g−x above it, without halving. If Lemma 1 there (linear size) can be confined to those two zones, A1, D1, D2 and E1 to E3 would become linear. The parity in Lemma S has to be done again.

## 11. Guess against result

**Guess, formed while reading the page before, and before the first program:** (1) distance other than 2: P even removes the parity (80%). (2) z bare: the row with piles on 0 and 1 settles all but short families, which need a hand-made row each (60%). (3) Linear size for all rows: 20%.

**Result.** (1) True, except at awkward low nodes, where P is odd and the sign must be steered (§4). (2) The other way round: the low-branch row settles nearly all, and steps of one are needed mainly when a node of W is off the way. One family needed a new row (piles on 0 and 2). (3) Half: the class rows.
