# W3: which leaf comes off alone, and which nodes take a new one

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`r_A`](../../tools/meet/referee/r_A.md), [`r_B`](../../tools/meet/referee/r_B.md)). README §38 says which parts are **Proved**, with the repairs, and which are not.

**Question.** [`src/count`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md) left candidate W3: *v any node of degree 3 or more, T not a star at v; then some graceful line with v on slot 0 has a leaf, not on v, that comes off alone.* Can it be killed? If not, why does it live?

**What was found.**

1. **W3 was not killed.** Every case on record as undecided now has a line. No NO anywhere. (§2)
2. **It lives because almost every node takes a leaf, not just one.** Statement **R**: *v of degree 3 or more on slot 0, p any node but v that is not a leaf of T′. Then some line of T′ is ready at p.* **Observation**: all T′ on 5 to 16 nodes (at 16 with the help of Lemma 1), and 21,148 larger cases to 110 nodes. No exception. (§3)
3. **The only bad spot is a bare tip.** All zeros at degree 3 have p a leaf of T′ *and* another node, not v, with two or more leaves. (§3)
4. **So the leaf can be named from the shape.** "A leaf on the node with most leaves" never fails, all trees to 16 nodes. "Deepest leaf" and "leaf of the smallest arm" **fail**. (§4)
5. **R is as tight as it can be.** Three infinite families have exactly one ready line at every size of one parity, as far as counted (hub to 55 leaves). For one of them the line is written down for all sizes. (§5)
6. **R holds for infinitely many trees: one hub of any size elsewhere, small rest.** Take leaves away from v, p and *one* more node w, down to the least that R allows. If at most 12 nodes are left, R holds for the tree, whatever the numbers of leaves were. So W3 holds for every tree made of two hubs of any sizes, any number of leaves on v, and a small rest. *Computer-assisted, not refereed.* (§6)
7. **Two more arguments for all sizes** (not refereed): a big hub next to v (§7), and a *block lemma* that hands the leaf from a branch to the whole tree. At 15 nodes 87 % of the trees have a line of the block kind. (§8)

**Not found:** a proof of R for all trees. §9 says what it would need. No literature search was made; no claim of novelty.

**Words.** T = T′ + y, y the new leaf, p its parent. N = number of brackets. A line of T′ is *ready* at p if y can go in at p by the sorted-gap rule ([README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)); the same as: y comes off alone from the line of T. In tree names `[]` marks y, and A, B4 stand for k and 4 leaves. *Lemma 1* is the one of `src/count`: a new leaf on v or on p never lowers the number of ready lines (argued there, not refereed).

## 1. A worked example

![tree and line](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/w3_right_nodes.png?raw=true)

v has an arm v, a, h with two leaves on h, and two legs of 2 nodes. 9 nodes, `(((()()))(())(()))`. Put v 0, a 8, h 2, its leaves 4 and 5, the legs 1, 6 and 7, 3:

```
 bracket   0-8  0-7  2-8  1-6  3-7  2-5  2-4  0-1
 length     8    7    6    5    4    3    2    1
```

Take the leaf on slot 4, length 2. Every longer bracket passes over slot 4, the shorter one does not. So it comes off alone.
The end of a leg of 2 **never** does here: a refutation is checked step by step (§3). That end sits on a bare node, and h carries two leaves. This is the smallest tree of that kind.

## 2. The attacks

Every line was checked from the definition ([`chk.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/chk.py)). "Exact" means that all lines were gone through with `hub.cpp` of `src/count`. A case is one tree with one kind of y; in the first two rows it is one tree, with y free.

| trees | statement | nodes | cases | line shown | exact yes | NO | open |
|---|---|---|---|---|---|---|---|
| old hub trees to 49 | W3 | 7 to 49 | 2,273 | 2,272 | 1 | 0 | 0 |
| random trees 18 to 34 | W3 | 18 to 34 | 690 | 690 | 0 | 0 | 0 |
| one hub, cores to 9 nodes | R | 10 to 54 | 7,611 | 7,490 | 121 | 0 | 0 |
| one hub, cores to 10, p not the hub | R | 19 to 34 | 2,888 | 2,844 | 44 | 0 | 0 |
| two hubs, cores to 8 | R | 23 to 39 | 2,071 | 1,945 | 126 | 0 | 0 |
| thin families, X and Y | R | 16 to 41 | 3,468 | 3,449 | 19 | 0 | 0 |
| three hubs on p, no twin of y | R | 24 to 55 | 720 | 655 | 65 | 0 | 0 |
| designed families 18 to 32 | every p | 15 to 33 | 3,424 | 3,406 | 17 | 1 | 0 |
| designed families 34 to 50 | every p | 33 to 51 | 2,437 | 2,414 | 22 | 1 | 0 |
| big hubs 60 to 110 | R | 60 to 110 | 330 | 330 | 0 | 0 | 0 |
| long and bushy 50 to 70 | R | 50 to 70 | 700 | 700 | 0 | 0 | 0 |
| no two leaves on a node, 18 to 34 | every p | 18 to 34 | 1,500 | 1,500 | 0 | 0 | 0 |
| no two leaves on a node, 40 to 70 | every p | 40 to 70 | 300 | 300 | 0 | 0 | 0 |
| three-legged spiders to 40 | every leg | 5 to 40 | 4,389 | 4,389 | 0 | 0 | 0 |
| p a leaf, one hub, cores to 8 | p a leaf | 10 to 29 | 611 | 588 | 9 | 14 | 0 |
| p a leaf, one hub, cores to 10 | p a leaf | 19 to 25 | 1,804 | 1,777 | 17 | 10 | 0 |

The NOs are all of the kind described in §3. In the rows "R", p is not a leaf of T′; "every p" also has leaves p.

* *First two rows.* The old lists were not kept, so I made them again from the scripts of `src/count`: 201 shapes, 12 hub sizes, 2,273 different trees; and its two random seeds (690 different trees). The sizes match the recorded counts (201 × 12 = 2,412 with repeats), so the 108 + 4 undecided ones should all be among them. The last to fall was `(((A)(B)[])()())` with hubs of 14 and 12 leaves: 12,804 ready lines, but a tiny share of all.
* *Spiders.* In all three-legged spiders to 40 nodes **every** leg end comes off alone, if its leg has 2 or more nodes. Not only one of them.
* *What made the difference.* [`w3beam.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/w3beam.cpp) is the finder of [`src/pdfind`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/WRITEUP.md) asked for one leaf only. For big hubs [`hubcp.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/hubcp.py) places the few inner nodes near the two ends and then deals the slots to the hubs. One case (95 nodes) came from a smaller hub, with twins slid in beside y ([`twins.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/twins.py)).

## 3. Which nodes p are right

**All zeros with deg v = 3, T′ on at most 15 nodes, p not v** (from the tables of `src/count`; there are 10):

| nodes of T′ | T, y marked | nodes of T′ | T, y marked |
|---|---|---|---|
| 8 | `(((()()))(())([]))` | 12 | `((B4)(B3)(([])))` |
| 10 | `(((()()))((()()))([]))` | 12, 14 | `((A)(())(([])))`, k = 6, 8 |
| 9, 11, 13, 15 | `((A)(())([]))`, k = 4, 6, 8, 10 | 15 | `((A)(B3)([]))`, k = 8 |

In each, p was a leaf of T′. Zeros go on at larger sizes, always of this kind:

| T | zeros found at k = | k tried |
|---|---|---|
| `((A)(())([]))` | every even k from 4 | 2 to 31 |
| `((A)(B3)([]))` | every even k from 8 | 2 to 31 |
| `((A)(B5)([]))` | every even k from 12 | 2 to 31 |
| `((A)(B7)([]))` | 6 and every even k from 16 | 2 to 31 |
| `((A)(())(([])))` | 6, 8, 12, 14, 18, 24, 26 | 2 to 31 |
| `((A)(B3)(([])))` | 4, 10, 14, 16, 20, 22, 26 | 2 to 31 |
| `((A)(B4)(([])))` | 3, 20 | 2 to 31 |

The six with T on 9 to 13 nodes, k ≤ 6, have a refutation by a second solver, each step checked ([`zcert.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/zcert.py)). The larger ones rest on the exact count.

**Statement R\*** (the strongest that survives). *Let v have degree 3 or more and p ≠ v. Some line of T′ with v on slot 0 is ready at p, unless p is a leaf of T′ and some node other than v has two or more leaves in T′.*

* **Observation**, T′ on 5 to 15 nodes: every row of the tables. R alone: 230,422 rows with p not a leaf, 0 zeros.
* **Observation**, T′ on 16 nodes: after Lemma 1 has removed free leaves, 238,066 cases with p not a leaf and 207,521 with p a leaf. All have a line.
* **Observation**, larger: 25,887 cases on 18 to 110 nodes, 21,148 of them with p not a leaf (§2). 0 zeros.
* The "unless" is not always a zero. Most such p are right as well.
* For v of degree 4 or more no zero is known at all (E4 of `src/count`).

**R\* implies W3** (argued). If a leaf not on v sits on a node with another branch, use R. Otherwise every leaf not on v sits on a node of degree 2. Take one off. Two leaves of T′ on one node w ≠ v would mean that w had a leaf before, next to the leg just shortened; then w had another branch, the first case. So no node but v has two leaves, and p is right. ∎

**What a smallest counterexample to R\* looks like** (argued, with Lemma 1 and the sibling lemma, [README §28](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)):

* v has degree 3, or no leaf other than p;
* p has no leaf, or p has degree 2 with a single leaf z on it, and another node than v has two leaves.

*Why.* A leaf on v can go while the degree stays at 3. Say p has a leaf z and something else below it. Without z, p is still not a leaf, so some smaller line is ready at p; put z in; z has a free place beside it for y. ∎

## 4. A rule that names the leaf

All T with deg v ≥ 3, no star at v, 9 to 16 nodes (107,342 trees), exact ([`rules.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/rules.py)). "Fails" = some leaf the rule allows does not come off.

| rule for y | trees where it fails | smallest |
|---|---|---|
| on the node with most leaves | **0** | |
| on the node of largest degree | **0** | |
| any leaf of the largest arm | **0** | |
| any leaf of the arm with most leaves | **0** | |
| on a node with another branch, if there is one; else any | **0** | |
| deepest leaf | 8 | `((B4)(())(()))`, 10 nodes |
| shallowest leaf | 7 | `(((()()))(())(()))`, 9 nodes |
| leaf of the smallest arm | 8 | the same |
| on the node with fewest leaves | 10 | the same |
| every leaf | 10 | the same |

The fifth rule is R\* in other words, so it is the one with a chance for all sizes. "Largest arm" is tested to 16 nodes only.

**In a hub it is enough to know one size.** By Lemma 1 a line that is ready at p stays ready, in effect, for every larger number of leaves on p. So the danger is never the hub that y sits on. It is a big hub *elsewhere*, with p near v on a small branch. I aimed there.

## 5. How tight it is

Exact numbers of ready lines as the other hub A grows:

| T | k | ready lines |
|---|---|---|
| `((A)(())(()[]))` | even, 4 to 28, and 20, 30, 40, 50 | 1 each time |
| `(((A)(B4)[])()())` | odd, 9 to 25, and 25, 35, 45, 55 | 1 each time |
| `(((A)(B2)[])()())` | odd, eight sizes from 21 to 55 | 1 each time |
| `((A)(B3)(()[]))` | even, 8 to 28 | 3 each time |
| `((A)(())(B2[]))` | even, 4 to 28 | 3 each time |
| `(((A)(B4)[])()())` | even, 8 to 24 | 46, 55, 74, … 219 |

One parity is rich, the other has a single line. **For the first family the line is explicit** (argued; checked for all even k to 400, [`oneline.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/oneline.py)). N = k + 6:

```
 hub on N-1     leg on N and 2     p on 1, its other leaf on N-2     y on N/2     hub leaves on the rest
 lengths  N        N-1      N-2      N-3        N/2-1     1       and N-1-s for a hub leaf on slot s
         0-N    0-(N-1)    2-N    1-(N-2)      1-N/2     0-1
```

A hub leaf on slot s has length N − 1 − s. The only one missing is s = N/2, length N/2 − 1, and that slot and length are y's. A hub bracket is longer than y's exactly when s < N/2, that is, when it passes over y.
Without the other leaf on p this breaks, and there the count is 0. That leaf uses slot N − 2, which the hub can only reach with the length 1 that is already taken.

## 6. A hub of any size elsewhere

**Statement (computer-assisted, not refereed).** *Let v have degree 3 or more, y a leaf on p ≠ v, p with another branch, and w a third node. Take away leaves of w until one is left, leaves of p other than y while its degree stays at least 3, and leaves of v while its degree stays at least 3. If at most 12 nodes are left, then y comes off alone in some line of the full tree with v on slot 0.*

Leaves on v and p are free by Lemma 1. The new part is w. Let k be its number of leaves. There are 3,821 pairs (small tree, y, w) on 6 to 12 nodes with one leaf on w.

**(a) 3,638 of them have a joint line at some small k:** one line in which y *and* a leaf of w each come off alone. Then a twin goes in beside the leaf of w, and y still comes off alone ([sibling lemma, README §28](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md), **Proved** there). This can be repeated for ever. One line settles all larger k ([`joint.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/joint.cpp), [`jcore.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/jcore.py)).

**(b) The other 183 have none** as far as tried. These are the trees where even and odd k behave differently, as in §5. For each of them and each parity there is a formula, 366 in all, in [`forms/formulas.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/forms/formulas.txt). An example, v with a leaf, p with y and one more leaf, w with k leaves, k odd:

```
((()[])()({}))     v 0,  w N,  p 1,  y N/2,  p's other leaf N/2 + 1,  v's leaf N - 1,  leaves of w on all other slots

 N = 10, k = 5     bracket  0-10  0-9  2-10  3-10  4-10  1-6  1-5  7-10  8-10  0-1
                   length    10    9    8     7     6     5    4    3     2     1        y on 5, length 4
```

*Why a formula holds for all N.* Every slot in it is c, N − c or (N ± c)/2 with c ≤ 14. So every length that matters (of the few brackets not at w, and the ones w cannot use) is c, N/2 + c or N + c with c at most 28 up or down. Two of different kind can only meet while N/2 ≤ 56. Beyond N = 112 nothing changes order, so right for one such N means right for all of that parity. Each formula was checked for every N from its start to 159, and at 201 or 202 and 301 or 302, rebuilt from the slots alone: 0 wrong ([`fcheck.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/fcheck.py)).

*Small k.* The formulas start at k = 19 or before. Below that: T′ on at most 15 nodes by the tables, the rest one by one (741 + 2,218 cases, overlapping, all yes).

**For W3:** if T has a hub p with 2 or more leaves, use y on p, and the second hub as w. So two hubs of any sizes are settled for small rests. With a third hub the same method asks for a line in which a leaf of each other hub comes off alone together with y.

**Joint lines get common.** All pairs (y on p, a on w), any numbers of leaves:

| nodes of T | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|
| pairs | 14 | 68 | 281 | 1,065 | 3,821 | 13,217 | 44,534 |
| with a joint line | 57 % | 68 % | 75 % | 84 % | 91 % | 95 % | 98 % |

## 7. A big hub next to v

Call a node *even* (seen from its parent) if its children can be put in pairs with an even node in each pair. A leaf is even. A node with one child is not.

**Lemma (argued, not refereed).** *Let v be next to p. Count only the children of v other than p, and suppose v is even. Then for every large enough number k of leaves on p there is a line with v on slot 0 in which a leaf of p comes off alone.*

*The line.* Turn it round: p on 0, v on N. A child of p gets length = slot for free. So the other nodes only have to use, as lengths, their own slots.

```
 a node on slot F with two children on a and F-a :   lengths F-a and a.   The pair balances itself.
 a node on slot F with one child left over       :   put it on F/2, length F/2.
```

*Below v:* in each pair put one node on a small slot a and the even one on the big slot N − a; go on in the same way below the big one. It has pairs only, so F/2 is never needed there. *Below a small node* anything is allowed; all slots stay small. Choose the free numbers far apart and divisible by a high power of 2: all slots differ. Leaves of p fill the rest.

*A leaf that comes off:* any leaf of p on a slot s above all small slots and below all big ones. Its length is s. From a big node to a small one: longer than s, passes over s. Between two big ones or two small ones: shorter than s, does not. From 0 to t: passes over s exactly when t > s. ∎

* Built and checked for 2,000 random trees with 4 to 16 other nodes: 0 wrong. The median number of leaves used on p was 9 to 12 in the four runs ([`evenhub.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/evenhub.py)).
* With deg v = 3: one of the two other arms must be even, for instance a leaf, or a star with an even number of leaves.
* It explains why the counts at a hub grow like a polynomial: each a is free.
* Not covered: both other arms odd (two legs of 2), and p further away. There the hub was found next to an end slot, not on it.

## 8. The block lemma: where §34 and §36 help

**Lemma (argued, not refereed).** *Let H be a graceful line with v on 0 and a throat, w a node of H with t slots between it and the throat. Let B be a graceful line of a branch whose first node b has exactly t slots of B on its far side, seen from w. If a leaf y of B, on w's side of b, comes off alone in B, then it comes off alone after B is put into the throat and joined by w-b.*

*Why.* The bracket w-b gets the length |B|. It and all brackets of H are longer than those of B and pass over y. The brackets of B are as before. ∎ (5,000 random glued lines, 0 wrong: [`blockchk.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/blockchk.py).)

So the question moves from T to the branch B, with "b has t slots behind it" in place of "v is on 0". How often is there such a line, B with at least 2 nodes? Exact, all trees with deg v ≥ 3 ([`cover.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/cover.cpp), which also confirms W3 to 15 nodes with new code):

| nodes of T | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|
| trees | 29 | 74 | 193 | 500 | 1,316 | 3,484 | 9,301 | 24,975 |
| with a block line | 20 | 52 | 138 | 369 | 1,009 | 2,781 | 7,771 | 21,730 |
| share | 69 % | 70 % | 72 % | 74 % | 77 % | 80 % | 84 % | 87 % |

* **Bare legs (thin trees).** Take B a leg of m nodes. For m = 10 to 13 its end comes off alone at every depth t from 0 to 6, 7, 7, 8; for smaller m there are holes, such as m = 5, t = 1 ([`legs.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/legs.py)). **Observation**, m ≤ 13. So a long leg settles W3 as soon as the rest has a throat line with v on 0 and w not too deep. The ring rule ([README §34](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)) keeps such a line going for longer legs at depth 8 or less.
* **Leafy arms.** The any-slot theorem ([README §36](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)) gives B with b at any depth. It does not say that a leaf on w's side comes off alone, and it does not put v on 0. Both would have to be added. I did not check them.
* **Not reached:** hosts without a throat, and trees with only short arms and hubs near v, such as `((B3)(()())())`. The zeros of §3 and the single lines of §5 are trees of that sort.

## 9. What a proof would need

* **Enough for the conjecture:** R\*. It needs no largest degree and names y.
* **What R\* does not have is a hypothesis that carries itself.** To show T′ ready at p one may use smaller trees, ready at other nodes. That gives lines of T′, but not one that is ready *at p*. The towers of [README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) show that putting leaves into the line one holds cannot be enough.
* **What is left after §3:** p without a leaf on it, deg v = 3 or no leaf on v.
* **What is settled:** all sizes of the hub y sits on, and of one more hub, for rests of at most 12 nodes in all (§6). The rest itself is still a finite list, so this alone cannot reach all trees.
* **Next, in this order.** (i) Three hubs: lines in which y and a leaf of *each* other hub come off alone; one such line settles all sizes at once. (ii) The parity cases by a rule: in the formulas the inner nodes sit near the two ends and p's leaves near the middle. A reason for that pattern would replace the list. (iii) A first leaf on a node without one, where Lemma 1 says nothing. This is where a proof is really missing.
* **Where a counterexample to R would hide:** p near v on a small branch, several hubs elsewhere, the parity where one line is left.
* **If R fails**, W3 can still hold: with two big hubs one may choose the better one.

## 10. Expected and found

| expected | found |
|---|---|
| undecided cases all YES | right |
| spiders: ends of short legs often stuck | wrong: every end of a leg of 2 or more comes off |
| hub families without a leaf on v: counts of 1 or 2, never 0 | right for y on a non-bare node; 0 at bare tips |
| every shape rule has a few exceptions | wrong: five have none to 16 nodes |
| wrong p are leaves of v or nodes next to v | nearly: also one step further out |
| R holds on hub trees to 50 nodes (I gave it 60 %) | held |
| joint lines for about 80 % of the pairs at 12 nodes | 91 %, and 98 % at 14 |

## 11. Commands

```sh
cd src/count; mkdir -p out; for p in rows hub; do g++ -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done; for n in 5 6 7 8 9 10 11 12 13 14 15; do out/rows $n > out/r$n; done
cd ../w3; mkdir -p out; g++ -O3 -march=native -w -pthread -o out/w3beam w3beam.cpp; g++ -O3 -march=native -fopenmp -w -o out/cover cover.cpp; g++ -O2 -w -o out/rup ../pdfind/rup.cpp     # python: ortools, python-sat
python3 hublist.py 3 15 | out/w3beam 3 | python3 chk.py                          # the old hub trees
python3 plant.py 9 1 6,7,11,12,19,20,30,31,45 > out/p1; ./attack.sh p1i inner .4 25 < out/p1      # finder on every y, then exact
python3 plant2.py 4 8 3 14:5,14:9,20:3,20:7,16:15 | python3 yall.py inner | grep -v '()()()()()\[\]' | out/w3beam .6 > out/p6.r
python3 adv.py armhub 1 120 18 32 | python3 yall.py | out/w3beam 1 | python3 chk.py      # also equal deep hub3 combs two arms bigone; seeds 1 (18-32), 2 (34-50), 5, 6
python3 thin.py 1 1500 18 34 | out/w3beam .5 | python3 chk.py; python3 thinfam.py 10,11,16,17,24,25 7 5 | out/w3beam .25 | python3 chk.py
python3 threehub.py | out/w3beam .3 | python3 chk.py -o; python3 spiders.py 40 | python3 yall.py | out/w3beam 3 | python3 chk.py      # open ones: hubcp.py 12, or yex.py 40 (exact)
python3 red.py 17 | out/w3beam .15 | python3 chk.py -o; python3 red.py 17 leaf | out/w3beam .15 | python3 chk.py -o; echo '((()()()()()())(())([]))' | python3 yex.py; echo '(((()()))(())([]))' | python3 zcert.py
python3 rules.py 14; out/cover 13; python3 blockchk.py 5000; python3 evenhub.py 1 500; python3 oneline.py; python3 legs.py 13; python3 cnt.py 50 4 29 2 '((A)(())(()[]))' '((A)(B3)(()[]))'
g++ -O3 -march=native -fopenmp -w -o out/joint joint.cpp; g++ -O3 -march=native -w -o out/jhub jhub.cpp; for n in 6 7 8 9 10 11 12 13 14; do out/joint $n x > out/j$n; done     # §6
python3 jcore.py 14 10 | tail -n +2 > out/never10; python3 jbig.py 50 5 17 < out/never10; K=18 python3 formula.py < out/never10 > out/fall; python3 fcheck.py < out/fall      # up to 12 nodes: also K = 12, 14
python3 tally.py; python3 tally.py json > out/w3.jsonl; python3 larger.py; python3 ../figs/w3_right_nodes.py    # tally: needs the run files; figure: from the top folder
```

Scratch store: kind `w3`, one row per decided case (`tree` with y marked `[]`; `data`: attack, verdict, how, and the line as slots in the order of the nodes in the name, with y).
