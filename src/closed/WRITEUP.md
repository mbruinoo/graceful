# Closed builds: how far they go, and a two-ended rule that has not failed

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`closed_A`](../../tools/meet/referee/closed_A.md), [`closed_B`](../../tools/meet/referee/closed_B.md)). README §31 says which parts are **Proved**, with the repairs, and which are not.

**Found (22 Dec 2026).**

1. Van Bussel asks whether every tree has a graceful labelling reached through closed partial labellings. One node at a
   time, **no**: 3 trees on 16 nodes have none, and none is smaller. Hanging several nodes on one node in a single step
   still leaves 2 of those 3 (§3).
2. A slightly looser rule has no exception so far. **Two-ended rule (TE):** *start with v on label 0; each step adds one
   node whose bracket is the longest or the shortest one left; the unused labels never form more than two blocks. Every
   node v of degree 3 or more, in every tree, can start such a build.* **Observation** for every such (tree, node) pair
   on n ≤ 18 (all 123,867 trees at 18), and for every node of *largest* degree on n ≤ 20 (823,065 trees at 20). It would
   imply the conjecture. The step from one tree to the next is not proved (§4).
3. The part of a closed build that uses only Van Bussel's two special labels x and y is a machine with two stacks in
   which the size of the tree never appears. Every stage of it is a graceful line, and every node comes off again. It
   gives a build **without search for a class of trees of every diameter**, leaves at several depths included (§5; run
   up to 9,731 nodes).
4. **Observation**, the most promising target for a proof: if every non-leaf node has at least one leaf, the two-stack
   machine builds the tree from *every* non-leaf node (all such trees, n ≤ 17: 1,765 trees and 9,240 starts at 17). This
   would make "any tree at all, plus one leaf on each node" graceful (§6).

Arguments in §2 and §5 are written out here and **not yet refereed**, so nothing below is marked Proved.
Closed labellings, x and y are Van Bussel's (Discrete Math. 277 (2004) 193–218, Def. 10, Lemma 11, as paraphrased in the
task; paper not reopened). The rest is this worker's. Two web searches found neither TE nor the class of §5; that is a
thin check, not a claim of novelty.

## 1. Definitions, and how this fits the notebook

Labels 0..m, brackets 1..m. X = unused labels, Y = unused lengths, both of size r. *Closed*: placed nodes connected, X
and Y each one block; write X = [p, P], Y = [q, Q], x = p − q, y = p + Q = P + q.
**Closed build:** start with one node on label 0; each step hangs one new node on a placed node; closed after every step.
(A single node can only be closed on 0 or m, and turning the line round swaps these. A star at 0 is reached one leaf at
a time, so starting from a star adds nothing.)

* **Growth placements.** A growth placement always takes the *longest* bracket left, so Y = {1..r}. One-run growth
  placements ([README](../../README.md) §11, R = 1) are exactly the closed builds that never take the shortest bracket. So a closed
  labelling is *not* in general a growth placement: the start may be, but q can rise. This matters: R = 1 first fails at
  9 nodes, S(2,2,2,2); closed builds first fail at 16. In the same way two-run growth (R = 2) is TE without the shortest
  bracket; it fails at 16.
* **Which end.** v can start a build iff some build ends with v on 0 or on m. *Why:* label m can only be placed by the
  bracket 0–m (otherwise that bracket, still needed at some point, would join two placed nodes). Move it to the front:
  X and Y lose their top element, which adds no block. Either end may then be called the start. The same holds for TE.
* **Twins.** Hanging a pair (lowest and highest label) on x or y keeps x and y. When the stage is *separated* (§2), this
  is a port insert (§26) followed by the sibling step (§28), i.e. the clone lemma (§29) for one clean leaf. When it is
  not separated, the stage closes up to no graceful line and those lemmas say nothing.

## 2. The two stacks

Call a stage *separated* when the used brackets that pass over the hole X are exactly the used lengths above Q.

**Lemma 1.** *Take the hole out of a separated stage: what is left is a graceful line of the nodes placed so far.*
The brackets over the hole have lengths Q+1..m and each loses r = Q − q + 1, giving q..m − r; the others are 1..q − 1.

**Lemma 2.** *A stage is separated as long as only x and y have been used; a step elsewhere with r ≥ 2 breaks it for good.*
There are eight possible steps, two new labels times two lengths times two sides:

| new label, parent | length | crosses the hole? | |
|---|---|---|---|
| p on x · P on y | q, short | no | fine |
| P on x · p on y | Q, long | yes | fine |
| p on p + q · P on P − q | q, short | yes | breaks |
| p on p − Q · P on P + Q | Q, long | no | breaks |

The hole only shrinks and a used length stays short or long, so a wrong bracket stays wrong. (At r = 1 every step is on
x or y.)

**Consequence.** *In a closed build the last node comes off alone, leaving a graceful line, iff every step was on x or y;
and then every node comes off, in reverse order.* (Rule T1 of README §24 for the last node, then Lemmas 1 and 2.)
In the notebook's terms these builds are the chains of sorted-gap inserts where each new node goes in right beside the
one before.

**The machine.** Put the labels 0, 1, .., p − 1 on a stack L and m, m − 1, .., P + 1 on a stack H, first come at the
bottom, counted from 0. One finger a points into L, one finger b into H. Start: L = [v], a = 0, H empty, b = −1.

```
   hang a new node on the node under finger a:            (mirror image for finger b)
     put it on the OTHER stack  ->  the other finger moves one up       (forward)
     put it on the SAME stack   ->  the other finger moves one down     (back)
```

*Why:* with q − 1 back steps so far, x = p − q says a = |L| − q, and y = P + q says b = |H| − q. A forward step adds 1 to
the other stack; a back step adds 1 to its own stack and 1 to q. The size m never enters. Both fingers trail the tops
of their stacks by the same number, which never falls.
As a picture: a walk on a grid, one line per node, and *a node with c children must be walked along for exactly c steps*.

## 3. The tournament (exact, [`closed.cpp`](closed.cpp); prediction in [`expected.md`](expected.md))

I expected plain closed builds to fail from 8 to 10 nodes and 3 to 10 percent of trees to have failed by 16. Wrong on both.

| rule | first failure | trees without one |
|---|---|---|
| only on x and y | **Fails** at 10 | 1, 0, 6, 18, 65 at n = 10..14 |
| (a) one node per step | **Fails** at 16 | 3 of 19,320; 3 of 48,629; 17 of 123,867 at n = 16, 17, 18 |
| (b) also several children on one node at once | **Fails** at 16 | 14 of the 23 trees above |
| (c) also any closed start on a caterpillar of up to 6 nodes | **Fails** at 16 | 13 of the 23 (larger starts not tried) |
| (a), 0 on a node of largest degree | **Fails** at 11, S(2,4,4) | 1, 6, 17, 36, 135, 398 at n = 11..16 |
| (b), 0 on a node of largest degree | **Fails** at 11 | 1, 6, 13, 23, 75, 204 at n = 11..16 |
| (d) X one block, Y at most two; every node of largest degree | **Fails** at 13, but only on paths | no other tree on n ≤ 15; some undecided from 16 |
| (d) X at most two blocks, Y one (= TE); every node of largest degree | **Fails** at 16, only on the path | no other tree on n ≤ 20 |

The three trees of (a) on 16 nodes: a centre with legs of 6 and 6 and a hub of 2 leaves; and
`0-1 1-2 2-3 3-4 4-5 4-6 0-7 7-8 7-12 8-9 9-10 9-11 12-13 13-14 13-15`;
`0-1 1-2 2-3 3-4 3-5 3-6 0-7 7-8 7-12 8-9 9-10 9-11 12-13 13-14 13-15` (these two also fail (b)).
No characterisation of the failures was found; it was not pursued once TE appeared.

## 4. TE

*v of degree 3 or more*, one node per step, longest or shortest bracket left, at most two blocks of unused labels.

| test | result |
|---|---|
| all trees, every node of degree ≥ 3 | 0 failures, n = 10 to 18 |
| all trees, every node of largest degree | 0 failures except two nodes of the 16-node path, n = 11 to 20 |
| 48 killer trees of [`universal.py`](../mine/universal.py), to 60 nodes, all 74 nodes of degree ≥ 3 | 74 |
| 67 symmetric trees that broke two-run growth or need three runs (`fam.py`), to 94 nodes | 132 of 136, 4 undecided |
| combs to 100 nodes, three-legged spiders to 100 | 71 of 73, 2 undecided |
| 60 random trees, 30 nodes · 40 random trees, 50 nodes | 440 of 440 · 440 of 487, 47 undecided |
| thin trees, 6 legs: 60 on 30 nodes · 40 on 50 nodes | 223 of 223 · 156 of 156 |
| 100 nodes, largest degree: random · thin with 6 legs | 4 of 18 tried, 14 undecided · 18 of 20, 2 undecided |

*Undecided* means the search stopped; no failure was seen, but nothing here excludes one. The caution of README §11 applies:
two-run growth also looked universal until 16 nodes, and TE is the same rule with one more choice per step.
Every build printed for n = 12 to 16 (106,580) was replayed by `check.py`, which shares no code with the search.

**Why degree 3 and not largest degree.** A node keeps degree 3 or more when leaves are added, so this form can be carried
through an induction; "largest" cannot. Degree 1 or 2 **fails**, from 6 nodes on for the known reason that v cannot carry 0
(Van Bussel). "v can carry 0, so TE holds" **fails** at 10 nodes, `0-1 1-2 2-3 3-4 3-5 0-6 6-7 7-8 8-9` from node 7 (degree 2).

**Link to PD** ([README](../../README.md) §29, [thin/WRITEUP](../thin/WRITEUP.md) §4). TE gives the label-0 half of PD and more (every node of degree ≥ 3), not the leaves. A plain
closed build gives a line from which the last-added leaves come off exactly in the case of §2. For TE: "some build ends
with a node that comes off alone" holds for every node of degree ≥ 3 on n = 6 to 11 and **fails** at 12:
`0-1 1-2 2-3 3-4 3-5 0-6 6-7 7-8 8-9 7-10 10-11` from node 3 (exhausted); one more at 13. So as with PD a pair is
sometimes needed. TE with "last node or last true pair comes off" was not run and is the natural common strengthening.

## 5. A class built with no search

**Theorem (argument below; not refereed).** *Let T be rooted at v, deepest leaf at depth h ≥ 2. Suppose*
1. *nodes whose children are all leaves lie at depth h − 1;*
2. *every other non-leaf node has an odd number of non-leaf children, at least one of them with an odd number of children;*
3. *on such a node the number of leaf children equals the number of non-leaf children with an even number of children;*
4. *v has an odd number of children.*

*Then the two-stack machine builds T from v. So T is graceful with v on 0, every stage is a graceful line, and nodes come
off one by one in reverse.*

The simplest case: all leaves at one depth and every non-leaf node with an odd number of children. The leaves of (3) sit at
any depth from 1 to h, so the diameter is unbounded and the shape is not level. The class depends on the root; v has the
largest degree only when it is chosen so.

*Example, 20 nodes* (`(((()()()())(()())(())()())((()))((())))`):
`0>19 0>18 0>1 19>2 1>17 18>3 18>4 18>5 18>16 18>15 2>14 17>6 3>13 3>12 15>7 15>8 15>9 15>11 5>10`.

*Argument.* Let k(w) = 0 if w has an odd number of children, 1 if even (then w ≥ 2 children).

*The plan.* List the non-leaf nodes t₀ = v, t₁, t₂, … parent by parent: the non-leaf children of t₀, then those of t₁,
and so on. Within the children of one node p (m of them, E with an even number of children) order them so that (E + k(p))/2
of the even ones stand at even places and the other (E − k(p))/2 at odd places. Put t₀, t₂, t₄, … on L and t₁, t₃, … on H.
If k(tᵢ) = 1, put one leaf child of tᵢ's *parent* on the stack opposite tᵢ, just before tᵢ₊₁: the skipped leaf. By (3) this uses
up exactly the leaves of p.

*There is room.* p has m + E children with m odd, so E ≡ k(p) (mod 2); for v, (4) makes E even. As E < m, also
(E + k(p))/2 ≤ (m − 1)/2, the number of even places.

*What each node does.* tᵢ, with c children, makes all its (c + k + 1)/2 forward steps and then its (c − k − 1)/2 back steps
(c ≥ 1, and c ≥ 2 if k = 1). The opposite finger moves k(tᵢ) + 1 up in total: over the skipped leaf if there is one, onto tᵢ₊₁.
It never drops below where it began.

*The counts fit.* Claim: the first child of p in the list stands on the stack opposite p. True for v. Going from p to the
next node in the list changes p's side, and the first child's side changes too, as each group has odd size m. So of p's
children, the stack opposite p must receive the odd places, (m + 1)/2, and the leaves skipped by even places,
(E + k(p))/2. With c = m + E this is (c + k(p) + 1)/2, exactly p's forward steps. The rest go to p's own stack.
So every node can put its children in the planned order, and parents come before children in the list, so tᵢ₊₁ is
there when the finger arrives. By (1) nodes with only leaf children come last in the list, so their leaves lie above
everything a finger still has to reach. ∎

[`plan.py`](plan.py) runs this recipe with no search and checks every tree (closed at each step, right shape): 200 random trees at each
h = 2..8, 1,000 at h = 3, 5, 7; largest 9,731 nodes.

Even counts are the obstacle: a finger can only pass a node by an extra step, and only a leaf, or an even node served on the
way, may be passed.

## 6. What to do next

* **Leaf on every non-leaf node** (point 4 above). Exact on n = 7 to 17, no failure from any non-leaf start; at 24 nodes and
  more the general finder mostly runs out (undecided). In the grid picture each parent owns one free line that may be
  passed or left, which is just what parity asks for. What is missing: leaf-only hubs met early must be passed and
  revisited later, as the builds found by `stack.py` do. For "one leaf on *each* node of S": known if S is graceful
  (Stanton and Zarnke, as quoted in the literature); here S would be arbitrary.
* **TE.** Run it with "a last node or true pair comes off"; then ask which leaf can be last.
* Larger exhaustive bounds are not needed; a sharper finder for 100 nodes is.

## 7. Commands

```sh
g++ -O3 -march=native -o closed closed.cpp; g++ -O2 -o gen gen.cpp; mkdir -p out
for n in $(seq 6 18); do ./gen $n > out/t$n; done
MODE=a FIRST=1 ./scan.sh out/t16 out/a16                              # §3 (a); MODE=p, b likewise; ROOTS=max for largest degree
grep -h ^0 out/a1[678] | sed 's/^0 [0-9]* //;s/ |.*//' > out/kill      # after n = 16, 17, 18
MODE=b ./scan.sh out/kill out/kb; MODE=c CAT=6 FIRST=1 ./scan.sh out/kill out/kc
export MODE=d BX=2 BY=1 RND=1 RST=30 MAXST=1500                       # TE (BX=1 BY=2: the other tight form)
ROOTS=3 SHOW=1 ./scan.sh out/t16 out/s16; python3 check.py 2 1 < out/s16
ROOTS=3 OUT=out/dq ./deep.sh 18 3 0 1 2                                # every node of degree 3 or more, a few minutes
ROOTS=max RST=40 OUT=out/deep ./deep.sh 20 3 0 1 2                    # tens of minutes on 3 cores
ROOTS=all RST=40 ./scan.sh out/t13 out/x13; python3 degs.py out/x13; python3 zero.py out/x13
PEEL=1 RST=100 MAXST=3000 ROOTS=3 ./scan.sh out/t12 out/pe12           # §4, last node comes off
python3 fam.py rand 50 40 1 > out/r50; ROOTS=3 RST=10 MAXST=20000 ./scan.sh out/r50 out/r50.res
unset RND RST MAXST; for h in 3 5 8; do python3 plan.py 200 $h 1; done # §5
python3 leafy.py filter < out/t17 > out/lf17; MODE=p ROOTS=all ./scan.sh out/lf17 out/lo17; awk -f nonleaf.awk out/lo17   # §6
MODE=p ROOTS=all ./scan.sh out/t12 out/p12; python3 mine.py out/p12    # classes the machine always builds
```
`0` = search exhausted, `?` = stopped (undecided). `spare.py`: extra leaves on v rescue 36 of the 37 rooted trees without a
plain closed build at n = 7 to 10 (up to 7 leaves tried).
