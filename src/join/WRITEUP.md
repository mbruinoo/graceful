# The combined build: legs first, leaves last

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`join_A`](../../tools/meet/referee/join_A.md), [`join_B`](../../tools/meet/referee/join_B.md)). README §38 says which parts are **Proved**, with the repairs, and which are not.

**Question.** [Statement R](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/w3/WRITEUP.md) puts new leaves on inner nodes. Its only failures are bare tips. Is there an order of building in which a tip step never fails, and what do the leg tools add?

**What was found.**

1. **There is such an order, for every tree: legs first, leaves last.** In it, every tip step happens in a tree where no node but v has two leaves. That is the part of statement R\* without failures. *The order is argued for all sizes; that each step has a ready line is an* **Observation**: every tree with deg v of 3 or more to 16 nodes, and 14,663 steps on the way to random trees of up to 103 nodes. No failure. (§1, §2)
2. **In that order the tip steps are the easy half.** With v of degree 3 the least number of ready lines grows: 2, 2, 5, 6, 15, 21, 47, 67 at 9 to 16 nodes. The steps that add an inner leaf stay at 1. (§2)
3. **If R holds, very little is left.** Then every tree with two or more branch nodes, one of which carries a leaf, is graceful. What remains: trees in which every leg has 2 nodes or more, and spiders. The first kind is 88 of the 7,741 trees at 15 nodes. (§3)
4. **For that remainder a leg can go in last, by gluing.** It needs a smaller tree with a throat line in which the node q stands close enough to the throat: closer than the leg is long. Some gluing of two pieces works for all 357 such trees to 16 nodes. (§5)
5. **A hanging rule that keeps v on slot 0, by hand and for all sizes.** Hang q – x – y with ℓ leaves on y on any node q of depth at most ℓ. This can be repeated for ever, and it gives a class of trees whose membership is read from the shape. (§4)

**Missing:** a proof of R, and a proof for *legs-only* trees (§6). Nothing here is refereed. No literature search was made; no claim of novelty.

**Words.** v is on slot 0. A *tip* is the end of a leg. A line is *ready* at p if a new leaf can go in at p by the sorted-gap rule ([README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). A *branch node* has degree 3 or more. A *throat* is a gap under every bracket; the *depth* of a node is the number of slots between it and the throat. In tree names v is outermost and `[]` marks the new leaf y. (T, v) is *legs-only* if every leaf not on v sits on a node of degree 2.

## 1. The order, and a worked example

![order and hanging](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/figures/join_order.png?raw=true)

**Read it backwards.** While T is not a star at v:

* if some leaf not on v sits on a node with another branch, take that leaf off;
* if not, take off any tip.

**Lemma 1 (argued).** *This never lowers the degree of v and ends at the star. When it takes off a tip, no node but v has two leaves afterwards.*

*Why.* A leaf not on v goes each time, so v keeps its neighbours. When a tip goes, the first rule did not apply: every leaf not on v sat on a node of degree 2, so was alone on its node. Taking the tip off makes one new leaf, p. Its parent w could then have two leaves only if w ≠ v had one before. But w also had the branch to p, so the first rule would have applied. ∎

**Example**, 9 nodes: v with an arm a, h, two leaves on h, and legs b b′ and c c′. Start from v with a, b, c. New brackets are last in each row; each line is a *new* line, not the old one with a leaf put in.

```
 step              slots                                         brackets (lengths)
 1  h on a         v0 a2 h1 b4 c3                                0-4 0-3 0-2 1-2                      (4 3 2 1)
 2  l on h         v0 a3 h1 l2 b5 c4                             0-5 0-4 0-3 1-3 1-2                  (5 4 3 2 1)
 3  b' on b        v0 a5 h3 l2 b4 b'1 c6                         0-6 0-5 0-4 3-5 2-3  1-4             (6 5 4 2 1, 3)
 4  c' on c        v0 a6 h1 l5 b7 b'4 c2 c'3                     0-7 0-6 1-6 1-5 4-7 0-2 2-3          (7 6 5 4 3 2 1)
 5  l' on h        v0 a8 h6 l3 l'2 b7 b'1 c5 c'4                 0-8 0-7 1-7 0-5 3-6 6-8 4-5  2-6     (8 7 6 5 3 2 1, 4)
```

In step 5, l′ is on slot 2 with length 4. The brackets 8, 7, 6, 5 pass over slot 2; 3, 2, 1 do not. So it comes off alone.

The other order, with c′ after l′, is stuck here: with both leaves on h, no line is ready at c. This is the smallest failure of "tips last".

## 2. The map

**When does a tip step fail?** Exact, all smaller trees T′ to 15 nodes with deg v of 3 or more, p a tip ([`tips.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/tips.py)):

| nodes of T′ | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|
| tip cases | 203 | 579 | 1,648 | 4,708 | 13,461 | 38,580 | 110,711 |
| no ready line | 1 | 1 | 1 | 2 | 1 | 1 | 2 |
| least count, deg v = 3, no node but v with two leaves | 2 | 5 | 6 | 15 | 21 | 47 | 67 |

With the one at 8 nodes there are 10 failures. In all ten: v has degree 3, some other node has two or more leaves, and **the tip is at distance 1 or 2 from v**. I found no exact yes/no condition; most tips of that kind are fine, and parity of the hub decides some families.

**Candidates**, on every tree T to 16 nodes with deg v of 3 or more ([`orders.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/orders.py); 67,499 trees at 16):

| rule for the last leaf | verdict |
|---|---|
| **legs first, leaves last** (§1) | **Observation**, 0 exceptions |
| **any leaf at distance 4 or more from v** (its node at 3 or more), else §1 | **Observation**, 0 exceptions |
| leaves of the busiest node last | **Observation**, 0 exceptions |
| shortest leg last | **Observation**, 0 exceptions |
| any order at all, deg v of 4 or more | **Observation**, 0 exceptions (E4 of [`src/count`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md)) |
| tips last | **Fails**, 9 nodes |
| longest leg last | **Fails**, 9 nodes |
| deepest leaf last | **Fails**, 10 nodes |
| all inner leaves put into *one* legs-only line, one after another | **Fails**, 11 nodes, `((((()())(()))())()())` and one more; 3 trees at 12 ([`frozen.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/frozen.cpp)) |

So the order is fine, but the lines have to be chosen anew. This agrees with [README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md).

**Larger trees** ([`steps.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/steps.py)). Random trees of up to eight kinds, final sizes 20 to about 100, every step of the way down:

| order | different steps | of them tips | without a line |
|---|---|---|---|
| legs first, leaves last (5 to 103 nodes) | 14,663 | 5,830 | 0 |
| far leaves last, near ones by §1 (5 to 60 nodes) | 8,540 | 1,877 | 0 |

Two of the second row were settled by the exact counter, the rest have a line checked from the definition. In addition 1,570 tips at distance 3 or more from v in trees with hubs, 18 to 45 nodes: all have a line. For `((A)(())((([]))))` and `(((A)(([])))()())` no hub size A from 1 to 40 fails, while `((A)(())([]))` fails for every even A from 4.

**Legs-only trees, complete.** Every legs-only (T, v) on 17 to 22 nodes, v without spare leaves, **every** tip: 445,876 cases, a checked line for each ([`legsonly.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/legsonly.py)). At 23 nodes 111,944 of 512,268 cases were reached, none open. **Observation**, with the table above: to 22 nodes.

**Detours for the ten failures** ([`detour.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/detour.cpp)):

| detour | works for |
|---|---|
| **order: the tip before the last leaf of the hub** | 10 of 10 |
| tip and one other leaf together, from one line | 9 of 10; not `((A)(())([]))` with A = 8, where T has only 2 lines |
| the last two nodes of the leg together | 4 of 10 |
| the hub as v, when its degree is 4 or more | 8 of 10, by E4 |
| whole leg glued on last (§5), v not on 0 | 9 of 10; for the tenth another branch can go last |

No tree was found in which every order is stuck. So the leg tools were never *needed* in the range tested. They matter because they are proved for all sizes.

## 3. What R leaves over

**Lemma 2 (argued).** *If R holds, every tree with at least two branch nodes, one of them with a leaf on it, is graceful, and any other branch node can be on slot 0.*

*Why.* Let y be the leaf, u its node, v another branch node, T′ = T − y. Then u is not a leaf of T′, and v still has degree 3 or more. R says that some line of T′ is ready at u. ∎

Left over are paths (**Classical**), spiders, and trees in which **all legs have 2 nodes or more**:

| nodes | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|
| trees with all legs of 2 or more | 3 | 5 | 9 | 15 | 28 | 48 | 88 | 159 |

So the tip half of the problem lives on thin trees only. To have *every* branch node on slot 0, one needs R and the same for all legs-only (T, v).

## 4. Hanging a branch and keeping v on slot 0

**Lemma 3 (argued).** *Let H have a throat line with v on 0, q a node at depth t. Let B be a graceful line of a branch, |B| nodes, whose first node b has exactly t slots of B behind it, seen from q. Put B into the throat and join q – b. The result is graceful and v is still on 0. If B has a throat and b is on the far side of it, the result has a throat again.*

*Why.* Old brackets grow by |B|. Inside B nothing changes. The bracket q – b passes over t slots of H and over the |B| − 1 − t slots of B in front of b. That is |B| − 1 slots, so its length is |B|, the one that was missing. ∎ (The method is that of [README §29 and §36](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md). What is used here is that v does not move, and that the last piece needs no throat.)

**Branches that fit every depth, by hand.** Take B = x – y with ℓ leaves on y. Put y at one end, x and the leaves on the other slots, in any order. The throat is beside y, and x may have 0, 1, …, ℓ slots behind it.

**Theorem 4 (argued).** *Start with v and any number of leaves on it. Again and again choose any node q and hang x – y with ℓ leaves on y, where ℓ is at least the depth of q. All these trees have a graceful line with v on slot 0.* Leaves on v may be added at any time.

**The depths can be read from the shape.** After such a step, nodes on q's side of the throat sink by 1, the others by ℓ + 1; y has depth 0. If branches are hung on v and on earlier y's only, this says:

> *Take any tree S rooted at v, put a new node on the middle of every edge, and give each node w of S a number ℓ(w) of leaves. Order S with parents first. If each w ≠ v has at least as many leaves as there are nodes of S strictly between its parent and w in the order, there is a graceful line with v on 0.*

For a hub v with k such arms: sorted by size, the i-th needs at least i − 1 leaves. **Example**, two arms with 1 leaf each and 2 leaves on v, 9 nodes. The first arm has x = 6, y = 1, leaf 5. Then v has depth 1, so the second x has its leaf behind it:

```
 slot   0   1   2 | 3   4   5   6   7   8
 node   v   y1  y2| x2  l2  l1  x1  .   .        0-8 0-7 0-6 1-6 1-5 0-3 2-4 2-3
```

*Checks* ([`brooms.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/brooms.py)): 2,300 random trees, 29,519 branches hung, up to 2,334 nodes, 0 wrong.

**More branches.** With [README §36](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md) (any slot, computer-assisted, refereed there) also bare legs and spines with 0, 1 or 2 leaves on every second node can be hung this way, from 11 spine nodes on. Condition: b's side of B has more than t nodes, and t is not its exact middle. Among all rooted branches with a throat line, 8,715 of 11,922 at 13 nodes fit every depth on their side.

**Where it stops, exactly.** *A tip p next to v is never at depth 0, unless the tree is a star* (argued): the length-1 bracket joins the two nodes beside the throat, so a tip there hangs on the other one, which would be v; then v is alone on its side. So a single leaf or a leg of 2 cannot be hung there with the throat kept. That is the place where the failures of §2 are.

**How many trees have a throat line with v on 0?** With deg v of 3 or more: 75 % at 10 nodes, 80 % at 11, 84 % at 12, 89 % at 13. The smallest without is `((())(())())`, 6 nodes. ([`prof.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/prof.py))

## 5. The last leg

**Lemma 5 (Lemma 3 for a bare leg).** *H with a throat line, q at depth t, a leg of m ≥ t + 1 nodes: hang it on q last, and the tree is graceful. If v was on 0 it stays there.* It needs a graceful line of the path on m nodes with its end on slot t. Those exist for every slot for m ≤ 13 (**Observation**, exact); for all m this is **Classical** as far as the notebook knows it (Cattell 2007, seen through others, README §36). *Checks:* 3,000 random whole lines, 0 wrong ([`hang3.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/hang3.py)).

So a leg of 2 asks for depth 0 or 1. **Example**, three legs of 2 on q. H is the path e1 x1 q x2 e2 on slots 0, 4, 1, 3, 2, lengths 4 3 2 1, throat between 2 and 3, q at depth 1. The leg goes to slots 3 and 4:

```
 slot   0   1   2 [ 3   4 ] 5   6
 node   e1  q   e2[ b   e ] x2  x1        0-6 1-6 1-5 2-5 1-3 3-4      lengths 6 5 4 3 2 1
```

**The trees left over by R, all legs of 2 or more** ([`lam.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/lam.py), [`last.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/last.py); v not on 0 here):

| nodes | 7 to 12 | 13 | 14 | 15 | 16 | all |
|---|---|---|---|---|---|---|
| trees | 34 | 28 | 48 | 88 | 159 | 357 |
| a leg goes in and the throat stays | 28 | 24 | 43 | 80 | 150 | 325 |
| other trees: a bare leg goes in last | 3 | 1 | 4 | 3 | 4 | 15 |
| other trees: only a larger piece goes in last | 3 | 3 | 1 | 5 | 5 | 17 |

The last row are trees where one node has four or more short legs. Take one of them away, and there is still no throat line with q close enough.

**What the hypothesis must then carry.** Not "v on 0" and not "ready", but: *a throat line in which q has depth less than the length of the leg.* With v on 0 and q = v this can be read off: v's depth is the number of other nodes at even distance from v. So a last leg on v needs at least as many nodes as there are nodes at even distance in the rest, v included.

## 6. Where this leaves the proof

**Statement.** *Every tree with a branch node v has a graceful line with v on slot 0, if*

* **(A)** R holds for the inner leaves, and
* **(B)** every legs-only (T, v) that is not a star has a line in which some tip comes off alone.

These are the two cases of §1, so nothing else is needed. The order says which smaller trees an inductive proof of (A) and (B) may lean on. (A) and (B) are **Observations**. (B) is the smaller one: its trees are rare, its counts grow, and it allows any tip.

**Settled for all sizes with v on 0, without (A) or (B)** (argued): the trees of Theorem 4; those with §36 arms added under the depth condition; one last leg by Lemma 5; and the trees with many leaves on v ([`src/leg3`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/leg3/WRITEUP.md), Theorem A).

**The exact missing step for (B):** a node with many legs of 2 or 3. In the cases found, no throat line close enough exists to start from, and a leg of 2 fits only at depth 0 or 1. Long legs are not the problem.

**A dead end.** Doubling a leg of 2 in place, as leaves are doubled. Put k copies as neighbours; then the k inner brackets have mean length d + k − 1, but the room made for them has mean d + (k − 1)/2. So copies placed as neighbours **fail** for every k ≥ 2 (argued).

**Worth trying next.** (i) An explicit line with v on 0 for v with many legs of 2 and 3 and one more arm. (ii) (B) by legs instead of tips: the count never dropped when a leg of 3 was hung (`src/leg3`), which would leave legs of 2, 3 and 4 only. (iii) For (A), nothing here helps: its counts stay at 1.

## 7. Expected and found

[`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/join/expected.md) was written before the runs.

| expected | found |
|---|---|
| tips at distance 3 or more are ready to 16 nodes, but die on big hubs | wrong on the second half: none found |
| legs first, leaves last: no exception | right |
| busiest node last fails near 9 nodes | wrong: no exception to 16 |
| tip and a leaf together works for all failures | wrong: 9 of 10 |
| one line for all inner leaves fails at 10 to 12 nodes | right, 11 |
| tip counts on legs-only trees stay above 3 after 9 nodes | right for deg v = 3; with spare leaves on v it is 1 for ever |
| gluing covers under half of the failures | wrong: a leg for 9 of 10, some branch for all |

## 8. Commands

```sh
cd src/count; mkdir -p out; for p in rows hub; do g++ -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done; for n in 5 6 7 8 9 10 11 12 13 14 15; do out/rows $n > out/r$n; done
cd ../w3; mkdir -p out; g++ -O3 -march=native -w -pthread -o out/w3beam w3beam.cpp
cd ../join; mkdir -p out; for p in alpha detour frozen gslot; do g++ -O3 -march=native -w -o out/$p $p.cpp; done; for n in 2 3 4 5 6 7 8 9 10 11 12 13 14; do out/alpha $n > out/a$n; done
python3 tips.py 8 9 10 11 12 13 14 15; for n in 9 12 15 16; do python3 orders.py $n; done; out/frozen 12
python3 steps.py legs rnd 1 60 20 60 | ../w3/out/w3beam 3 | python3 ../w3/chk.py      # kinds rnd long legsonly armhub hub3 combs deep arms; seed 3, 15 trees, 61 90 for rnd and legsonly
python3 steps.py near hub3 2 60 20 60 | ../w3/out/w3beam 3 | python3 ../w3/chk.py -o   # kinds rnd armhub hub3 two bigone combs; open ones: ../w3/hubcp.py 50 4, then ../w3/yex.py 95
./hubfam.sh 40 60 '(((A)(([])))()())' '((A)(())((([]))))' '((A)(())([]))'
python3 legsonly.py 20 | ../w3/out/w3beam 1.5 | python3 ../w3/chk.py                    # 17 to 22
python3 brooms.py rand 1 2000 300; python3 brooms.py rand 5 300 1500; python3 brooms.py hub 1,1 2; python3 hang3.py 1 3000
python3 prof.py 13; python3 nothroat.py 12; python3 depth0.py 13; python3 skel.py 13; python3 lam.py 7 16; python3 lam.py 7 16 x | grep '^(' | python3 last.py
python3 rows.py > out/join.jsonl; cd ../..; python3 src/figs/join_order.py
```

Scratch store: kind `join`, one row per checked step (22,888 rows: tree with y marked, line as slots in the order of the nodes in the name); kind `kill`, 7 rows. The legs-only lines at 17 to 23 nodes are not stored.
