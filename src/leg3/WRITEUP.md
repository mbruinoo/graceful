# Hanging a leg of three: the map, and why three is the first length that works

**Question.** [`src/count`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md) saw that hanging a bare leg of 3 or 4 nodes on any node never lowered the number of ready lines. Is there a map behind it?

**What was found.**

1. **There is a map, the *swap*, and it works for every slot x of q that is high enough.** Move three leaves of v to the top of the line and hang the leg on the three slots they leave. If q is on slot x, the leg goes to slots a, x − a, x − 2a, for any a. Nothing else moves. (§1; argued for all sizes, not refereed)
2. **It explains the lengths.** A leg of 1 has at most one swap, a leg of 2 at most two, and only when x is divisible by 2, 3 or 4. Neither ever keeps a gap that lies below q. A leg of 3 has a free number a, and longer legs have at least as much room in the data. (§1)
3. **It gives a statement for all sizes.** *Every tree in which some node v has enough leaves has a graceful line with v on slot 0.* "Enough" is a cubic in the number k of other nodes. Such a line can also be made ready at any child p of v if at least half of p's children are leaves. (§3; argued, not refereed)
4. **It is not the reason for the observation.** The swap needs three leaves of v below q, and most small cases do not have them: it applies in 1,203 of 31,963 cases at 11 nodes. Maps that keep the old order also die out, from 4.2 usable nodes per line at 8 nodes to 0.6 at 24. No map was found for v without leaves. (§4)
5. **The observation holds at degree 3 and more as far as tested.** 0 drops for legs of 3 to 7 (474,315 cases for 3). At degree 1 and 2 it **fails**. In the worst family at degree 3 the gain from a leg of 4 shrinks, 4.7, 4.1, 3.3, 3.1, 2.8 times, up to 29 nodes, but the fall slows down. In that family the size modulo 3 decides, and a leg of 3 is the shortest that keeps it. (§2)

**The pay-off asked for**, "ready at p stays ready at p after a leg of 3 at any q", is argued only when v has leaves to spare. For v without leaves it is open, and it **fails** at degree 1. §5 lists what would remain.

No literature search was made; no claim of novelty. Expectations written before the runs: [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/leg3/expected.md).

**Words.** T′ has nodes on slots 0..N, v on 0. A leaf of v on slot s has a bracket of length s. *Gap g* lies between slots g − 1 and g. It is *sorted* if the brackets over it are exactly the longest ones; h is the number of brackets not over it. A sorted gap serves slots g + h and g − h − 1 ([README §24](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)). The line is *ready at p* if some sorted gap serves p.

## A worked example

T′ is v with six leaves, on slots 1 to 6. Let p be the one on slot 3 and q the one on slot 6. Gap 2 (between slots 1 and 2) has every bracket over it but 0-1, so h = 1 and it serves slot 2 + 1 = 3. The line is ready at p.

Take a = 1. The leg q, a, x − a, x − 2a is 6, 1, 5, 4. The leaves of v on slots 1, 5, 4 move to 7, 8, 9.

```
 slot      0   1   2   3   4   5   6   7   8   9
 before    v   .   .   p   .   .   q
 after     v   A   .   p   C   B   q   .   .   .        leg  q - A - B - C

 before    0-6  0-5  0-4  0-3  0-2  0-1
 after     0-9  0-8  0-7  0-6  1-6  1-5  0-3  0-2  4-5
 length     9    8    7    6    5    4    3    2    1
```

The leaves gave up lengths 1, 5, 4. The leg uses 6-1, 1-5, 5-4, which are 5, 4, 1: the same three.

*Still ready.* Over gap 2 now lie all brackets but 4-5, the shortest. So h is still 1 and the gap still serves slot 3. Put the new leaf y there: y lands on slot 2, p moves to slot 4, and the line is

```
 0-10  0-9  0-8  0-7  1-7  1-6  0-4  0-3  new: 2-4  5-6        lengths 10 9 8 7 6 5 4 3 2 1
```

(`example.py` checks all three lines.)

## 1. The swap

**Swap lemma (argued, not refereed).** *Let q be on slot x > 0. Let S be a set of k slots holding leaves of v, none of them q or p. Hang k new nodes on q, as a leg or any other shape, on the slots of S, so that their brackets have the slots of S as lengths, each once. Move the k leaves to N + 1, …, N + k. The result is graceful. A sorted gap g of the old line stays sorted with the same h, and so serves the same slots, exactly when each new bracket is over g if its length is at least g, and not otherwise.*

*Why.* The leaves give up the lengths S and the new brackets take them. The moved leaves have lengths N + 1 to N + k. For the gap: a leaf of v on slot s is over g exactly when s ≥ g. The gap was sorted, so among the slots of S "one of the longest" and "at least g" mean the same. The moved leaves are over g and are the longest. So the gap stays sorted when the new brackets behave like the leaves they replace. ∎

| hung on q | slots | number of choices | keeps a gap g ≤ x | keeps a gap g > x |
|---|---|---|---|---|
| one leaf | x/2 | at most 1 | **never** | always |
| leg of 2 | x/2, x/4 or x/3, 2x/3 | at most 2 | **never** | always |
| **leg of 3** | **a, x − a, x − 2a** | about x/2 | **when a < g ≤ x − 2a** | always |
| two leaves | a, x − a | about x/2 | when a < g ≤ x − a | always |
| one leaf on q₁ (slot x₁) and one on q₂ (slot x₂ < x₁) | (x₁ − x₂)/2 and (x₁ + x₂)/2 | 1, if x₁ and x₂ have the same parity | when (x₁ − x₂)/2 < g ≤ x₂ | when g > x₁ |

*Leg of 3.* The brackets have lengths x − a, x − 2a, a. *All slots below g:* no bracket is over g and all are shorter than g. *x ≥ g:* the bracket of length a joins x − a and x − 2a. If a ≥ g then no new bracket is over g, though a is long. So a < g. Then the first bracket is over g and must be long: x − a ≥ g. Then the second is over g too: x − 2a ≥ g. Then the third is not over g and is short, as wanted.

*One leaf.* The new bracket has the length of its slot s, so |x − s| = s and s = x/2. If x ≥ g it is over g exactly when s < g, the wrong way round.

*Two leaves on two nodes.* The leaf of q₁ gets the length (x₁ + x₂)/2 and the leaf of q₂ the length (x₁ − x₂)/2: each uses the slot of the other. For the gap, the same argument as for a leg of 3. So two single leaves, each of which alone would spoil a gap below, can be hung together. (3,680 swaps and 19,883 gap tests, 0 wrong: `twoleaf.py`.)

*Leg of 2.* Trying the two orders gives only the slots listed. If x ≥ g, the number of new slots at or above g must equal the number of new brackets over g. That leaves only "first node above, second below". The bracket over g is then the one between them, and it would need the length of the higher slot, which is impossible.

*New slots are always below x.* Otherwise the highest new slot would have to be the length of a bracket between two slots of which it is the higher, neither being 0.

*q = v.* The first new node is then itself a leaf of v, and the other two are a leg of 2 on it: slots 3a, a, 2a. There is a free number again, but only gaps above 3a are kept.

*Checks.* 0 wrong on random lines, in both directions of the rule: 4,069 legs of 3, 7,128 pairs of leaves, 1,727 single leaves, 988 legs of 2, with 55,844 gap tests (`swapcheck.py`). Number of swaps, by exhaustive count (`freedom.cpp`), with those keeping some gap g ≤ x in brackets:

| x | 9 | 10 | 11 | 12 | 23 | 24 | 35 | 36 |
|---|---|---|---|---|---|---|---|---|
| leg of 1 | 0 | 1 (0) | 0 | 1 (0) | 0 | 1 (0) | 0 | 1 (0) |
| leg of 2 | 1 (0) | 0 | 0 | 2 (0) | 0 | 2 (0) | 0 | 2 (0) |
| **leg of 3** | 3 (2) | 6 (3) | 5 (3) | 5 (3) | 11 (7) | 12 (7) | 19 (11) | 17 (11) |
| leg of 4 | 5 (1) | 16 (1) | 3 (2) | 11 (2) | 7 (4) | 32 (4) | 12 (6) | 52 (7) |

**Step rule (argued, not refereed).** *Let c be the number of nodes that are neither v nor a leaf of v, counting q even if q is a leaf of v. Let gap g serve p. If 4c < x < g, or if g > 2c and x ≥ g + 4c, then a leg of 3 can be hung on q by a swap, and gap g still serves p.*

*Why.* There are at least 2c values of a to choose from: up to (x − 1)/2 if x < g, and up to the smaller of g − 1 and (x − g)/2 if not. A slot u in use rules out a = u or a = x − u (only one of them is below x/2) and a = (x − u)/2. So the c − 1 used slots other than x rule out at most 2c − 2 values, and a = x/3 is one more. One is left. (If p is itself a leaf of v, count it in c.) ∎

*It repeats, but not for ever.* After the step c has grown by 3, and p, q and g are where they were. So the condition holds again as long as leaves of v remain in the right places. Every step uses up three low leaves and returns three high ones. In 1,930 steps on 300 lines no swap was missing and no line was wrong, with up to 19 legs on one line (`iter.py`).

*Different lines to different lines:* for a fixed a, yes, since the old line can be read back.

## 2. The observation, tested harder

Every (T′, v, p, q) with T′ from 5 nodes up and at most 16 nodes in all (`all.sh`). R is the number of ready lines, compared before and after.

| leg | cases, deg v ≥ 3 | drops | cases, deg v = 2 | drops | cases, deg v = 1 | drops |
|---|---|---|---|---|---|---|
| 3 | 474,315 | **0** | 675,692 | 3 | 752,974 | 26 |
| 4 | 148,557 | **0** | 217,955 | 3 | 245,282 | 12 |
| 5 | 45,985 | **0** | 69,932 | 2 | 79,527 | 5 |
| 6 | 14,016 | **0** | 22,246 | 1 | 25,625 | 4 |
| 7 | 4,181 | **0** | 6,989 | 2 | 8,187 | 5 |

* **Observation:** no drop at deg v ≥ 3, largest degree or not. No parity rule shows for legs of 3 and more.
* **Fails** at degree 2 (5 nodes, a leg of 3, 2 lines to 1) and at degree 1.
* *Positive stays positive:* for legs of 3 to 7 it fails only at deg v = 1, in 6 cases, from two trees. v has one child p, p has one child, and that child has six leaves (or ten, at 13 nodes). A leg of 3 on v itself, the parent of p, takes the count from 1 to 0. The remaining four cases have one to four extra nodes above, with p's parent carrying the leg where I checked (up to 11 nodes).
* For deg v ≥ 4, "positive stays positive" adds nothing new in this range: there every p is ready anyway ([`src/count` §1](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md)).

**The family with the smallest gains.** Let v have j leaves and one bare path, with p the first node of the path. Exact counts of ready lines (`pathcount.cpp`; `pathready.cpp` agrees and goes on to 137,369 at 24, 1,750,384 at 25 272,230 at 26 and 4,849,290 at 29 for j = 2):

| nodes of T′ | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
|---|---|---|---|---|---|---|---|---|---|---|
| j = 1 (deg v = 2) | 45 | **1** | 24 | 274 | **1** | 190 | 2,106 | **1** | 1,122 | – |
| j = 2 (deg v = 3) | 17 | 90 | 368 | 161 | 856 | 5,623 | 1,495 | 9,948 | 89,227 | 18,337 |

* The count depends on the size modulo 3. A leg of 3 on the end of the path stays in the same class. A leg of 4 does not.
* At degree 2 the count is exactly 1 at 9, 12, 15, 18 and 21 nodes. So a leg of 4 takes 274 lines to 1, while a leg of 3 keeps 1 at 1.
* At degree 3 one more *leaf* on the end loses more and more: 368 to 161, 5,623 to 1,495, 89,227 to 18,337, and 1,750,384 to 272,230 from 25 to 26 nodes. The factors are .44, .27, .21, .16.
* **A leg of 4** at degree 3 gains less each time, but the fall is slowing: 13 to 17 nodes 4.7 times, 16 to 20 nodes 4.1, 19 to 23 nodes 3.3, 22 to 26 nodes 3.1, 25 to 29 nodes 2.8. I had guessed that it would soon turn into a loss. These numbers do not show that. Whether it ever loses is open.

**Why the size modulo 3 matters** *(read off the lists at 14 to 22 nodes; the arithmetic is exact, the shape is an Observation)*. In most ready lines (13 of 17 at 14 nodes, 5,622 of 5,623 at 19, 7,842 of 9,948 at 21; nearly all others have p one slot lower) p sits on the top slot N, and then the gap that serves it has g + h = N. The N − h = g longest brackets all cross the gap. Above the gap are N + 1 − g slots, and a path node carries at most two brackets. So exactly 2(N + 1 − g) − g = 2N + 2 − 3g places above the gap are left without a long bracket. This number is fixed modulo 3 by N, and it must be small. So g is about two thirds of N, and the long brackets zigzag between the lowest and the highest third. A leg of 3 lets g grow by 2 and h by 1 and leaves the spare places as they were. A leg of 1, 2 or 4 has to change them. `slack.py` lists the possible values.

## 3. Enough leaves on v

**Theorem A (argued, not refereed).** *Let T be a tree, v a node, and k the number of nodes other than v and its leaves. If v has at least 8(9k + 40)(k² + 1) leaves, T has a graceful line with v on slot 0.*

*The idea.* Start with v and leaves only. Put the children of v that carry something on well separated high slots; that is always allowed. Then hang everything else by swaps, from the top down. Under a node on slot x:

* two children go to a and x − a;
* if the number of children is odd and there is a way down of three nodes, that way goes to a, x − a, x − 2a;
* if the number is odd and there is no such way, one child goes to x/2, and if needed its odd child to x/4.

The last case never needs more than two halvings in a row, because there are at most two levels below x. So no slot has to be divisible by more than 4.

*The count.* Write C = 8(9k + 40).

1. *Decompose.* When a way of three is needed, start at a child with at least two levels below it, then go to its largest child, then to the largest child of that one. The remaining children of each node are treated in the same way, in pairs and at most one way or halving.
2. *Claim:* if a node w with t nodes hanging on it, itself included, sits on slot x ≥ C·t², divisible by 4, everything below it can be placed. More exactly, x ≥ C(1 + G)² is enough, where G is the size of the largest group (a pair with its subtrees, or the subtree a way goes through).
3. *Room for a pair* with subtrees of b₁ and b₂ nodes: a may run from C·b₁² to x − C·b₂², a range of at least C, since (1 + b₁ + b₂)² ≥ b₁² + b₂² + 1.
4. *Room for a way* c₁, c₂, c₃. Let m be the size of the subtree of c₂, and B the size of the largest other group at c₁. Each other child of c₁ has at most m nodes, so B ≤ 2m. We need 2a ≤ x − C·(m − 1)² and a ≥ C(1 + B)². This leaves a range of at least C/2, because (2 + B + m)² − 2(1 + B)² − (m − 1)² − 1 = (1 + B)(1 + 2m − B) + 4m − 1 > 0. The slot x − a of c₂ is large enough too: it is at least x/2, plus half of what c₃ needs, and the other groups at c₂ have at most twice the size of c₃'s subtree.
5. *Choosing a.* Take a divisible by 4: at least C/8 − 1 = 9k + 39 values. The new nodes and their forced halves sit on at most 9 slots, each a different linear expression in a. Each of the at most k used slots rules out at most 9 values, and two of the 9 slots coincide for at most 36 values. So one is left.
6. *Halved nodes* carry only leaves. Pairs of leaves under x/2 or x/4 need about 2k free values, and there are more.
7. The children of v need slots of at most C·k², plus a few steps to avoid used ones. All other slots up to the top hold leaves of v. More leaves only go on top. ∎

*Checks* (`build.py`): 3,215 random trees of five shapes with k up to 300, 0 wrong. The bound is very generous: the builder's highest slot was 2 to 4 times k on average for k ≤ 12, and at most 90 times k for k up to 300.

**Theorem B (argued, not refereed).** *Let p be a child of v with b children, at least ⌊b/2⌋ of them leaves. Everything else is arbitrary. If v has enough leaves, some graceful line with v on slot 0 is ready at p.*

*Why.* Build all other branches, and the ⌈b/2⌉ children of p that need not be leaves, as branches of v by Theorem A. Let all of them lie on slots below g.
*b even:* put p on x = 2g − 1. Each of these children, on slot a, is re-hung from v to p, and gets a leaf of p on x − a as partner. This is the pair swap with a < g ≤ x − a. All brackets of length at least g are over gap g and no other, so h = g − 1 and the gap serves g + h = x.
*b odd:* let one of these children, r, have the highest slot, g − 1, and put p on x = 2g − 2. Hang r on p with the bracket of length g − 1. Now the brackets over g are those of length at least g − 1. So h = g − 2, and the gap serves g + h = x again. ∎

*Checks* (`readyrich.py`): 1,150 random trees, 0 wrong.

**What it says about the candidates of [`src/count`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md).** If W3 or E4 fails, trouble needs v to be poor in leaves compared with the rest, at least for the p of Theorem B. For W3 this covers every v with enough leaves that has a child p with a leaf y, when at least half of p's other children are leaves too. It does not help for fewer leaves: Lemma 1 there says that adding leaves to v is safe, not that taking them away is.

## 4. Other maps, and v without leaves

| map | what happened |
|---|---|
| Leg on the new top slots, old line untouched | **Fails** for q not on a slot close to 0: lengths N + 1 and more reach only from the lowest slots |
| Old line shifted up, leg split between top and bottom (the classical way; compare [arXiv:2605.14295](https://arxiv.org/abs/2605.14295) Theorem 2, not opened here, quoted from README §36) | v leaves slot 0, since the bottom slots go to the leg. Complementing first only exchanges the two ends |
| Leg into a throat beside q ([gluing lemma, README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)) | works, but only for the two nodes beside a throat |
| INSERT: three new slots anywhere, old order kept | works for a share of lines that dies out, see below |
| INSERT and one old leaf moved | works for most q even on one line and without leaves on v; dies out more slowly; no rule found |
| **Swap** | works for every q with room below it, needs leaves of v |

**INSERT.** Share of nodes q on which a leg of 3 fits, random lines with v on 0, readiness ignored (`share.cpp`):

| nodes | 8 | 12 | 16 | 20 | 24 |
|---|---|---|---|---|---|
| share of q | .52 | .28 | .12 | .05 | .03 |
| nodes q per line | 4.2 | 3.4 | 1.9 | 0.9 | 0.6 |

A line has few usable gaps, so one line cannot serve all q. *Taken over all lines* of T′, INSERT still serves most cases. At deg v = 3 without a leaf on v, no line works in 17 of 59 cases at 8 nodes, 59 of 273 at 9, 85 of 1,084 at 10, and 114 of 4,007 at 11 (`ins.cpp`). With one old leaf moved as well, 8 of 2,966 cases are left at 9 nodes for deg v ≥ 3 (`move1.cpp`; a second code, which gives the same INSERT numbers).

**INSERT with one old leaf moved, v without leaves.** Share of nodes q on which the leg fits, on one random line, readiness ignored (`share1.cpp`; 24 to 60 lines per entry):

| nodes | 13 | 16 | 19 | 22 |
|---|---|---|---|---|
| leg of 1 | .59 | .47 | .36 | .25 |
| leg of 2 | .78 | .69 | .46 | .29 |
| **leg of 3** | **.91** | **.87** | **.78** | **.53** |
| leg of 3, no leaf moved | .20 | .13 | .05 | .01 |

A leg of 4 has .94 at 13 nodes. So the longer the leg, the more ways a small change finds room for it, in the same order as the drops in §2. It is the best local change found without leaves on v. But it too serves fewer q as lines get longer, so one moved leaf is not a map for all sizes.

*Where the three nodes go.* On lines of 8 and 9 nodes with deg v ≥ 3, mostly into two or three different gaps, rarely onto the ends or all into one gap. The largest single group is "every gap used is sorted" (`pat.py`). I did not search for rings in the sense of README §34.

**Swap on small trees.** Some line of T′ allows the swap in 1,203 of 31,963 cases at 11 nodes and deg v ≥ 3, and in none of the 4,302 cases without a leaf on v.

**Why "leave the rest alone" fails without leaves on v.** The new line has brackets of lengths N + 1, N + 2 and N + 3. All three run between slots 0, 1, 2 and the top three slots N + 1, N + 2, N + 3; there is no other room. So nodes have to change at both ends, wherever q is. The longest one runs from v to slot N + 3, so (for q ≠ v) an old child of v must move there with everything that hangs on it. With leaves on v this is easy, because v itself takes all three. Without them, one moved branch is seldom enough. I let one branch of v (up to 3 nodes) be laid anew together with the leg, all other nodes fixed. At deg v ≥ 3 with no leaf on v, no line works in 229 of 283 cases at 9 nodes and 928 of 1,143 at 10 (`branch.cpp`). This is a dead end.

**My reading of the observation.** The counts grow: a leg of 3 multiplies R by 24 to 31 in the median (T′ on 11 and 12 nodes, deg v ≥ 3; 34 to 37 at 13). A drop needs a family in which one size class stays small. For legs of 4 such a family exists at degree 2 (§2). At degree 3 I know of none for either length, and no reason why there is none.

## 5. What could be reached, and what remains

**Argued now.** From any line that is ready at p and has leaves of v to spare, these can be hung on a node q with room, again and again, keeping p ready: legs of 3 (so legs of 6, 9, …) and pairs of leaves. Leaves on v and on p are always free ([Lemma 1 of `src/count`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/count/WRITEUP.md)).

**If the leg-of-3 step were shown for every q at deg v ≥ 4** (open), then every (T′, v, p) could be brought down by taking away leaves of p, leaves of v while its degree stays at least 4, and the last three nodes of any bare leg. What cannot be brought down, by size of T′ (`remain.py`):

| nodes of T′ | 12 | 13 | 14 |
|---|---|---|---|
| cases with deg v ≥ 4 | 3,800 | 11,251 | 33,180 |
| no free leaf | 44 % | 44 % | 44 % |
| and no bare leg of 3 either | 33 % | 32 % | 31 % |

So even the full statement would leave infinitely many trees: those whose bare legs all have 1 or 2 nodes (or end in p). It turns every bare leg into one of 0, 1 or 2 nodes, and no more. Single leaves away from v and p, and legs of 2, stay the real problem. The swap shows why they are different: a leaf needs its slot at x/2, and never keeps a gap below q.

**Worth trying next.**
1. *Pieces that free each other.* Two pieces on two nodes, both above gap g, all pairs of slots with the higher one on 17 to 24 and the lower on 12 or more (68 pairs, `rigid.py`): two leaves keep a gap in 32 pairs, a leaf and a leg of 2 in 36 or 33, **two legs of 2 in none**, although 61 pairs have a swap. In a leaf-rich line this decides which trees can be made ready at every p.
2. *A map that changes both ends and renumbers in between.* With one moved leaf the share falls from .91 to .53 between 13 and 22 nodes. How many old nodes must move to keep it near 1: a fixed number, or a fixed part of the line? If a fixed part, no local map exists.
3. *The path family of §2.* Its ready lines have a fixed shape, so their number may be computable for all sizes. That would settle the leg of 4 there.

## 6. Expected and found

| expected | found |
|---|---|
| no drop at deg v ≥ 3, a few at 1 and 2 | right |
| positive to zero a few times at deg v = 2 | wrong: only at degree 1 |
| legs of 5 and more never drop from 7 nodes on | wrong at degrees 1 and 2 |
| swap has a free number from length 3 on, none for 1 and 2 | right |
| swap applies to under a third of ready lines | right, far under |
| INSERT serves nearly every case at deg v ≥ 3 | right only over all lines together |
| INSERT with one leaf moved leaves no case from 8 nodes on | wrong: 4 of 870 at 8 nodes, 8 of 2,966 at 9 |
| laying one small branch of v anew works in most cases without leaves on v | wrong: in under a fifth |
| two legs of 2, or a leaf and a leg of 2, keep a gap for most pairs of slots | wrong: none, and about half |
| INSERT with one leaf moved is below half of the nodes q at 16 nodes | wrong: .87; it reaches .53 at 22 |
| greatest slot in Theorem A a small multiple of k | right for small k; up to 90 k for long paths |
| a leg of 4 or 5 drops in the path family by 20 nodes at degree 3 | wrong: 368 to 1,495 and 90 to 1,495; nor by 29 nodes for a leg of 4 |
| 29 nodes in that family: about 5,000,000 | 4,849,290 |

## 7. Commands

```sh
cd src/count; mkdir -p out; g++ -O3 -march=native -fopenmp -w -o out/rows rows.cpp; for n in 5 6 7 8 9 10 11 12 13 14 15 16; do out/rows $n > out/r$n; done
cd ../leg3; mkdir -p out; for p in ins share move1 branch freedom pathcount pathready share1; do g++ -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done
sh all.sh      # 16 nodes: about 35 minutes for the table, 1 minute for the comparison
python3 legs.py 11 3; python3 example.py
python3 swapcheck.py 1 300; python3 swapcheck.py 7 1500; python3 iter.py 1 150; python3 iter.py 2 150
python3 build.py 1 300 1 12; python3 build.py 5 300 1 12; python3 build.py 2 40 20 60; python3 build.py 3 3 150 300; python3 readyrich.py 1 1000 10; python3 readyrich.py 2 150 40
out/ins 8 3; out/ins 9 3; out/ins 10 3; out/ins 11 3; out/move1 8 3; out/move1 9 3; out/share 24 60 1; python3 pat.py 9 3
python3 twoleaf.py 1 400; python3 rigid.py 24; out/branch 9 3 3; out/branch 10 3 3; out/freedom 3 9 10 11 12 23 24 35 36; out/pathcount 1 14 15 16 17 18 19 20 21 22; out/pathcount 2 14 15 16 17 18 19 20 21 22 23
python3 remain.py 14 4; python3 slack.py 2 13 40; python3 least.py 10 4; out/share1 22 24 1 3; DIST=1 out/pathready 2 14 19 21; out/pathready 2 24 25 26      # 26 nodes: some minutes; 29 nodes: about 40 minutes
```
