# Home is almost everything: what that settles, and what it does not

**Question.** [`src/renumber`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/renumber/WRITEUP.md) §4c left "home to home" as the strongest candidate for an induction: put a leaf into a line of the largest component ("home") of T − y and land in home(T). Missing was a reason, readable from one line, why that line is in home. Is there one?

**What was found.**

1. **Home is practically the set of all lines.** Let a step free *all* leaf brackets and move at most 4 others. Then **all** lines of (T, v) are joined, for every tree on 8 to 13 nodes, v of largest degree. At 14 nodes 2 lines of 29,227,097 are left out; with 5 others, none. **Observation**, exact. (§1)
2. **So home to home is not a stronger hypothesis.** Where all lines are joined, it says exactly: *some line of T has a leaf not on v that comes off alone.* That is candidate E ([README §32](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)) with a choice of leaf. The missing "why" is not "why is my line in home" but "why does a ready line exist at all". (§2)
3. **For no fixed step size are all lines always joined**, for two separate reasons, each argued for all sizes (not refereed):
   * **a hub with big branches is frozen**, even when every branch below a given size may be lifted for free (§3);
   * **the lonely zigzag**: on the path with v next to its end, every other line differs from the zigzag in at least log₂((N + 1)/3) brackets. So the zigzag is alone in its component for every fixed step size, once the path is long. (§4)
4. **No readable certificate for home was found, and 14 properties were tried.** Lines outside home look like the others. A throat does not put a line in home. (§1, §5)
5. **Strong tournament.** Ask that *every* line with property R gets in two steps to a ready line whose insert has R again, for some leaf y. Best of 15: **TL = "the two longest brackets both hang on v"**: no failure among all trees T on 10 to 15 nodes. It **fails** at 17 nodes (legs 14, 2). With R = "any line" it fails at 12. (§5)
6. **Large trees** (samples). On thin spiders with 30 to 54 nodes walks by 3-steps meet a ready line for nearly every node; from independent starts two walks met on the same line at 20, 23 and 26 nodes. On bushy trees with 30 nodes plain 3-steps can be stuck after 5 lines. (§6)

**What it means for PD**: §7. Expected results, written first: [`expected.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/home/expected.md); what came out is in §8. No literature search was made; no claim of novelty.

**Words.** T is a tree, v a node of largest degree, always on slot 0; slots 0..N. *Plain j-step*: at most j brackets change place. *H(j)*: the leaves of one node and of v are free, at most j others move (`src/renumber` §4b). *L(j)*: all leaf brackets are free, at most j others move. *Ready for p*: a leaf can go in at node p. *Legs a, b, c*: v with bare paths of a, b, c nodes.

---

## 0. One example, slot by slot

T = legs 4, 2. The leaf to add is y, the tip of the short leg. So T − y = legs 4, 1 on slots 0..5, and p is the leaf on v.

```
 Z, the zigzag          0-5  0-4  1-4  1-3  2-3        leaf of v on 5,   long leg 4, 1, 3, 2
 lengths                 5    4    3    2    1
```

*Is Z ready for p = slot 5?* Every gap of Z is sorted. Slots that can take a leaf: gap 0|1 has 2 brackets over it, new length 4, reaches slot 4. Gap 1|2: 4 brackets, length 2, slots 0 and 3. Gap 2|3: all 5, length 1, slots 2 and 3. Gap 3|4: 3 brackets, length 3, slots 1 and beyond the end. Gap 4|5: 1 bracket, length 5, slot 0. **Slot 5 never comes up.**

*One step.* Move the bracket of length 3 from 1-4 to 2-5:

```
 W                      0-5  0-4  2-5  1-3  2-3        leaf of v on 4,   long leg 5, 2, 3, 1
```

Now p is slot 4, and gap 0|1 (brackets 0-5 and 0-4, the two longest) reaches slot 4. Open that gap; everything from slot 1 on moves up by one; the new leaf sits on slot 1:

```
 line of T              0-6  0-5  3-6  2-4  3-4   new: 1-5     lengths 6 5 3 2 1 and 4
                        short leg 5, 1       long leg 6, 3, 4, 2
```

Both Z and W are TL lines, and so is the result.

This example contains the whole story. Z becomes W by one bracket here. On long paths Z needs more and more brackets to become anything else (§4), and it is ready for p only when N = 1 mod 3.

## 1. How much is outside home

Exact, all lines, all (T, v) with v of largest degree (`comps.cpp`, `conn.cpp`).

| nodes | trees | lines | outside, plain 4 | outside, H(3) | outside, H(4) | outside, L(3) | **outside, L(4)** |
|---|---|---|---|---|---|---|---|
| 10 | 145 | 9,708 | .57 % | .69 % | 1 line | .26 % | **0** |
| 11 | 338 | 63,910 | .51 % | .43 % | 1 line | .21 % | **0** |
| 12 | 811 | 451,555 | .41 % | .27 % | 3 lines | .06 % | **0** |
| 13 | 1,970 | 3,525,782 | .30 % | .26 % | 32 lines | .05 % | **0** |
| 14 | 4,857 | 29,227,097 | | | | | **2 lines** |

*Least j that joins all lines*, number of trees:

| nodes | plain: 3 or less / 4 / 5 / 6 / 7 | H: 2 or less / 3 / 4 / 5 | L: 1 or less / 2 / 3 / 4 |
|---|---|---|---|
| 11 | 40 / 227 / 66 / 5 / – | 67 / 223 / 47 / 1 | 44 / 150 / 124 / 20 |
| 12 | 51 / 513 / 223 / 24 / – | 89 / 490 / 229 / 3 | 75 / 346 / 345 / 45 |
| 13 | 55 / 971 / 886 / 54 / 4 | 120 / 975 / 865 / 10 | 148 / 698 / 961 / 163 |

At 14 nodes H(5) and L(5) join everything. The two trees that L(4) does not join at 14 nodes are `((((((()()))((()())))))()())` and `(((((((()())(()()))))))()())`, one line each.

**The other components** are mostly single lines (at 12 nodes, H(3): 577 single, 117 pairs, 75 larger, the largest 17).

**What the outside lines look like: like the others.** Shares, 12 nodes, H(3):

| | lines | throat | longest loop 5 or more | longest loop at most 3 | no node ready | 3 or more nodes ready | TL |
|---|---|---|---|---|---|---|---|
| outside home | 1,225 | .02 | .72 | .06 | .06 | .41 | **.46** |
| all lines of the same trees | | .02 | .71 | .09 | .07 | .37 | **.66** |

* The one visible difference is TL, and it is a tendency, not a rule.
* *"A line with a throat is in home"* **fails** for H(4) at 13 nodes: `(((()()))((()()))((()())))`, brackets 0-12 1-12 1-11 1-10 0-8 2-9 2-8 2-7 0-4 3-6 3-5 3-4. This tree has 57 lines and 21 of them are outside; it accounts for two thirds of the 32. It is three equal branches, each a small star on a stem.
* So I have no sentence "outside exactly when ...". Which lines are outside depends on what other lines happen to exist. §4 gives one line that is outside for a reason.

## 2. What home to home then says

**Remark (argued).** *Suppose all lines of (T, v) are joined and all lines of (T − y, v) are joined. Then "some line of home(T − y), ready for y, has its insert in home(T)" holds exactly when y comes off alone in some line of (T, v).*
Taking y off gives a line of T − y ready for y; putting it back gives the line of T. Being in home is automatic on both sides. ∎

* With L(4) this covers every T on 9 to 13 nodes. With H(4) all but a handful of lines are covered.
* This explains why home to home had no exceptions, and why .9998 or more of the inserts landed in home: there is almost nowhere else to land.
* As an induction it is empty in the same measure. The hypothesis "T − y has a home" is "T − y has a line". What has to be shown is that one of its lines is ready for y, and being joined does not show that: a joined set can miss the ready lines.

What joinedness *does* give: if one ready line exists, every line can walk to one. That is C(j) of `src/renumber` §4 with any number of steps.

## 3. First reason why not all lines are joined: heavy hubs

`src/renumber` §2 shows that a node with many *leaves* freezes under plain steps. Lifting the leaves cures that. It does not cure a node with many bigger branches.

Call a bracket *light* if the branch hanging on it (away from v) has fewer than 2^r nodes, otherwise *heavy*. An (r, j)-step: all light brackets are free, at most j heavy ones move. For r = 0 this is a plain step, for r = 1 it is L(j).

**Theorem 1 (argued, not refereed).** *For every r and j there is a tree T with v of largest degree whose lines are not all joined by (r, j)-steps.*

*The tree.* Take the double star: v and c joined, b leaves on each, b ≥ 2, b > j. Then double it r times: *doubling* hangs one new leaf on every node.

*Two lines of the double star*, N = 2b + 1:

* c on b + 1, its leaves on 1..b, the leaves of v on the slots above c.
* c on b + 3, its leaves on 2..b + 1, the leaves of v on 1, b + 2 and the slots above c.

In both, the lengths c − y over the leaves y of c are the same set as the slots y themselves (the set is symmetric about c/2), and v's brackets have the lengths of their slots. So every length occurs once.

*Doubling a line* on slots 0..m: the node on slot i goes to 2i, its new leaf to 2(m − i) + 1. Old brackets get the even lengths. New brackets get |2m + 1 − 4i|, all odd numbers 1 to 2m + 1 once each. (Classical; the smallest case of Stanton–Zarnke, see [README §35](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md).) v stays on 0, and c stays on two different slots, 2^r (b + 1) and 2^r (b + 3).

*Why c cannot move.* After r doublings every old leaf carries a branch of 2^r nodes, so c has b + 1 heavy brackets: to v and to its b old leaves. Every node other than v and c has at most one heavy bracket, the one towards v. Suppose a step changes the slot of c, from x to x′. A heavy bracket of c that did not move is still at x, so it is now a heavy bracket of the node on x, which is not v and not c. There is at most one such. So at least b heavy brackets moved, and b > j. ∎

*Checks.* `freeze.py`: both lines, same tree, v of largest degree, number of heavy brackets, for b = 2 to 40 and r = 0 to 3.
*A family where the need is seen exactly* (`tree.cpp`; all lines): v with b leaves and a child c that carries b branches of 2 nodes.

| b | 2 | 3 | 4 | 5 |
|---|---|---|---|---|
| nodes | 8 | 11 | 14 | 17 |
| lines | 5 | 44 | 266 | 2,159 |
| least j for L(j) to join all | 3 | 4 | 4 | 5 |

If a step may take up *one node with all its brackets* and the leaf brackets, these trees are joined at once (j = 0). So the obstruction is the hub as a whole, not its leaves.

## 4. Second reason: the lonely zigzag

T_k = legs k, 1: a path with v next to its end; N = k + 1. The zigzag is

`Z:  0-N,  0-(N-1), 1-(N-1), 1-(N-2), 2-(N-2), …` with the leaf of v on slot N.

Number the brackets s = 1, 2, …, N from the longest, so bracket s has length N − s + 1. In Z it joins the low slot ⌊(s − 1)/2⌋ to the high slot of *depth* ⌊s/2⌋ (depth of slot x = N − x).

**Theorem 2 (argued, not refereed).** *Let L be another graceful line of T_k with v on slot 0. Let s₁ < s₂ < … < s_j be the numbers of the brackets in which L and Z differ. Then s₁ ≤ 3, s_{i+1} ≤ 2 s_i, and N ≤ 2 s_j − 1. Hence j ≥ log₂((N + 1)/3).*

*s₁ ≤ 3.* If L contains 0-N, 0-(N−1) and 1-(N−1), then v's neighbours are N and N−1, and N−1 is no leaf. So the leaf on v is N, and the rest is a path starting at 0 on slots 0..N−1. Such a path has only one graceful line, the zigzag: going down in length, each bracket has only one place left. So L = Z.

*The main step.* Let t = s_i and suppose brackets t + 1, …, t + r of L are where Z has them, with r ≥ t. I show L = Z, a contradiction. This gives r ≤ t − 1 for the untouched stretch after s_i, which is the claim. (After s_j the stretch runs to N, so N − s_j ≤ s_j − 1.)

1. The t longest brackets of L are longer than N − t. So each joins a low slot in 0..t − 1 to a high slot of depth at most t − 1. Since 2t ≤ t + r ≤ N these two groups do not meet.
2. Every node has at most 2 brackets. The untouched stretch reaches bracket 2t at least, so it already fills every low and high slot of depth between ⌊t/2⌋ + 1 and t − 1. At the front it takes: for t even, both places of the low slot t/2 and one place at the high depth t/2; for t odd, one place at the low slot (t − 1)/2 and both at the high depth (t + 1)/2.
3. Count the places left for the t longest brackets. Low side: exactly t. They need t, so all are taken. High side: t + 1. They need t, so exactly one place stays empty, at some depth a.
4. Add up. A bracket from low slot x to depth u has length N − x − u. The t longest lengths add up to tN − t(t − 1)/2, so the depths of all their ends (low slot = depth) add up to t(t − 1)/2.
   Filling all places on both sides gives, for t even, 2·(t/2)(t/2 − 1) + t/2 = t(t − 1)/2; for t odd, (t − 1)²/4 + (t² − 1)/4 = t(t − 1)/2. The empty place takes a away. So **a = 0**: slot N has only one bracket among the t longest.
5. Now go down from the top. Bracket 1 is 0-N. Bracket 2 is 0-(N−1) or 1-N, and slot N has its one bracket: 0-(N−1). Bracket 3, if t ≥ 3, is 0-(N−2), 1-(N−1) or 2-N; slots 0 and N are used up: 1-(N−1). So L and Z agree in brackets 1 to min(t, 3). If t ≥ 3, then L = Z by the first part. If t = 2, they agree in bracket 2 = s₁. (t = 1 does not occur, since 0-N is forced.) Contradiction. ∎

*Checks.* Two programs that share nothing: `zig.cpp` for the distances (k to 20), `zigcheck.py` for the three inequalities on every line (k to 11). The factor 2 is reached, so the step is sharp.

| k | 4 | 5 to 7 | 8 to 10 | 11 to 13 | 14 to 17 | 18 to 20 |
|---|---|---|---|---|---|---|
| brackets in which the nearest line differs | 1 | 2 | 3 | 4 | 5 | 6 |

The real distance looks like k/3, far above the bound; the nearest line often changes every third length (k = 19: lengths 18, 15, 12, 9, 6, 3). **Observation**, k ≤ 20.

**Consequences.**

* For every j the zigzag of T_k is alone in its component of plain j-steps once N + 1 > 3·2^j. For L(j)-steps, which can free at most two more brackets here, once N + 1 > 12·2^j. So *"home is everything"* fails for every fixed j, on paths, with no hub anywhere.
* The zigzag has a throat, sorted gaps everywhere, many ready nodes and both longest brackets on v. So *none of these properties, alone or together, puts a line in home.*
* Z is ready for the leaf on v exactly when N = 1 mod 3 (`zigcheck.py`, N to 300). So with T − y = legs k, 1 and y the second node of the short leg, "every line reaches a ready line by j-steps" fails for every j, at every large N not 1 mod 3. The other leaf of legs k, 2 is not touched by this.

## 5. The strong tournament

Weak form (as in home to home): *some* R line of T − y is ready and its insert is an R line. An induction needs more, because it does not choose the line it is handed. Strong form: *some leaf y (not on v) such that **every** R line of T − y has, within two L(4)-steps, a line ready for y whose insert is an R line of T.* If this held for all sizes, and R lines exist at the start, the conjecture would follow.

Trees T for which it fails (`tour.cpp`, exact; the star is left out; "none" = T has no R line):

| R | none, 13 nodes | weak, 13 | strong at 11 | 12 | 13 | first failure met |
|---|---|---|---|---|---|---|
| any line | 0 | 0 | 0 | 1 | 0 | legs 10, 1 |
| **TL: the two longest brackets on v** | 0 | 0 | **0** | **0** | **0** | (8 and 9 nodes: legs 4, 3 and 5, 3) |
| at least 2 sorted inner gaps | 0 | 0 | 0 | 1 | 0 | legs 10, 1 |
| a leaf not on v comes off alone | 0 | 1 | 1 | 2 | 1 | v with leaves and one leg of 2 |
| a leaf or a pair not on v comes off | 0 | 1 | 1 | 2 | 1 | the same |
| PD line | 0 | 8 | 1 | 4 | 16 | `(((()())(()))()()()())` |
| longest loop at most 4 | 0 | 4 | 1 | 4 | 21 | `(((()()()()))()()()())` |
| longest loop at most 3 | 6 | 82 | 16 | 43 | 114 | `(((()()()))()()()()())` |
| ready at 2 or more nodes | 0 | 4 | 4 | 5 | 4 | legs 5, 5 |
| ready at 3 or more nodes | 6 | 6 | 5 | 5 | 6 | |
| shortest bracket ends in a leaf | 0 | 0 | 1 | 5 | 15 | |
| TL and that | 0 | 0 | 2 | 2 | 7 | |
| N is not a leaf | 0 | 12 | 8 | 17 | 13 | |
| throat | 206 | 271 | 81 | 160 | 279 | |
| the brackets of v are the longest | 53 | 62 | 28 | 37 | 62 | |

(The first failure is the one met first at 11 to 13 nodes, not the smallest.)

* **TL holds on** all 4,856 trees at 14 nodes and all 12,084 at 15 (`tl.cpp`); every (T, v) on 8 to 14 nodes has a TL line. "Any line" fails again at 14. With H(4)-steps TL fails for 3 trees at 14; with L(3)-steps and three steps for 62.
* **TL fails at 17 nodes** (`strong.cpp`, exact): legs 14, 2 (one leaf leaves a TL line that needs 3 steps, the other leaves the zigzag, which never gets there) and legs 13, 1, 1, 1 (3 of 5,011 TL lines need 3 steps). Not found at 16 nodes in the 9 spiders tried; 16 is not searched completely.
* With *some* fixed number of steps instead of two, TL is open: on all spiders tried to 19 nodes one leaf always serves every TL line in at most 3 steps. The number grew from 2 to 3 at 17 nodes. I expect it to go on growing slowly.
* *Core* (§34) was not run: 292 of 1,970 trees at 13 nodes have no such line, so it cannot be R. *Degree at least d in the step graph* is not readable from the line, and it asks for the walk it should replace.

## 6. Large trees, by sampling

Start lines come from [`src/pdfind/beam.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/pdfind/beam.cpp) with different seeds (they are PD lines, so not a fair sample). Steps are plain j-steps (`walk.cpp`).

**From one line outwards, 3-steps, thin spiders:** steps until every node class p with room has had a ready line.

| legs | nodes | classes | steps | lines looked at |
|---|---|---|---|---|
| 20, 6, 3 | 30 | 29 | 3 | 584 |
| 16, 14, 1 | 32 | 31 | 4 | 3,001 |
| 30, 7, 1 | 39 | 38 | 4 | 704 |
| 12, 12, 8, 7 | 40 | 27 | 4 | 2,028 |
| 45, 7, 1 | 54 | 53 | 52 of them in 5 | 3,001 (stopped) |

Random walks that count only TL lines with TL inserts serve all classes on the first, second and third of these and 50 of 53 on the last within 10 s; on legs 12, 12, 8, 7 one of two walks did.

**Bushy trees.** On two random trees with 30 nodes plain 3-steps closed after 5 and 103 lines with 15 and 5 classes unserved (an exact NO for those start lines). With 4-steps, random walks of 12 s on 7 trees of 30 and 40 nodes, 4 walks each: all classes served by at least one walk on 3 trees; on the other 4, 9 of 13, 7 of 19, 11 of 27 and 17 of 24 at best. This is undecided, not NO. L-steps were not built for large trees.

**Do walks from different starts meet?** Two random walks by 4-steps, 9 s each, stopping when one steps on a line the other has seen:

| legs | 9, 7, 3 | 10, 8, 4 | 12, 8, 5 | 14, 10, 1 | 14, 9, 7 |
|---|---|---|---|---|---|
| nodes | 20 | 23 | 26 | 26 | 31 |
| pairs that met | 2 of 2 | 1 of 1 | 0 of 2 | 1 of 2 | 0 of 2 |

About 10^5 lines are seen per walk, so at 31 nodes a miss says nothing. No common canonical form was found; "reach a throat line" is not one, as many trees have none.

## 7. What this means for PD, and the exact missing step

* PD is not a certificate either: as R it fails, in the weak form for 8 trees at 13 nodes and in the strong form for 16.
* **Closed off.** (a) "Show that the line is in home": in the range computed it nearly always is, and it does not help. (b) "All lines are joined by steps of bounded size": Theorems 1 and 2. (c) "Every line, or every line with a throat, or every TL line, reaches a ready line by bounded steps, *for every leaf y*": the zigzag of legs k, 1.
* **The missing step, exactly:** *for some leaf y of T, at least one line of T − y is ready for y.* Steps can carry a ready line to every other line of its component. They cannot create the first one. Any proof has to produce it: by a rule that *builds* it (rings, §34 and §35 of the README), or by counting ready lines and showing the number is not zero.
* **What is still worth trying.** (i) The strong form with TL and y chosen by a rule (on spiders: a leaf whose removal does not leave a leg of length 1), with the number of steps allowed to grow. (ii) Counting: at 13 nodes the ready lines are about a quarter of all lines for a typical p (`src/renumber` §1), and the smallest share in any case is .05. A lower bound for that share, even a very weak one, gives E.

## 8. Expected and found

| expected | found |
|---|---|
| home .99 or more at 12 nodes, the rest unnameable singles | right; much closer to 1 than I thought (3 lines) |
| throat does not imply home | right (13 nodes), and Theorem 2 says why for all sizes |
| PD lines nearly always in home, a few counterexamples by 11 | not measured by itself; as R, PD fails |
| least j joining all: 5 to 6 with one hub, 5 with all leaves, at 12 nodes | 5 and 4: smaller |
| large trees: 20 to 40 neighbours with 4 brackets, no stuck walk | thin trees have more than that; some bushy ones have only a few |
| two walks do not meet | wrong up to 26 nodes |
| no property both sufficient and always there | right so far |

## 9. Commands

```sh
cd src/home; mkdir -p out; for p in comps conn tour tl tree strong iso zig walk; do g++ -std=c++17 -O3 -march=native -fopenmp -w -o out/$p $p.cpp; done
g++ -O3 -march=native -pthread -w -o out/beam ../pdfind/beam.cpp                  # needs networkx for ../pdfind/fam.py
for n in 8 9 10 11 12 13; do for v in 0 1 2; do out/comps $n $v; done; done        # section 1; v = 0 plain, 1 H, 2 L
out/conn 14 2 4; out/conn 14 2 5; out/conn 14 1 5
DUMP=3 out/comps 12 1 out/o12_1.txt; DUMP=1 out/comps 12 0 out/all12.txt; python3 stats.py out/o12_1.txt out/all12.txt; DUMP=4 out/comps 13 1 out/o13_1.txt; python3 show.py < out/o13_1.txt
python3 freeze.py 40 3; HUB=1 out/tree $(python3 fam.py K "(())" 2 3 4 5)          # section 3
python3 zigcheck.py 11; out/zig 20; out/iso 2 $(python3 fam.py legs 14,1 18,1)      # section 4
for n in 7 8 9 10 11 12; do out/tour $n 2 4; done                                  # section 5 (T - y on n nodes)
out/tl 13 2 4 2 1; out/tl 14 2 4 2 1; out/tl 13 2 4 2 0; out/tl 13 1 4 2 1; out/tl 13 2 3 3 1
out/strong 2 4 $(python3 fam.py legs 14,2 13,1,1,1 14,4 11,7)
python3 fam.py legs 20,6,3 45,7,1 | out/beam 3 3 | grep FOUND | sed 's/FOUND//' > out/l; out/walk ready 3 3000 1 < out/l; TL=1 out/walk roam 3 10 1 < out/l     # section 6
```

`walk` and `beam` stop on a clock, so their rows vary a little. `walk meet` (growing both sides evenly) is not used above. All-tree runs at 14 nodes take about a minute on 4 cores, everything else less.
