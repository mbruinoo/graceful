# The induction step: undo one short cycle

> **Status (23 Dec 2026).** Where the text below says "not refereed", it is older than its referee reports ([`cycle_A`](../../tools/meet/referee/cycle_A.md), [`cycle_B`](../../tools/meet/referee/cycle_B.md)). README §30 says which parts are **Proved**, with the repairs, and which are not.

**What was found.**

1. **A property that steps down by an argument, not by a check.** Put v on slot 0 of a graceful line and let π(c) be the length of the bracket from slot c towards v. Then π is a permutation of 1..n−1, and hanging all nodes of any one cycle of π straight onto v
   leaves a graceful line, with v still on slot 0 and still of largest degree. Repeating it ends at the star (§1, argued for all sizes, not refereed).
2. **Short cycles seem to be enough. C5:** *for every tree and every node v of largest degree, some graceful line with v on slot 0 has all cycles of π of length at most 5.* **Observation**, and with 4 in place of 5: all trees on 5 to 18 nodes (197,291 pairs (T, v) at 18, found in 24 s, every line re-checked by a separate program).
   C5 implies the conjecture. It asks nothing about peels, so it is not PD, and it is far cheaper to test.
3. **"Largest degree" is what makes it work.** For an arbitrary v the longest cycle needed is n − 2 at 9 to 12 nodes; for v of largest degree it is 4.
4. **The bound 4 Fails at 22 nodes**, on the path with v next to its end (exhaustive); 3 **Fails** at 9 nodes and 2 at 7. With 5 the number of lines on that path grows steadily: 541, 642, 914, 1,274, 1,659 at 22 to 26. For largest degree 3 or more no failure of 4 is known.
5. **Why leaf steps alone do not close (§3).** Going back by single leaves and true pairs loses more pairs at every size from 12 on: 6, 9, 23, 49. One PD line reaches about 2.4 of the trees one leaf up, at every size, while the number of trees grows by about 2.45 per node.
6. **The missing move is an exchange:** two branches re-hung at once with their two lengths swapped. With it, the PD lines reachable from the star alone cover every pair to 15 nodes (§2).

**What is still missing.** The step *up*. §1 says every C5 line of T comes from a C5 line of a tree closer to the star by adding one cycle of at most 5 branches. Nothing here shows that T always has such a line. That is an existence question equal in strength to C5 itself (§5).

**Argued** (not refereed): §1, the one-line reduction in §4. **Only checked**: everything else. Expected results, written first and often wrong, are in [`expected.md`](expected.md); kills in [`kills.txt`](kills.txt).

*Literature.* Branch transfers with a sum condition (two branches from one node to one node) are **Classical**: Hrnčiar and Haviar, as described in Superdock, [arXiv:1402.6570](https://arxiv.org/abs/1402.6570); also in [the post Graceful Graph Moves](https://prideout.net/blog/graceful-moves/graceful-moves-20260530-a.md).
Labelings as permutations with signs are in Gnang, [arXiv:1811.07614](https://arxiv.org/abs/1811.07614), seen only through a search summary, not read. Two web searches found nothing on cycle lengths of π or on largest degree. That is a thin search and no claim of novelty.

---

## 1. The cycle lemma

```
 slots   0   1   2   3   4   5          v on 0
 star    every slot c hangs on 0 with a bracket of length c:            pi = identity
 swap    1 and 3 exchange lengths:  1 gets length 3 -> hangs on 4;  3 gets length 1 -> hangs on 4 (or on 2)
         lengths used before {1,3}, after {1,3}: nothing else has to change
```

Let L be a graceful line of a tree T on slots 0..N, v on 0. For c ≥ 1 let p(c) be the next slot on the way to v, and π(c) = |c − p(c)|.

**Lemma.** *(a) π is a permutation of 1..N. (b) Let Z be a union of cycles of π, and put p(c) = 0 for every c in Z. The result is again a graceful line of a tree, with v on 0. Its permutation is the identity on Z and π elsewhere. (c) The degree of v goes up by the number of c in Z that did not hang on v; no other
degree goes up. The sum of the distances to v goes down, unless every c in Z already hung on v.*

1. Each edge is c–p(c) for exactly one c ≥ 1. The N lengths are 1..N, each once. That is (a).
2. π maps Z onto Z. So the brackets of Z had the lengths Z, all together. Afterwards c in Z has a bracket of length c, again the lengths Z. The other brackets do not move. So the lengths are still 1..N.
3. From any slot follow the new p: it is the old way to v, cut short at the first node of Z. So every slot still reaches 0, and N edges on N + 1 connected slots make a tree.
4. A node loses the children that lie in Z and gains none, except v. A way to v that is cut short gets shorter. ∎

**Consequences.**

* *C_k is closed downwards.* If all cycles of L have length at most k, so do those of the new line, and v still has the largest degree. So **every C_k line of T other than the star comes from a C_k line of a tree closer to the star, by one move with at most k branches.**
* *The cycles are independent.* Any subset of them can be undone, in any order, and every line on the way is graceful.
* *The move upwards, as a bracket rule.* Take branches of v on slots c₁, …, c_j. Hang c_i on c_i + c_{i+1} or c_i − c_{i+1} (indices round the cycle). One branch: c goes to 2c. Two branches a < b: a goes to a + b, b goes to a + b or to b − a. The result is graceful whenever it is a tree.
* *Room.* If c gets a length d > c, it can only go to c + d. So the largest slot M of a cycle follows a slot of at most N − M, slot N always hangs on v, and a cycle of length 2 or more never contains N.

*Check.* `c4chk.py` undoes every single cycle of every line it reads and tests the result from the definition: 0 bad on all lines of §2.

## 2. How long must the cycles be?

Largest-degree v. `cyc.cpp` lists every graceful line; the entry is the number of pairs whose best line has that longest cycle.

| nodes | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pairs | 14 | 29 | 63 | 145 | 338 | 811 | 1,970 | 4,857 | 12,085 | 30,405 | 77,123 | 197,291 |
| 1 or 2 is enough | 12 | 24 | 50 | 115 | 252 | 568 | 1,278 | 2,905 | 6,700 | 15,797 | | |
| 3 needed | 2 | 5 | 12 | 28 | 82 | 238 | 686 | 1,945 | 5,368 | 14,591 | | |
| 4 needed | 0 | 0 | 1 | 2 | 4 | 5 | 6 | 7 | 17 | 17 | | |
| **more than 4** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

At 17 and 18 only "at most 4" was tested, by `c4.cpp`, which starts from the tree. The two programs share no code and agree at 12 nodes (568, 238, 5).
Any v instead of a largest one: longest cycle needed 7, 8, 9, 10 at 9, 10, 11, 12 nodes, for 7, 10, 11, 11 rooted trees.

**Thin trees decide the constant** (`thincount.sh`; number of lines, twin branches named once):

| family | bound | lines |
|---|---|---|
| path, v next to the end | 3 | none from 11 nodes on (to 30) |
| | 4 | 15, 9, 2, 4, **0**, 1, then **0** at 24 to 30 |
| | 5 | 138, 181, 240, 402, 541, 642, 914, 1,274, 1,659 (18 to 26) |
| v with two leaves and one leg | 3 | none from 15 on (to 32) |
| | 4 | 71, 140, 154, 183, 278, 424, 519, 598, 732 (14 to 22) |

(First row of 4: 18 to 23 nodes.) I had expected every fixed bound to rise and then die out. For 5 on the path and 4 on the broom that is not what happens in this range. Nothing rules it out later.

**Beyond 18.** "Found" passes `c4chk.py`; "open" means the clock ran out.

| trees | bound | found | open or none |
|---|---|---|---|
| killer trees of `src/mine/universal.py` to 40 nodes, 55 pairs | 4 | 54 | 1 open |
| random, largest degree 3 / 5, 24 nodes | 4 | 56 / 60 of 60 | 4 none: all four are the path of finding 4 |
| all inner degrees 3, 22 nodes; 32 nodes | 4 | 60 of 60; 23 of 24 | 1 open |
| combs on 24 nodes (two were undecided for PD) and S(3,4,5,6,10) | 4 | 6 of 6 | |
| the other two trees left undecided for PD in [`glue_A`](../../tools/meet/referee/glue_A.md) (31 nodes) | 4 | 2 of 2 | |
| three-legged spiders, 24 to 36 nodes | 4 | 34 of 42 | 8 open |
| the 13 open trees of these rows | **5** | **13 of 13** | |
| random, largest degree 4, 40 nodes | 5 | 12 of 12 | |
| all inner degrees 3, 42 nodes | 5 | 4 of 8 | 4 open |
| paths on 40 nodes and a comb on 42 | 5 | 23 of 25 | 2 open |
| many different branches, 29 to 46 nodes | 5 | 4 of 6 | 2 open |
| random, 50 and 60 nodes, 7 s a tree | 5 | 0 of 20 | 20 open |

So 50 nodes is where this simple search stops. It says nothing against C5.

## 3. PD: which moves close downwards

`chain.cpp` computes the *largest* class of PD lines in which every line steps back, by the listed moves, to another line of the class, down to the star. Any property P+ stronger than PD with such a step lies inside it. So a pair missing here is missing for **every** such P+. Pairs missing:

| moves | bases | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|
| leaf, true pair | star, paths, and each missing pair becomes a base | 1 | 0 | 0 | 6 | 9 | 23 | 49 |
| the same and clean sets of up to 4 | same | 1 | 0 | 0 | 2 | 1 | 16 | 31 |
| the same, branches re-hung onto v, nodes of degree 2 smoothed | same | 0 | 0 | 0 | 0 | 0 | 2 | 1 |
| **only slides at one size** (one bracket moved, or two branches re-hung with lengths kept or swapped, distances to v falling) | star | 1 | 0 | 0 | 0 | 0 | | |
| **leaf, pair and slides** | **star** | 0 | 0 | 0 | 0 | 0 | 0 | **0** |

* The last class holds 2,145,226 of the 2,401,359 PD lines at 15 nodes, 89 %. The one miss of slides alone is the 9-node path `((())(((((()))))))`.
* *What does the work* (`abl.sh 13`): flips alone (one branch, length kept) reach nothing: 1,962 of 1,970 pairs missing. Adding exchanges leaves none missing. The classical transfer (both branches from one node to one node) leaves 1,533. So the two branches must be allowed to go to different nodes.
* **The exceptions to the plain step** (leaf or true pair not on v): 1, 1, 3, 4, 4, 3 at 9 to 14 nodes, as known. They are of three kinds (`exc.cpp`): paths (5 of 16); v with spares, and two unequal stars on a dot beside it (8); three thin trees of largest degree 3.
  From 10 nodes on, taking a *spare* repairs the second kind at once (once it takes two). On four of the paths and on the 9-node tree no set of leaves of any size leaves a PD line, so for leaf removal the bound asked for does not exist.
* *Gluing.* 29, 62, 142, 328, 756, 1,690 pairs at 9 to 14 nodes (35 % at 14) have no PD line that splits at a node other than v. The class is large and mixed; no direct construction was found for it.

## 4. Why the step up is hard, measured

**One line is enough to think about** (argued). Suppose H is a property of lines, and every T has a smaller T' such that *every* H line of T' leads by a move to an H line of T. Start from the star and keep one line for each T, made from the line kept for T'. So an induction that works line by line gives a **coherent system**:
one line per pair, each made from another chosen one. Conversely such a system is an H. ∎

*Do they exist?* `coh.py` (exact solver, PD lines). Fewest bases needed besides the star:

| moves | to 10 | to 11 | to 12 | to 13 |
|---|---|---|---|---|
| leaf, pair, clean sets (paths as bases too) | 1 | 1 | 5 | 12 |
| leaf, pair, slides | | **0** | **0** | not run |

*Does a rule find one?* `greedy.cpp` keeps one line per tree by a stated preference. Share of pairs missed at 13 nodes, all moves but slides: random 4.2 %, has a throat 3.2, most leaves that come off alone 2.7, most sorted gaps 2.5, most ports 2.5, most ports that keep PD 2.4, largest true reach .8. None goes to 0.

*Why.* `chance.py` adds up, over all trees below T, the share of their PD lines that lead to T. The mean stays flat from 10 to 13 nodes: 2.4 to 2.3 for leaf and pair, about 6.5 with slides. The number of trees below T grows with size, and the share of lines that lead up falls just as fast.

**Dropping PD removes that brake.** Slides are graceful by themselves, so nothing has to be kept. `spread.cpp` starts at the star, keeps **one random line per pair**, and hands on every line one flip or exchange away; no search, no backtracking:

| nodes | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|
| pairs missed, two or three runs | 10 to 15 | 8 to 13 | 17 | 28, 40 | 64, 77 | 81, 97 | 97, 117 |
| share | 1.5 % | .6 % | .35 % | .3 % | .2 % | .12 % | .05 % |

With ten lines per pair none is missed at 16, and 3 of 77,123 at 17. The misses are paths and very symmetric trees. So "graceful with v on 0" spreads outward from the star almost by itself, and better as trees grow.

## 5. What this leaves

* **The question is now a packing question.** Split 1..N into cycles of length at most 5, choose + or − for each, and get the given tree. Each cycle is a small gadget that does not disturb the others.
* **What is not there.** A rule that chooses the cycles from T. Since a C5 line exists for T exactly when T can be reached from the star by such cycles, the step up is C5 itself, not a smaller claim. The gain is that the step down is free, for every size.
* **Where to push.** (a) Explicit C5 lines for paths with v next to the end, the family that killed 4, and then for three-legged spiders. (b) C4 for largest degree at least 3: try to kill it with long brooms, exactly, past 22 nodes. (c) Which cycle can always be put in last: the analogue of "which leaf comes off".
  (d) Referee §1.

## 6. Commands

```sh
cd src/pdstep; mkdir -p out; pip install networkx ortools
for p in enum chain cyc c4; do g++ -O3 -march=native -w -pthread -o out/$p $p.cpp; done; for p in dump feat greedy spread cspread exc; do g++ -O3 -march=native -w -o out/$p $p.cpp; done
for n in $(seq 4 15); do out/enum $n; done                                       # PD lines; 15 takes 1 min
for n in $(seq 5 15); do out/cyc $n; done; for n in 9 10 11 12; do out/cyc $n a; done; out/cyc 16      # §2; 16 takes some 15 min
for n in 12 14 16 17 18; do python3 allpairs.py $n > out/all$n; done
EXACT=1 out/c4 3 100 < out/all12; out/c4 4 8 < out/all18 > out/f18; python3 c4chk.py 4 < out/f18          # same for 14, 16, 17
python3 - <<'P'
leg=lambda k:'('*k+')'*k
open('out/p2','w').write(''.join('(()'+leg(n-2)+')\n' for n in range(8,31))); open('out/broom','w').write(''.join('(()()'+leg(L)+')\n' for L in range(6,30)))
P
EXACT=1 out/c4 4 12 < out/p2; ./thincount.sh
python3 fam.py rnd 24 60 3 1 | out/c4 4 4; python3 fam.py cubic 10 60 1 | out/c4 4 4; python3 fam.py comb 8 2 | out/c4 4 6; python3 fam.py rnd 40 12 4 11 | out/c4 5 7   # §2, large trees; other rows alike
python3 - <<'P'
leg=lambda k:'('*k+')'*k
a=''.join(map(leg,(3,4,5,6))); open('out/two','w').write('(()()'+a+leg(10)+')\n('+a+'('*10+'()()'+')'*10+')\n')
P
out/c4 4 20 < out/two > out/ftwo; python3 c4chk.py 4 < out/ftwo      # the two 31-node trees
python3 ../mine/universal.py 40 | cut -f3 | python3 ../thin/maxroot.py | cut -f1 | sort -u | out/c4 4 6
out/chain 15 svpA2; out/chain 15 svpc2A; out/chain 15 svpctuwdD2A; out/chain 13 xy; out/chain 15 svptuwxy      # §3 (letters explained in chain.cpp)
./abl.sh 13 r rf re; for n in 9 10 11 12 13 14; do out/exc $n; done
out/dump 13; out/feat 13; for F in r t o g p q H; do out/greedy 13 svpctuwdD $F 5; done; python3 reach.py 13 svpc      # §4; dump WITHOUT xy first
for N in 11 12 13; do python3 coh.py $N svpc 800; done
out/dump 13 xy; python3 chance.py 13 svp; python3 chance.py 13 svptuwxy; for N in 11 12; do python3 coh.py $N svptuwxy2 50; done
for n in 12 13 14 15 16 17 18; do out/spread $n 1; out/spread $n 2; done; out/spread 16 1 10; out/spread 17 1 10; out/cspread 13 1 200 3
```

Runs with a clock (`c4` with a limit, §2 large trees) vary a little.
