# The endgame: builds die in the middle, and the search only notices at the end

**What was found.**

1. **Failed dives are dead long before the end.** Walk back along the deepest failed dive and decide every line on it
   exactly (exhaustive search from that line, 3·10^6 nodes each). Class N (T2 + near-miss) on 50-dot trees, 26 dives:
   where the walk finds a live ancestor, the build died with **17 to 48 dots still missing** (median 24); where the
   node cap stops it first, lines with 18 to 48 missing are already certified dead (median 35). One 6-dot line of a
   50-dot random tree is dead in classes N and T2-only and live in classes B and A (re-checked in a fresh process with
   both move generators); one 50-dot spider dive began on a start edge that is itself dead in N; another died on its
   first move. Class A on 100-dot random trees, 18 dives: first live ancestor at 22 to 52 missing (median 36). The
   searches stop 1 dot short at 50 (median) and 4 at 100; that is where they *notice*, not where they *die*.
   **Observation** (sampled dives, §2).
2. **Usable: re-dive from the middle.** A search that keeps its best dive and re-dives from a uniformly random cut
   point of it (`--method jump`) builds **58 of 60** benchmark trees at 50 dots in class N, against 53 of 60 for the
   bigbuild default on the same trees and caps (random 20/20, spiders 10/10, lobsters 10/10). At 100 dots it does not
   help: N 19/60 (bigbuild 17), A 39/60 (bigbuild 43; random trees 8/20 against 13/20). **Observation** (§4).
3. **There is no early deadness certificate of the counting kind.** The only valid certificate found beyond "no move
   now" is static: the line is not the restriction of any graceful line of T. On all trees n = 12 (class N, every
   reachable line decided) it explains 100, 53, 34, 18, 14 % of the dead lines with r = 1..5 dots missing; on the
   dead lines a 50-dot search actually meets, 100, 87, 78, 55, 22, 9 % for r = 1..6, and sampled lines with r = 8..11
   were extendable whenever the test decided. Used as a pruning rule it costs more than it cuts (37/60 against 53/60).
   Hall-type counts (more portless waiting parents than sorted gaps, and five variants) are each **killed** by live
   lines at n = 12 (§3).
4. **Why counting fails: the sorted-gap evolution rule.** A T2 insert at a sorted gap with count k0 creates exactly two
   sorted gaps (the two sides of the new dot, both ports of the same parent) and keeps an old sorted gap of count k
   iff k < k0 and the new bracket misses it, or k > k0 and the new bracket covers it, or k = k0. Sorted gaps are never
   created anywhere else, but a gap's target dot moves as dots go in between, so one gap serves several parents in
   turn. Argument written, not refereed (§3.2); 0 mismatches on 78,849,023 single inserts (every insert from every
   line reachable in class N, all trees on 12 dots).
5. **Failure reasons.** On stuck lines the nearest sorted gap of a waiting parent is one dot short in 47 % of cases
   at r = 1 (50 dots; 77 % on n ≤ 11), off by two or more in 38 to 61 %. The near-miss move never fails for want of a
   repair gap: the gap beside the first leaf always has the B1 shadow (two-line argument, §3.3); it fails because no
   parent is one dot short (33 to 53 %) or no waiting dot sits at distance D + 2 (47 to 67 %).
6. **Reserve invariants.** "Keep an end dot with a missing child on every line before the last" is the cleanest
   reserve the data suggest (lines without it are live about half as often, §3.4). As a chain rule it holds for every
   tree n ≤ 13 in class N, **Fails** at n = 14 (one tree, §5), and holds for every tree n ≤ 15 in class B (7,741 of
   7,741 at 15); in the big search it is nearly free (N 54/60 at 50, B 59/60 at 50). In leaf-adding form it dies at
   once: "every vertex sits on an end slot of some graceful line" **Fails** at n = 6 (over all graceful lines, a
   non-0-rotatable tree), and the two-port version "for every w, v some buildable line has a slot for v after which w
   still has one" **Fails** at n = 7 for class N lines and at n = 9 over all graceful lines.

Nothing here is refereed. Every number comes from a script in this folder (§6); expectations were written before
each run in [`expected.md`](expected.md).

---

## 1. Setting and tools

Lines, brackets, sorted gaps, T2, near-miss N, classes T / N / B / A are as in
[`src/bigbuild/WRITEUP.md`](../bigbuild/WRITEUP.md) and [`src/bandfix/WRITEUP.md`](../bandfix/WRITEUP.md). A line L of
a subtree S of T with r = |T| − |S| dots missing is **live** (in a class) if some chain of moves of the class
completes it to T, **dead** otherwise. L is **extendable** if it is the restriction of some graceful line of T (the
missing dots inserted anywhere, no intermediate condition). Live implies extendable; at r = 1 dead equals
non-extendable, because every graceful single insert is a T2 insert. A dead line is **static** if it is not
extendable, **dynamic** otherwise.

`eg.cpp` is `src/bigbuild/bigbuild.cpp` plus the following (`rules.h` is bigbuild's with one more rule, `endport`):

| option | what it does |
|---|---|
| `--classify R` | every line reachable from every start edge, decided live/dead by memoised search without short cut; feature rows for lines with r ≤ R (`--rowsmin` limits rows, the rest go to `SUMMARY` counts) |
| `--dump FILE R` | during a normal search, write certified dead lines (fully explored, uncapped, unpinned restarts) and the lines of a found chain with r ≤ R |
| `--death NODES` | after an undecided search, walk back along the deepest unpinned dive and decide each line with a NODES cap; with `CHILDREN=1` also decide every child of the first live ancestor |
| `--from a,b,c,...` | exhaustive search from one given line (vertex ids by slot), fresh memo |
| `--prune R` | prune lines with 2 ≤ r ≤ R that are not extendable |
| `--score 5 --ew/--hw/--gw W` | order score: bigbuild's, plus W·(end dot has a missing child), minus W per missing vertex that is not a hub leaf, plus W per sorted gap |
| `--method jump` | re-dive from a random cut of the best dive (§4) |
| `--reserve2` | the reserve tests of §5 (no automorphism reduction) |

The extendability test places the r missing dots by depth-first search over the shifts δ_0 ≤ … ≤ δ_{m−1} of the old
slots (old bracket (a, b) gets length b − a + δ_b − δ_a; any repeated length prunes), then matches the missing
vertices to the holes. At 50 dots it decides lines with r ≤ 5 in about 5 ms; above r = 11 it hits a 5·10^6-node cap.
Check: no live line was ever flagged non-extendable, and at r = 1 dead and non-extendable coincide (tables below).

## 2. Where builds die (death depth)

`death.sh SIZE FAMILY "INDICES" SEARCHCAP NODECAP CLASS` runs a short search (1 s at 50 dots, 3 s at 100), takes the
deepest dive of an unpinned restart, and decides each line on it from the end backwards. Expected (written before):
death between 15 and 30 missing at 50 dots. Result (`deathsum.py`):

| class, trees | walks | decided (first live ancestor found) | first live ancestor, dots missing | walks stopped by the cap: oldest line certified dead, dots missing | deepest line, dots short (median) |
|---|---|---|---|---|---|
| N, 50-dot random 20, lobster 10, spider 10 | 26 | 10 | 17 to 48, median 24 | 18 to 48, median 35 | 1 |
| A, 100-dot random 20 | 18 | 12 | 22 to 52, median 36 | 37 to 56, median 46 | 4 |

(Trees whose 1 s or 3 s search succeeded give no walk.) Worse than expected: at 50 dots many dives are certified dead
with fewer than half the dots placed. Examples (`out/death_50_*_N.txt`):

* 50-dot random tree 10 (`../bigbuild/bench/50_random.txt` line 11): the line `34 24 33 19 22 17` (6 dots, lengths
  1..5) is **dead in N** (121,408 nodes, exhaustive) and in T2-only, and **live in B and A** (34,290 and 4,327
  nodes): `./eg N --cap 600 --from 34,24,33,19,22,17 < tree`, same answer with `--generic`. Both end dots (34, 17)
  have all their neighbours placed, so no T2 insert can ever change the ends again.
* 50-dot spider 6: every line of the dive is dead, down to its start edge. Spider 7: the start edge is live and its
  first move is already dead.

Children of the first live ancestor (`CHILDREN=1`, 70 children over the decided N walks, 32 live, 38 dead) do not
separate by local features: some waiting parent left without a T2 slot after the move in 7 of 38 dead against 2 of 32 live; sorted-gap count up, same or
down and end port kept or not in similar proportions. The kill is not visible one move ahead, which is why bigbuild's
lookahead scores did not move the dives.

## 3. Dead lines near the end, and why no counting certificate

### 3.1 Static against dynamic

All trees on 12 dots, class N, every reachable line decided (`./exact.sh 12 5`):

| r | live | dead | dead, not extendable (static) | dead, extendable (dynamic) | live, not extendable |
|---|---|---|---|---|---|
| 1 | 8,033,829 | 3,084,318 | 3,084,318 | 0 | 0 |
| 2 | 2,787,010 | 1,612,563 | 859,825 (53 %) | 752,738 | 0 |
| 3 | 1,008,025 | 874,178 | 295,108 (34 %) | 579,070 | 0 |
| 4 | 457,014 | 388,241 | 70,542 (18 %) | 317,699 | 0 |
| 5 | 223,254 | 153,076 | 21,186 (14 %) | 131,890 | 0 |

Dead lines met by searches (`corpus.sh SIZE 1 CAP`: certified dead lines of unpinned restarts and the lines of found
chains, at most 200 per tree and r; class N, 60 benchmark trees per size; `agg.py`):

| dots | r = 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 50: dead lines (static share) | 1,889 (100 %) | 4,273 (87 %) | 5,740 (78 %) | 7,052 (55 %) | 7,143 (22 %) | 7,262 (9 %) |
| 30: dead lines (static share) | 1,424 (100 %) | 2,769 (73 %) | 3,977 (53 %) | 4,644 (31 %) | 4,931 (20 %) | 5,029 (19 %) |

Lines sampled from a 50-dot search (`./eg N --cap 20 --sampleext 30 --excap 5000000` on the first random tree):
r = 5, 8, 9, 10, 11: 1, 2, 3, 1, 1 extendable, 0 not, the rest capped; every check above r = 11 hit the cap. So the
static certificate fires only in the last few dots, while §2 says the dives died 20 or more dots earlier.

**Pruning** (`--prune 4`: drop non-extendable lines with r ≤ 4): 37/60 at 50 dots against 53/60 (§4); each test
costs about as much as the search below the line it might cut.

### 3.2 The sorted-gap evolution rule, and why Hall-type counts fail

**Rule.** Let g0 be a sorted gap of a graceful line on m dots, with count k0 (shadow = the k0 longest brackets), and
put a leaf at g0 on the dot at distance m − k0 (a T2 insert). In the new line:

* the two gaps beside the new dot are sorted: the one on the parent's side with count k0 + 1, the other with count
  k0, and both are ports of the same parent;
* an old sorted gap g ≠ g0 with count k stays sorted iff k < k0 and the new bracket does not pass over g (count k),
  or k > k0 and the new bracket passes over g (count k + 1), or k = k0 (count k0 or k0 + 1 as it is covered or not);
* no other gap is sorted.

*Argument* (written here, not refereed). The insert grows exactly the k0 longest brackets (they are the ones over
g0), to lengths m − k0 + 1..m, adds the new bracket of length m − k0, and leaves the rest. Take an old gap with old
shadow S and new shadow S′ = (S with its top-k0 members grown) ∪ ({new} if the new bracket covers the gap). Suppose
S′ is a top set {m − t + 1, …, m}. If t ≤ k0, S′ uses only grown lengths, so the new bracket does not cover the gap
and S is the top t: sorted. If t > k0, S′ contains m − k0, so the new bracket covers the gap, S contains all of the
top k0, and the remaining lengths m − t + 1..m − k0 − 1 are old ones: S is the top t − 1: sorted. (For k0 = 0 the new
bracket is the new longest; a nonempty top set must contain it, so the same reading applies.) So only old sorted gaps
can be sorted afterwards, and reading the two cases forwards gives the survival conditions. The two new gaps are
covered by the grown top k0, and the one between the new dot and its parent also by the new bracket; the distances
to the parent are m − k0 + 1 and m − k0, which are what counts k0 and k0 + 1 require on m + 1 dots. ∎

Check (`./sgcheck.sh 12`): every single insert from every line reachable in class N, all trees on 12 dots: 78,849,023
inserts, predicted and actual sorted-gap sets (with counts) agree, 0 mismatches (974,440 inserts at 10 dots likewise).

**Consequence for counting.** Sorted gaps are a resource made only at the point of insertion, so it is tempting to
count demands (waiting parents without a port) against supply (sorted gaps). But a surviving gap's *target* changes:
its required distance grows by one (k < k0) or stays (k > k0), while its actual distance to a dot grows by one only if
the new dot lies between. So a gap that serves no waiting parent now can serve one after a few inserts elsewhere.
Tournament on the exact n = 12 rows, r = 3..5 (`python3 cert.py out/exact_12.rows`; a certificate is killed by one
live line it flags):

| candidate certificate of deadness | result |
|---|---|
| no move now (stuck) | valid; flags 23 % of dead lines at r = 3, 16 % at 4, 11 % at 5 |
| more waiting parents without a port than inner sorted gaps | **killed** (1,105 live lines) |
| more children of portless parents than inner sorted gaps | **killed** (4,367) |
| more children of portless parents than all sorted gaps | **killed** (4) |
| no end port, at least 2 portless parents, no N move | **killed** (3,293) |
| at least 2 portless parents, no N move, one T2 move | **killed** (1,895) |
| more missing leaves than distinct sorted-gap counts k | **killed** (21,948) |

So the answer to "is there a Hall-type deficiency that certifies deadness early" is no, for every form tried.

### 3.3 Failure reasons on stuck lines

For a stuck line (no T2 insert, no N move) and each waiting parent: the offset of the nearest sorted gap (actual
distance − distance T2 needs); for the line: the stage where N fails (`reasons.py`). Every line examined has inner
sorted gaps, so "only the end gaps are sorted" never occurs.

| why no single insert (per waiting parent) | n ≤ 11 exact, r = 1 | r = 2 | 50 dots, r = 1 | r = 2 | r = 3 | r ≥ 4 |
|---|---|---|---|---|---|---|
| nearest sorted gap one dot short | 77 % | 49 % | 47 % | 32 % | 22 % | 23 % |
| nearest sorted gap one dot too far | 7 % | 25 % | 14 % | 17 % | 17 % | 18 % |
| every sorted gap off by 2 or more | 16 % | 26 % | 38 % | 51 % | 61 % | 60 % |

| where N fails (per line, r ≥ 2) | n = 11 exact, r = 2 | 50 dots, r = 2 | r = 3 | r ≥ 4 |
|---|---|---|---|---|
| no waiting parent one dot short of a sorted gap (B4) | 22 % | 46 % | 53 % | 33 % |
| one-short leaf possible, no repair gap with the B1 shadow | 0 | 0 | 0 | 0 |
| repair gap exists, no waiting dot at distance D + 2 | 78 % | 54 % | 47 % | 67 % |

(n = 11: `./eg N --classify 2 --noext < out/trees11.txt`, 361,061 stuck dead lines at r = 1 and 83,675 at r = 2;
50 dots: the corpus of §3.1.) The empty middle row is forced: after the first leaf of N (one short, distance
D = m − 1 − k0, at a sorted gap of count k0), the gap between the new dot and its parent is covered by the grown top
k0 (lengths D + 2..m) and by the new bracket (length D), which is exactly B1's shadow. So N fails at B4 or for want
of a second parent; never for want of a gap.

### 3.4 Predictors (not certificates)

Exact n = 12 (`python3 cond.py out/exact_12.rows "kidsEnd>0" "min(W-Wok,3)"`): P(live) by whether an end dot has a
missing child (an *end port*, which takes leaves at the far end for ever) and the number of waiting parents without a
T2 slot:

| r | end port | 0 portless | 1 | 2 | 3+ |
|---|---|---|---|---|---|
| 3 | no | 0.59 | 0.21 | 0.17 | 0.11 |
| 3 | yes | 0.93 | 0.46 | 0.33 | – |
| 4 | no | 0.59 | 0.28 | 0.22 | 0.18 |
| 4 | yes | 0.88 | 0.50 | 0.42 | 0.26 |
| 5 | no | 0.61 | 0.32 | 0.30 | 0.21 |
| 5 | yes | 0.86 | 0.55 | 0.51 | 0.41 |

End port alone: P(live) 0.31 / 0.34 / 0.40 without, 0.73 / 0.67 / 0.69 with (r = 3, 4, 5). Lines whose missing
vertices are all hub leaves are live in 74 % of cases at r = 4, against 38 to 48 % when they are tips or deep vertices.
On the 50-dot corpus (r = 4, `featdist.py`) live lines carry more sorted gaps (30.4 against 26.0 dynamic-dead and 21.3
static-dead), more ports (1.47 against 0.61 and 0.33 waiting parents with a T2 slot) and an end port more often (26 %
against 4 % and 0 %). None of these orders the search better (§4).

## 4. Benchmarks

`hbench.sh NAME CLASS SIZES CAP "OPTIONS"` on the fixed bigbuild benchmark (`../bigbuild/bench/`, 60 trees per size),
4 trees at a time, seed 1; tables by `../bigbuild/summarize.py`. Bigbuild's numbers: N 53/60 at 50 and 17/60 at 100;
A 60/60 and 43/60. The default `eg` search is bigbuild's and reproduces 53/60.

| run | 50 dots, class N, 20 s | random | spider | lobster | T(a,b,L) |
|---|---|---|---|---|---|
| default (bigbuild) | **53/60** | 19/20 | 9/10 | 7/10 | 8/10 |
| + end-port bonus (`--score 5 --ew 5`) | 53/60 | 18/20 | 9/10 | 8/10 | 8/10 |
| hub leaves last (`--score 5 --hw 1`) | 49/60 | 16/20 | 8/10 | 7/10 | 8/10 |
| + sorted-gap bonus (`--score 5 --gw 1`) | 51/60 | 16/20 | 10/10 | 7/10 | 8/10 |
| extendability pruning r ≤ 4 (`--prune 4`) | 37/60 | 11/20 | 9/10 | 4/10 | 3/10 |
| **re-dive from a random cut (`--method jump`)** | **58/60** | 20/20 | 10/10 | 10/10 | 8/10 |
| rule `endport` | 54/60 | 19/20 | 8/10 | 9/10 | 8/10 |
| rule `endport`, jump | 56/60 | 20/20 | 8/10 | 10/10 | 8/10 |

Caterpillars are 10/10 in every row.

| run | 100 dots, 30 s | random | spider | lobster | T(a,b,L) | caterpillar |
|---|---|---|---|---|---|---|
| N, jump | 19/60 (bigbuild 17) | 0/20 | 0/10 | 0/10 | 9/10 | 10/10 |
| A, jump | 39/60 (bigbuild 43) | 8/20 | 3/10 | 8/10 | 10/10 | 10/10 |

Other sizes: rule `endport`, class N, 30 dots, 10 s: 58/60 (bigbuild plain N: 60/60); class B, 50 dots, 20 s: 59/60
(plain B: 60/60).

Expected before the runs: ordering heuristics within ±3 of 53 (right: 49 to 53), pruning within ±2 (wrong: −16),
jump 53 ± 4 (better than expected at 50; at 100 the expectation "N about 20 to 25, A about 45 to 50" was too high).

**The jump method.** Keep the current dive (the deepest line of the last small search and its path). Each step:
with probability 0.1 start fresh from a random start edge, otherwise cut the current dive at a uniformly random depth
and run a 200-node depth-first search from there (bigbuild's score order, shared dead-line memo); the new dive
replaces the current one if it reaches at least as many dots. Motivation is §2: the default search backtracks in the
last few levels, which are already dead; the cut moves the backtracking to where the dive actually died. Not tuned
(cut depth uniform, 200 nodes, no pin); at 100 dots with A the default restarts with the pin stay better on random
trees.

## 5. Reserve invariants as induction hypotheses

From §3.4 the cleanest reserve is the **end port**: an end dot of the line still has a missing child. An end dot
always has a T2 slot at the far end gap, the port lemma (`src/families2`) keeps it there, and with both end dots
saturated a T2 insert can never change the ends again (§2 example). Tests (`reserve.sh`, `rot.py`, `q2brute.py`;
`--reserve2` works on labelled lines without automorphism reduction):

| statement | result |
|---|---|
| E: for every tree T and vertex v, v sits on an end slot of some graceful line of T (the leaf-adding form of the end port: then any number of leaves go on v) | **Fails**, n = 6, over all graceful lines: tree 1-0 1-2 1-3 0-4 4-5, vertex 0 (`python3 rot.py 6`). This is non-0-rotatability (Chung–Hwang's notion; see the literature notes in `src/attack2/stems/LOG.md`). Failing trees at n = 7, 8, 9, 10 (buildable N lines): 1, 3, 4, 8 |
| P1: every vertex v has a T2 slot in some buildable line (one leaf on any vertex) | holds n ≤ 10 in classes N and A (`reserve.sh`); the chain form with a T2 last move is known to fail at 13 (`src/lastleaf`) |
| Q2: for every ordered pair w ≠ v, some buildable line has a T2 slot for v after which w has one (two ports that survive each other) | **Fails** n = 7 for class N lines (1-0 1-2 1-3 0-4 0-6 4-5, v = 6, w = 4 or 5; it holds there over all graceful lines, 4 of 52 lines); **Fails** n = 9 over all graceful lines (1-0 1-2 1-3 1-4 1-5 0-6 0-8 6-7, v = 8, w = 6: 0 of 768 lines, `q2brute.py`); class A holds n ≤ 8 |
| R: chain rule `endport` — every line of the chain before the last keeps an end dot with a missing child | class N: holds n ≤ 13 (every tree, 3 ≤ n ≤ 13; 1,301 of 1,301 at 13); **Fails** n = 14, exactly one tree: 1-0 1-2 0-8 2-3 3-4 3-6 4-5 6-7 8-9 9-10 9-12 10-11 12-13 (two degree-3 dots at distance 5, each with two legs of length 2; NONE after 613 nodes, same with `--generic`; plain N builds it). Class B: holds n ≤ 15 (7,741 of 7,741 at 15). Big search: N 54/60 at 50, 58/60 at 30; B 59/60 at 50. **Observation** (class B, n ≤ 15) |

Reading. The leaf-adding forms fail at once (E at 6, Q2 at 9), for reasons that have nothing to do with building:
graceful lines of small trees simply do not offer the reserve. The chain form R is the surviving statement: it does
not say which vertex the next leaf goes on, only that some end dot always still has work to do. With two-leaf moves of
the one-band kind it holds to 15; with only the near-miss it fails at 14 on the X-shaped tree, the same shape as the
tree X15 on which bandfix's "band at the bottom" normal forms fail (there the two dots are at distance 6). R is not an induction hypothesis by itself (it
talks about one chain, not about all extensions); what it does say is that a build never has to freeze its two ends
before the last move.

**Dead end recorded.** The hope behind this unit was a cheap test that certifies deadness a few dots before the end
and so turns the endgame stall into an early backtrack. It does not exist in counting form (§3.2), the static form
comes too late and costs too much (§3.1), and the real deaths are 20 to 40 dots earlier than any of it (§2).

## 6. How to run

```sh
cd src/endgame
g++ -O2 -o eg eg.cpp
./exact.sh 12 5                                    # §3.1 exact table (about 4 min, 640 MB of rows in out/)
python3 cert.py out/exact_12.rows                  # §3.2 tournament
python3 cond.py out/exact_12.rows "kidsEnd>0" "min(W-Wok,3)"   # §3.4
python3 featdist.py out/exact_12.rows 3            # feature means by live / dynamic / static
./sgcheck.sh 12                                    # §3.2 rule check
./eg N --classify 2 --noext < out/trees11.txt > out/c11.rows; python3 reasons.py out/c11.rows   # §3.3 (after exact.sh 11 or gentrees)
./corpus.sh 50 1 30; ./corpus.sh 30 1 10           # §3.1 search corpus (about 10 min); then agg.py / reasons.py / featdist.py on out/corpus_*.dump
./death.sh 50 random "0 1 ... 19" 1 3000000 N      # §2 (also lobster, spider); ./death.sh 100 random "0 ... 19" 3 3000000 A
python3 deathsum.py out/death_50_*_N.txt; python3 deathsum.py out/death_100_random_A.txt
./hbench.sh N50_jump N 50 20 "--method jump"       # §4 (one line per run; see the table for the options)
python3 ../bigbuild/summarize.py out/h_*.res
./reserve.sh N 6 7 8 9 10; ./reserve.sh A 6 7 8 9 10; python3 rot.py 6 out/trees6.txt   # §5
python3 q2brute.py "1-0 1-2 1-3 1-4 1-5 0-6 0-8 6-7" 6 8
./eg N --exhaust --rule endport --cap 300 < out/trees14.txt    # §5 R (trees files from ../gentrees.py, format a-b)
```

Files: `eg.cpp`, `rules.h`, `agg.py`, `featdist.py`, `cond.py`, `cert.py`, `reasons.py`, `deathsum.py`, `rot.py`,
`q2brute.py`, `exact.sh`, `corpus.sh`, `death.sh`, `hbench.sh`, `reserve.sh`, `sgcheck.sh`, `expected.md`. Raw output
goes to `out/` (not committed).
