# Graceful trees obtained by joining trees with an edge at chosen nodes (reader B)

**What is shown.** Let A be a caterpillar with at most 3 edges at every node from the classes of README §42, x any node of A (one possible exception), and s the number of nodes with the colour of x. Then A joined by the edge xy to **any** node y of **any** graceful tree B with |B| ≤ 2s is graceful; if B has an α-labelling and y's colour has at most s nodes in B, the new tree has an α-labelling (Theorem 1).
The step can be repeated, without limit and also with smaller pieces (Theorem 2). A lobster with at most 3 edges at every node may stand between two trees much smaller than itself (Theorem 3), and lobsters may be hung by an end of the spine, with an exact list of exceptions (Theorem 4).

**Credit for the method.** The joining rule is **Classical** (Kotzig 1973, Lemma 5; with B only graceful, Chen, Lu and Yeh 1997, Theorem 1). Doubling (Theorem 5) is Broersma and Hoede 1999, with Luiz 2018. What is added is the *supply of places*: README §42 to §43.3 say that a chosen node can take the number the rule asks for.

**Prior work.** The statements were not found in Lapierre and McGuinness 2015, Barrientos and Minion 2019, or Broersma and Hoede 1999, as read. **Unread:** Luiz, Campos and Richter 2019, and Sethuraman and Murugan 2016. Details in §9.

![a lobster of 23 nodes between a caterpillar of 17 and a tree of 7](../../figures/new_trees_middle.png)

*Theorem 3 at work: the large piece is in the middle. 47 nodes; the new edges have the lengths 7 and 30.*

**Verdict: proof complete, my check passes** (§10). The status word is for the helm. What each part rests on:

| Statement | Read by | Status until the helm enters it |
|---|---|---|
| Theorem 1; Theorem 2 with (i); Theorem 5; Corollary | first writer, referee A, me | proof complete |
| Theorem 2 with (ii); Theorem 3; Theorem 4 | statement found by referee A (**Conjecture** there); full proof here by me | proof complete; **Conjecture** until a second reader has passed this text |
| Lemma 4 by hand (referee A had it by program); the odd node in Theorem 3; Theorem 6 written out; §8 by hand | me only (Theorem 6: argument by referee A) | the same |

First writer: [`new_trees_from_placement_26dec.md`](../new_trees_from_placement_26dec.md). Referee A: [`new_trees_A.md`](../../tools/meet/referee/new_trees_A.md).

**Helm note (26 Dec).** A second referee passed the statements marked Conjecture above ([report](../../tools/meet/referee/new_trees_onB.md)); they are entered as Proved in README §44. Its two wording repairs: in the opening, "a lobster with at most 3 edges at every node" means class K with n ≥ 19 (and (M) for Theorem 3); in §8, last paragraph, for the paper's Theorem 3.1 read s ≥ max(|X|, |Y|).

## 1. Words

* **Side, place, depth.** The two colour classes of a tree are its sides. In an α-labelling with N nodes one side has the lowest numbers, the other the highest. The *place* of a node is its distance from the end its side touches: number t on the low side has place t, on the high side N − 1 − t. The *depth* is (size of the side) − 1 − place.
* **x takes a place** = some α-labelling has x on that place. Complement (t → N − 1 − t) and turning inside out (place → depth) keep α-labellings; so places may be read with either side low.
* **Distance of y from an end**, in a graceful labelling of B: y's number or |B| − 1 minus it.
* **Two-node**: a node with exactly 2 neighbours. **Odd-degree node**: one with 1 or 3.
* **Class C**: caterpillars with at most 3 edges at every node in which, on the path of all nodes that are not leaves and with the two ends of that path set aside, no three two-nodes follow each other; and either n ≥ 14,000, or n ≥ 16 and the colours can be named so that in every stretch of the path the two-nodes of the second colour are at most 2 more than those of the first. The **exceptional node** of such a tree is its two-node, if it has only one; otherwise there is none.
* **Class K**: lobsters and caterpillars with a spine on which every node is bare (letter 0), has one leaf (1), or has one leg of 2 nodes (2), with no three bare ones in a row. The tree is written as the word of its letters. a and b are the first and the last spine node. (A first letter 0 makes a a leaf.)
* **Free** node of a word in K: not a, not b; if a is a leaf, also not one of the next two spine nodes; the same at b.
* **Condition (M)**: some colour has both a free two-node and a free node of odd degree.

**(M) in plain words.** (α) *If neither a nor b is a leaf and n ≥ 19, (M) holds except for 1 1 … 1 and for the words 2 0 2 0 … or 0 2 0 2 … with every end letter 0 replaced by 1.* In particular it holds for every caterpillar with both ends leafed and a bare spine node. (β) *With any ends and n ≥ 25, (M) holds unless the word without its first three and last three letters is 1 1 … 1 or has 2 and 0 in turn.*

*Proof.* (β) is Lemma 1 of [T's file](lobster_anyletters_26dec.md): all nodes of the letters left are free. (α) n ≥ 19 gives at least 7 letters, so at least 5 inner ones, all their nodes free. An inner 1 gives a free odd-degree node on each side. So with an inner 1 and an inner 0 or 2, (M) holds. If all inner letters are 1: a letter 2 at an end adds a free two-node, the middle of its leg; so both ends are 1.
If all are 0 or 2: neighbours 2 2 give both kinds on one side; neighbours 0 0 give two-nodes on both sides, and some inner 2 gives odd-degree nodes. So 0 and 2 alternate. Then the free odd-degree nodes are on one side X, the free two-nodes on the other, Y. An end letter 2 next to a 2 has the middle of its leg on X: (M) holds. An end letter 1 next to a 0 has its leaf on Y: (M) holds. The other two cases (2 next to 0, 1 next to 2) mix nothing. ∎

## 2. Statements

**Theorem 1 (one edge).** *Let A be a tree of class C, x a node of A but not the exceptional one, and s the number of nodes with x's colour. Let B have a graceful labelling with y at distance at most s − 1 from an end. Then A and B joined by the edge xy form a graceful tree. This holds for every y if |B| ≤ 2s, so if |A| ≥ 3|B|/2 + 1. If B has an α-labelling in which y has a place at most s − 1 (so always if y's colour has at most s nodes in B), the new tree has an α-labelling.*

With no hypothesis on B: all trees with at most 35 nodes are graceful (Fang 2010, by computer), so any such tree, joined by any edge to a caterpillar of class C with at least 54 nodes (not at its exceptional node), gives a graceful tree.

**Theorem 2 (rows).** *Start with a graceful tree A₀. For i = 1, …, k join a node x_i of A_i to a node y_i of A_{i−1} by an edge, where A_i and x_i are as in Theorem 1 or Theorem 4, and s_i is the number of nodes of A_i with the colour of x_i. Let y₁ be at distance at most s₁ − 1 from an end in A₀ (always true if |A₀| ≤ 2s₁). For each i ≥ 2 let one of these hold:*

* *(i) the colour of y_i has at most s_i nodes in A_{i−1};*
* *(ii) A_{i−1} is in class K, has at least 19 nodes and (M), x_{i−1} and y_i are its two spine ends, and s_i ≥ 6.*

*Then the whole tree is graceful. If A₀ has an α-labelling with y₁ on a place at most s₁ − 1, it has an α-labelling.*

So the size of the tree built so far does not matter, and by (ii) the pieces may get smaller. *Simplest case:* caterpillars of class C with equally many nodes of both colours, sizes never decreasing, joined in a row by any edges: α-labellings. (They have no exceptional node, §3.)

**Theorem 3 (a large piece in the middle).** *Let A be in class K, with n ≥ 19 nodes and (M); a, b its spine ends; G the number of nodes with b's colour. Let B have a graceful labelling with y at distance d ≤ G − 1 from an end (always true if |B| ≤ 2G). Let O be a tree of class C and x′ any node of O, the exceptional node included; if d = G − 1, let x′'s colour have at least 6 nodes in O (always true if |O| ≥ 17). Join b to y and a to x′. The new tree is graceful; it has an α-labelling if B has one with y on place d.*

G − 1 is the most the joining rule can give. O and B may be much smaller than A.

**Theorem 4 (lobsters, by an end of the spine).** *Theorem 1 holds with A in class K, n ≥ 19, and x = b the last spine node, except for the words in this table, where b takes exactly the places given:*

| word | n mod 8 | places of b |
|---|---|---|
| 0 1 1 … 1 | n odd | the even ones |
| S … 0 2 (n ≡ 1 mod 4) | 1; 5 | the even; the odd ones |
| S … 2 0 (n ≡ 2 mod 4) | 2; 6 | the even; the odd ones |
| S … 2 1 and S … 2 0 0 (n ≡ 3 mod 4) | 3; 7 | all; **none** (the tree has no α-labelling) |
| S … 2 1 0 (n ≡ 0 mod 4) | 4; 0 | all; all but the lowest and the highest |
| S … 2 1 0 0 (n ≡ 1 mod 4) | 5; 1 | all; all but the lowest and the highest |

*Here S … means: the word begins with 1 or with 0 0, then has 2 0 2 0 2 … up to the ending shown.* For caterpillars the only exception is 0 1 1 … 1, and 18 nodes are enough (Statement N). For an exceptional word the joining rule still works whenever b takes the place it asks for.

**Corollary.** *If some tree is not graceful, a smallest such tree with N nodes has no edge that cuts off a tree A of class C, at a node other than its exceptional one, with |A| ≥ (3N + 2)/5; the same for a tree A of Theorem 4 cut off at b.*

**Theorem 5 (doubling).** *Say that a tree has property P if both colours have equally many nodes and every node takes every place of its side. Let T arise from L by replacing every node by two nodes joined by an edge (a pair) and hanging each old edge on either node of its two pairs. (a) If L has P, so has T. (b) So every tree obtained by repeated doubling from a single edge, from a tree of class C with equal colours, or from a path with an even number of nodes other than 6, has P.
(c) If A has P and B is graceful with |B| ≤ |A|, then A and B joined by any edge form a graceful tree, with an α-labelling if B has one and the colour of the joined node has at most |A|/2 nodes in B.*

**Theorem 6 (a lobster between two arbitrary trees).** *Let L be in class K, its word containing none of 1 1 1 1 1 1, 2 0 2 0 2 0, 0 2 0 2 0 2; a, b its spine ends, G the number of nodes with b's colour. Let P have an α-labelling with a node x′ at depth e, and B a graceful labelling with a node y at distance d from an end. If place e of a and place G − 1 − d of b are each at least 23 places from the lowest and from the highest place of their side (17 if a and b have the same colour, and then the two places must differ), then L with the edges ax′ and by gives a graceful tree; an α-labelling, if B has one with y on place d.*

## 3. What is used

| Name | Statement used | File |
|---|---|---|
| U₂ | trees of class C with n ≥ 16 and the colour condition: every node takes every place of its side; only the exceptional node takes exactly the places 0, 2, 4, … | [`surplus2_25dec.md`](surplus2_25dec.md), README §42 |
| H | the same for n ≥ 14,000 without the colour condition | [`inner_25dec.md`](inner_25dec.md), README §42 |
| N | caterpillars with at most 3 edges per node, no three bare spine nodes in a row, n ≥ 18: the last spine node takes every place; for 0 1 1 … 1 exactly the even ones | [`aprime_24dec.md`](aprime_24dec.md) §8, README §42 |
| T | class K, n ≥ 19: a on place p and b on place q (different if a, b have one colour), both counted from the bottom or both from the top, the smaller at most 4, and if it is 0 the larger at least 5: some α-labelling does it unless the pair is *excluded* (§5); excluded pairs are impossible | [`lobster_anyletters_26dec.md`](lobster_anyletters_26dec.md), README §43.1 |
| 23 | the words of Theorem 6: a and b take together any two places at least 23 from both extremes (17 and different, if on one side) | [`lobster_middle_low_B_26dec.md`](lobster_middle_low_B_26dec.md), README §43.2 |
| Cattell | in a path with an even number of nodes, not 6, every node takes every place of its side | Discrete Math. 307 (2007), Theorem 2, **Classical** |

43.3 (α-labellings of all lobsters with at most 3 edges per node, five trees and one family aside) is needed for no proof. It supplies trees B for the α form of Theorem 1.

**The exceptional node** v: all other nodes have odd degree. Counting the n − 1 edges at their ends on v's side (size g, the other g′) gives g + g′ − 1 ≡ g − 1, so g′ is even; counting on the other side gives g + g′ − 1 ≡ g′, so g is odd. Hence it does not occur with equal colours, and its *depths* are also 0, 2, 4, ….

**Sizes.** With at most 3 edges per node a side of s nodes has n − 1 ≤ 3s. So s ≥ 5 for n ≥ 16 and s ≥ 6 for n ≥ 17. In K with n ≥ 19 the side of a spine end has at least 7 nodes (T's file, §1).

## 4. The joining lemma

**Lemma 1.** *Let A have an α-labelling with x at depth d, and B, with β nodes, a graceful labelling with y at distance d from an end. Then A and B joined by xy have a graceful labelling in which*

1. *every node of A on place t has the number t or N − 1 − t, where N = |A| + β: its place is now its distance from an end;*
2. *if the labelling of B is an α-labelling with y on place d, the new one is an α-labelling, and every node of A keeps its place.*

*Proof.* By complement let x's side be the low one, with s nodes; x has the number s − 1 − d. By complement in B let y have the number β − 1 − d (in clause 2: let y's side be the high one). Add β to the high numbers of A and s to all numbers of B.
*Numbers:* 0, …, s − 1 from A, s, …, s + β − 1 from B, then the rest of A. *Lengths:* B keeps 1, …, β − 1. Every edge of A joins a low to a high node and grows by β, to β + 1, …, N − 1. The new edge has (s + β − 1 − d) − (s − 1 − d) = β. Low numbers of A are unchanged, high ones keep their distance from the top: clause 1.
In clause 2 the low nodes of A and of B have together the lowest numbers, the high ones the highest, and xy joins low to high. ∎

(Kotzig 1973, Lemma 5; Chen, Lu and Yeh 1997, Theorem 1: **Classical**.)

**Lemma 2 (size).** *If x takes every place of its side, of s nodes, then Lemma 1 can be used for every y at distance at most s − 1 from an end; so for every y if |B| ≤ 2s.* The smaller of the two distances of y is at most (|B| − 1)/2 < s. ∎

## 5. Which places the spine ends of a lobster take

**Excluded** (T's file, §2). For a pair of places of a and b the *known* nodes are: a and b; and if a (or b) is a leaf on the lowest or highest place, its neighbour, which is then forced to the same extreme of the other side; and if that neighbour is a two-node, the next spine node, forced to the second place from that extreme. On each side add the places of the two-nodes; mod 2 this sum is known if all two-nodes of the side are known, or if all its odd-degree nodes are.
The pair is excluded if both sums are known and the total is not ≡ (g − 1)(g′ − 1), g and g′ being the sizes of the sides. (In every α-labelling the total is ≡ (g − 1)(g′ − 1).)

**Lemma 3.** *Under (M) no pair is excluded.* Free nodes are never known. So on the side given by (M) neither all two-nodes nor all odd-degree nodes are known. ∎

**Lemma 4.** *Let w be in K with n ≥ 19. If w is not in the table of Theorem 4, b takes every place q of its side, and for q ≥ 1 with a on one of the places 1, 2, 3, 4. If w is in the table, b takes exactly the places given there.*

*Proof.* Fix q. **Two places for a, of different parity.** If q ≥ 1, a may be asked for any p in {1, 2, 3, 4} other than q; both parities occur, and T speaks about (p, q). If q = 0, count from the top: b has depth G − 1 ≥ 6, and a may be asked for the depths 1, 2, 3, 4; T speaks about these pairs. In all cases a is on neither extreme place, since its side has at least 7 nodes; so a forces nothing, and the known nodes are a, b and at most two more, u and z, next to b in the spine; they and their places do not depend on p.

*When is every such p excluded?* Let X be a's side and Y the other. Number the letters 1, …, L (L ≥ 7, as a letter has at most 3 nodes); spine nodes with odd number are on X. X has at least 7 nodes and at most 4 known ones, so not both kinds of its nodes are all known. If the sum on X uses a's place, going from p to a place of the other parity changes the total, and one of the two is not excluded. So all p are excluded only if

> (I) a is a two-node and all odd-degree nodes of X are known; or (II) a is a leaf and all two-nodes of X are known;

and also (Y) all two-nodes of Y, or all odd-degree nodes of Y, are known; and the count is then wrong for all p alike. Known nodes are spine nodes, with numbers 1, L, L − 1, L − 2 only; leaves of letters 1 and the nodes of legs are never known (**never-known** below).

**(I)** The first letter is 1 or 2. A 2 has its leg end on X, never known. So it is **1**. At an even number the letter 1 (leaf on X) is impossible, at an odd number from 3 on the letter 2 (leg end on X). An inner letter 1 at an odd number must be known. So, apart from u and z, the letters are 0 at the odd numbers from 3 on, and 0 or 2 at the even ones.
The numbers 2, 3, 4 are below L − 2, so these letters are not u or z: letter 3 is 0, and letters 2 and 4 are not both 0 (no 0 0 0). So one of them is a 2, whose leg end is on Y and never known. So by (Y) all two-nodes of Y are known: every inner 0 at an even number is u or z. Hence w = 1 2 0 2 0 … up to the last letters:

* last letter 2: its number is even (a leg end on X is impossible), b alone is known: **… 0 2**;
* last letter 1: its number is odd (its leaf must not be on X): **… 2 1**;
* last letter 0, number odd. If only b is known: **… 2 0**. If u, z are: u is 2 (then z is not known: … 0 2 0, as before) or u is 0 and z, at an odd number and not 0, is 1: **… 2 1 0 0**, for q extreme only;
* last letter 0, number even. If only b is known, u's letter is 0: **… 2 0 0**. For q extreme, u may be 1 instead: **… 2 1 0**; or u = 0, z = 2: … 2 0 0 again.

**(II)** The first letter is 0. At an even number the letter 2 is impossible (leg middle on X). An inner 0 at an odd number must be u or z.

*All two-nodes of Y known.* Then a 2 at an odd number is impossible too (leg middle on Y), and an inner 0 at an even number must be u or z. So w = 0 1 1 … up to the last letters, and these are … 1, … 1 0, or … 1 0 0 (u = 0; q extreme).

*All odd-degree nodes of Y known.* Then a 1 at an odd number is impossible (leaf on Y), and an inner 1 at an even number must be u or z. So w = 0 0 2 0 2 0 …: as a tree this is 1 2 0 2 0 …, with a now the leaf of the letter 1. The last letters, in the same way: last letter 2 has an odd number (**… 0 2**); last letter 1 an even one (**… 2 1**); last letter 0: **… 2 0**, **… 2 0 0**, and for q extreme also **… 2 1 0**, **… 2 1 0 0**.

*The counts.* **0 1 … 1 0** has no two-node; all degrees are odd, so g ≡ g′ ≡ n − 1 ≡ 1 (n is even) and the count is right. **0 1 … 1 0 0** has one two-node, u, on an extreme place; by §3 that is an even place and (g − 1)(g′ − 1) is even: right. **0 1 … 1**: b is the only two-node, so the count is right exactly for q even.

For the words S … let k be the number of letters 2, Q the colour of their spine nodes, R the other. The part S up to the last 2 has 2k + 1 nodes on Q, all of odd degree while something follows, and 2k on R, all two-nodes (the first spine node with a leaf, k leg middles, k − 1 bare nodes). With the endings:

| ending | nodes on Q, R; n | two-nodes | total, mod 2 | (g − 1)(g′ − 1) | right for |
|---|---|---|---|---|---|
| … 0 2 | 2k + 1, 2k; 4k + 1 | all R; b on Q | k(2k − 1) + q ≡ k + q | 0 | q ≡ k |
| … 2 0 | 2k + 1, 2k + 1; 4k + 2 | R without b | k(2k + 1) − q ≡ k + q | 0 | q ≡ k |
| … 2 1, … 2 0 0 (one tree) | 2k + 2, 2k + 1; 4k + 3 | all R | k(2k + 1) ≡ k | 0 | k even |
| … 2 1 0 | 2k + 3, 2k + 1; 4k + 4 | R without u | k + (place of u) | 0 | q extreme: k even |
| … 2 1 0 0 | 2k + 3, 2k + 2; 4k + 5 | R without z, b; u on Q | (k + 1)(2k + 1) − z − q + u | 0 | q extreme: k even |

In the last two rows, for q = 0: u is on 0, z on 1, and the total is ≡ k. For q highest: in … 2 1 0 u is on 2k; in … 2 1 0 0 q = 2k + 1, u is on 2k + 2, z on 2k: again ≡ k. For the other q these two words are not of the kind found above, so some p is not excluded.
The parity of k is read from n: k = (n − 1)/4, (n − 2)/4, (n − 3)/4, (n − 4)/4, (n − 5)/4. This is the table of Theorem 4.

Where the count is right, or w is not listed, some p is not excluded, and T gives the labelling. Where it is wrong, the place is impossible: in the first three rows of S … and for 0 1 … 1 the total uses only q, whatever p is; in the last two rows an extreme b forces u and z, whatever p is. ∎

This replaces referee A's program `par4.cpp` for all sizes from 19 on, 19 to 24 included.

## 6. Proofs of Theorems 1 to 4 and 6

**Theorem 1.** By U₂ and H x takes every place, so every depth d ≤ s − 1. Use Lemmas 1 and 2; for α, clause 2 with d = y's place. From |A| − 1 ≤ 3s: if |A| ≥ 3|B|/2 + 1 then 2s ≥ |B|. For |B| ≤ 35: 3 · 35/2 + 1 = 53.5. ∎

**Theorem 4.** The same with Lemma 4 (N for caterpillars of 18 nodes). A spine node has at most 3 edges, so |A| − 1 ≤ 3s again. ∎

**Corollary.** The other part B is a smaller tree, so graceful, with |B| = N − |A|. |A| ≥ (3N + 2)/5 is the same as |A| ≥ 3|B|/2 + 1. ∎

**Theorem 3.** Put q = G − 1 − d, so b on place q has depth d. Take

| q | ≥ 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| p | 0 | 2 | 2 | 4 | 2 | 5, or 6 if x′ is the exceptional node |

These places of a exist (its side has at least 7 nodes), differ from q, and T speaks about (p, q). By Lemma 3 it is not excluded. Join A outside B by Lemma 1. Now a is at distance p from an end. Join O outside, with x′ at depth p.
*x′ has that depth.* If x′ is not exceptional it takes every depth up to (size of its side) − 1: at least 4 always, and at least 5 with 6 nodes of its colour. If it is exceptional, it takes the even depths; p is even, p ≤ 4 exists, and for p = 6 its side has odd size (§3), at least 6, so at least 7. For α use clause 2 twice. ∎

**Theorem 2.** Build from A₀, each new piece outside. After step i − 1 every node of A_{i−1} has its place as its distance from an end (Lemma 1), whatever lies inside.
(i) The place of y_i is at most (nodes of its colour in A_{i−1}) − 1 ≤ s_i − 1, and x_i takes every place: Lemma 1 applies.
(ii) At step i − 1 the piece A_{i−1} was asked for x_{i−1} at some depth. Ask in addition for y_i on the place p of the table above (5 for q = 0): possible by T and Lemma 3. So y_i is at distance at most 5 ≤ s_i − 1. (Such an x_{i−1} takes every place, by the same table.)
For α use clause 2 each time: places are kept. In the simplest case start with the α-labelled A₁. ∎

**Theorem 6.** By 23 L has an α-labelling with a on place e and b on place G − 1 − d, that is at depth d. Join L outside B; a is at distance e from an end. Join P outside, x′ at depth e. For α clause 2. ∎

## 7. Proof of Theorem 5

(a) Let L have k nodes, k/2 of each colour (so k is even; nothing is asked of k/2). Fix a colour of T, to be low, and a node v of it, in the pair of x. Let f be an α-labelling of L with x's colour low, and c = 0 or 1. The low node of the pair of y gets

> 2f(y) + c if f(y) < k/2, and 2k − 1 − c − 2f(y) if not; its partner gets 2k − 1 minus that.

*Numbers:* over the two halves the low nodes get c, c + 2, …, k − 2 + c and 1 − c, 3 − c, …, k − 1 − c: together 0, …, k − 1. *Old edges:* the colours of T alternate, so an old edge between the pairs of y and z joins the low node of one to the high node of the other; one of f(y), f(z) is below k/2 and one is not, and in both cases the length is 2|f(y) − f(z)|. These are 2, 4, …, 2k − 2.
*Edges inside pairs:* |2k − 1 − 2c − 4f(y)|. The values run down from 2k − 1 − 2c in steps of 4; the positive ones are the odd numbers up to 2k − 1 of one class mod 4, the negative ones give the other class: k different odd numbers up to 2k − 1, so all. This is an α-labelling, and v has the number 2f(x) + c. As f(x) runs through 0, …, k/2 − 1 (property P) and c through 0, 1, v gets every place 0, …, k − 1.
(b) A single edge has P. Class C with equal colours: U₂, H and §3. Even paths: Cattell. Repeat (a). (c) Lemmas 1 and 2 with s = |A|/2. ∎

**What is Luiz's:** the formula with both values of c is on pp. 67–68 of the thesis (2018), and that doubling keeps α on a balanced contree is Theorem 4.13, pp. 106–108; so (a) is a few lines from there. Added here: running f(x) through all its values, the seeds of README §42, and (c).

*Even paths.* I looked for a short induction in place of the citation and did not find one: a cut leaves the two pieces with v and an end of the path to be placed together. What comes free: doubling a single edge again and again gives paths with 2, 4, 8, 16, … nodes, and doubling a path of k nodes gives the path of 2k; so only paths with 4j + 2 nodes need Cattell.

## 8. No tree in common with Lapierre and McGuinness, by hand

*Claim. A tree in which a caterpillar A hangs by one edge xy (n ≥ 16, at most 3 edges per node, no three bare spine nodes in a row, x any node), or a tree A of class K with n ≥ 21 hangs by its spine end x, is not one of the trees that paper labels with the strongly graceful trees it names.*

It relies on the first writer's [account of the paper](../new_trees_from_placement_26dec.md) (§7 there), which I have not seen: rooted trees, all of whose leaves are equally far from the root, are glued to the nodes of an inner tree H. In their Theorem 1.2 every node of H has at least 2 edges outside H, one node v₀ at least 1; in Theorem 3.1 a node with h ≥ 2 edges in H has at least 2(h − 1) outside.

*Set-up.* Let S be the part of H in A: empty, or connected. All leaves of A outside S, x aside, are equally far from S (from x, if S is empty); call the distance D. Nodes of A have at most 3 edges, x at most 4 with xy. In 3.1 only x can have two edges in H, and only if it has 3 in A. In 1.2 only x and v₀ can have two or more. So S has at most 4 nodes; if x is not in S at most 3, and 3 only in 1.2.

*Caterpillars.* If a leaf other than x hangs outside S on a spine node of S, D = 1, and beyond S there is at most x on a bare end: few nodes (at most 12). Otherwise look at the spine beyond S on one side. All its inner nodes are bare, a node that carries x aside, because their leaves would be nearer than those at the end. So it has at most 3 spine nodes and 5 nodes; **if x is a leaf there**, at most 9.

* *x not a leaf beyond S:* at most 4 + 5 + 5 = 14 nodes, one more if x is a leaf hanging on S (then S has at most 3).
* *x a leaf beyond S, and S has 3 nodes (Theorem 1.2):* they are three spine nodes with 3 edges each, the middle one with a leaf: D = 1, at most 12.
* *x a leaf beyond S, S at most 2 nodes.* If the other end is not empty, D ≤ 4 there. On x's side, if the last spine node has a leaf other than x, there are at most 3 spine nodes, 6 nodes. If not, x is its only leaf, and the one other leaf is at distance D ≤ 4: at most 3 + 2 + 1 spine nodes and 2 leaves, 8 nodes. In all 2 + 5 + 8 = **15**. If the other end is empty, at most 2 + 9 = 11.

(S empty: x or the node of x in the place of S; fewer nodes. S = one leaf, or a leaf and its node: counted above, the leaf in S.)

*Class K, x = b.* Beyond S, on the side without x, a letter 1 is at distance D − 1 from S, a letter 2 at D − 2, all others are 0. No three zeros: at most 0 0 2 1 0, 8 nodes. On the side with x a last 0 is free: at most 0 0 2 1 0 0, 9 nodes. If x is not beyond S there is only one side: at most 4 + 8 nodes and what hangs on S, at most 15 in all.
If x is beyond S and S has 3 nodes, all have 3 edges, D ≤ 2, few nodes. Otherwise S has at most 2 nodes. If S lies in a leg or a leaf, the spine node that carries it comes on top: at most 2 + 1 + 17 = **20**. If S has one spine node, at most 2 + 17 = 19; two spine nodes, fewer. ∎

Both bounds are sharp for this argument: [`common.cpp`](check_new_trees/common.cpp) (every word, every S) leaves two caterpillars at 15 nodes and none at 16 to 20; four words at 19 nodes, one at 20 (0 1 2 0 0 2 0 0 2 1 0 0), none at 21 and 22. **For lobsters of 19 and 20 nodes nothing is claimed.** The first writer's `lm_check.py` is not needed.

*Used as B.* If the paper's inner tree H keeps the lowest |X| and the highest |Y| numbers, as reported, then by Theorem 1 a caterpillar of class C with s ≥ |Y| may be joined to any node of H. (On the first writer's reading of the paper.)

## 9. Credit and prior work

**Method credit.** Joining rule: Kotzig 1973, Lemma 5; Chen, Lu, Yeh 1997, Theorem 1. Doubling: Broersma and Hoede 1999, Theorem 3; Luiz 2018. Zigzag labelling of caterpillars: Rosa 1967. Count mod 2: Brinkmann, Crevals, Mélot, Rylands and Steffen 2012, Theorem 1.1. Even paths: Cattell 2007. The method of README §43.3: Younso (hexagon 2611.01156). Gluing at 0 (d = 0): Huang, Kotzig and Rosa 1982.

**Prior-work status** ("not found in the sources searched", nothing more):

| Statement | Read, not found | Nearest |
|---|---|---|
| Theorems 1, 2 | Lapierre, McGuinness 2015; Barrientos, Minion 2019; Broersma, Hoede 1999; Gallian's survey, 29th ed., trees section | Shan and Zhong, arXiv:2605.14295, Theorem 2: a path joined by its *end* to any y, same kind of bound. Single trees in common: rows made at 0 and at the gap (Barrientos, Minion), pieces with a perfect matching (Broersma, Hoede with Cattell) |
| Theorems 3, 4, 6 | the same | none seen |
| Theorem 5 | (a) as such in none | Luiz 2018, see §7 and the table below |

**Not reached:** Luiz, Campos, Richter 2019, *On α-labellings of lobsters and trees with a perfect matching* (by its abstract in search results: lobsters with at most 3 edges per node, "without Y-legs", have α-labellings; it may touch Theorem 5 and the lobsters of 43.3); Sethuraman, Murugan 2016 (survey only); Venkatesh, Balasubramanian 2018 (survey only); Edwards and Howard's survey; a Duke manuscript on extending paths; Mavronicolas and Michael 2009 (abstract only). Two more web searches of mine on 26 Dec found nothing nearer.
A 2026 preprint by Younso (hexagon 2612.01789, not checked by us) claims that every tree above some unstated size is graceful; it would contain the graceful statements for large trees, without a bound and without α.

**Theorem 5, credit in detail** (first writer's §9, unchanged in substance):

| Source | Page | What it says | For (a) |
|---|---|---|---|
| Broersma, Hoede 1999 | 185 | the doubling | the tool |
| Luiz, thesis 2018 | 67–68 | doubling from any graceful labelling of the contree, either parity for one node | every number, graceful form: one line away, not said |
| the same | 73, Theorem 3.6 | contree 0-rotatable, then the tree | number 0 only |
| the same | 106–108, Theorem 4.13 | α is kept on a balanced contree | with pp. 67–68 it gives (a) |
| Luiz, Campos, Richter 2020 | 1669–1670 | doubling for the number 0; caterpillars with a perfect matching are 0-rotatable | not combined; no α form |

## 10. The check, and what stays machine-only

`sh notes/proofs/check_new_trees/run.sh` (about a minute on 4 cores; g++ and python3 only). Whole trees are built by the text and tested from the definition: numbers 0, …, N − 1 once each, lengths 1, …, N − 1 once each, and for α every low number below every high one. [`find.cpp`](check_new_trees/find.cpp) only proposes labellings of the pieces; [`check.py`](check_new_trees/check.py) tests each of them.

| Part | Count; nothing wrong, nothing missing |
|---|---|
| Lemma 3, Lemma 4 and (M) (α) against the definition of "excluded" | every word of 19, 20, 21 nodes: 127,576 |
| Lemma 4 on real labellings | the 60 exceptional words of 19 to 30 nodes, every promised place; 1,019 words one letter away, five places each: 5,333 labellings |
| Theorem 1 | all words of class C with 16 nodes, every ninth with 19, every node: 7,984 nodes, each with \|B\| = 2s and y on either middle number, \|B\| = 2s − 1, and in α form with exactly s nodes and y the innermost: 31,936 trees |
| Theorem 3 | 960 trees; each of q = 0, 1, 2, 3, 4 and q ≥ 5, spine ends on one side and on two, half with 19 nodes; 324 at the exceptional node; 72 with q = 0, p = 5 and exactly 6 nodes of x′'s colour; 82 with p = 4 and exactly 5 |
| Theorem 2 | 80 rows by (ii) with 80 steps to a smaller middle piece, to 177 nodes; 80 rows with equal colours, all α |
| Theorem 5 | contrees of 2, 4, 8, 10, 14, 16, 18, 18 nodes (k/2 odd in five of them), every node on every place: 2,568 labellings; 63 joins with \|B\| = \|A\| |
| Theorem 6 | 24 lobsters of 72 to 84 nodes, both ends on one side and exactly 17 places from an extreme |
| Damage | 300 labellings with two numbers exchanged: 255 refused, the other 45 are graceful again (an exchange can do that); a labelling with a number repeated or shifted refused; of 18 joins, the 16 with a wrong distance refused |

*Two slips of my own that the check found.* In the α form, if y is on the middle number of an odd B, "distance d from an end" does not say which side is high; Lemma 1 clause 2 therefore says *place*, and turns y's side high. And my first test of the exceptional words did not compare the ending itself.

**Machine-only:** nothing in this file. The inputs U₂, H, N, T and 23 are computer-assisted, as said in their files; "all trees with at most 35 nodes are graceful" is Fang's computation.
**Not tested:** Theorem 6 with the spine ends on opposite sides (23 places); class C from 14,000 nodes; Theorem 2 with lobsters of Theorem 4 as pieces in (i).

## 11. The referee's points

| | Where |
|---|---|
| R1 "starting with either letter" | falls away: exact table in Theorem 4 |
| R2 α form by y's place | Theorem 1, Lemma 1 clause 2 |
| R3 condition on the marked node | gone; (M) and Lemma 3 |
| R4 (3N + 2)/5 | Corollary |
| R5 "with this cut" in the zigzag sentence | mended in the note's §3; not used here |
| R6 Statement N | cited by the README |
| R7 "X lowest, Y highest" rests on the report of the paper | said in §8 |
| S2, S3, S4 | Theorems 2 (ii), 3, 4. S3 is a little stronger than reported: x′ may be the exceptional node, and the 6 nodes are needed only for d = G − 1. S4 agrees with the report in every case |

## 12. Lead: "0 or 1 from an end" fails at 15 nodes

Referee A's **Observation** (all trees on n ≤ 14 nodes): every node of every tree can get a number at distance 0 or 1 from an end. **Fails** beyond. *Smallest counterexample: 15 nodes; a node w joined to the centres of two stars with 9 and 3 leaves. The numbers w can take are at distance 2 or more from both ends.* By complete search ([`two_stars.cpp`](check_new_trees/two_stars.cpp)).

* *The 53 pairs have one shape* as far as I looked: their numbers follow the known list of nodes that cannot get 0 ([three exhaustive checks](../../src/exhaust/WRITEUP.md) §2): w between two stars, or the end of a path hung on w. Van Bussel 2004 (Conjecture 6) says these are all. I compared the counts, not the 53 pairs one by one.
* **Observation** (one program, w between two stars, all pairs of stars, 6 to 62 nodes): w always gets a number at distance at most 3. Distance 2 is needed first at 15 nodes (9 and 3 leaves), 3 first at 32 nodes (18 and 11 leaves). Ends of paths hung on w were not looked at.
* **Conjecture** (weak evidence): some fixed distance, perhaps 3, is enough for every node of every tree. It would make every y allowed in Theorem 1 as soon as s ≥ 4, whatever the size of B. For a node that can get 0 the distance is 0; so, given Van Bussel's conjecture, only these two shapes matter.
* One web search on 26 Dec found the notions 0-rotatable and 0-ubiquitously graceful, nothing on a distance.
