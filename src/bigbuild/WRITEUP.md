# Building big trees: a chain-search tool for T2 plus two-leaf moves

**What was achieved.** `bigbuild` finds build chains (single sorted-gap inserts T2, plus one chosen class of two-leaf
moves) for trees of 50 to 100 dots in seconds, and every chain it reported in these runs (586 on the benchmark, 119 in
the rule runs) passes `src/peelreplay/replay.py`. On the fixed benchmark (60 trees per size: 20 random, 10 each of
caterpillars, spiders, lobsters, T(a,b,L); caps 10 / 20 / 30 / 30 s at 30 / 50 / 100 / 200 dots, one core per tree):

| move class | 30 dots | 50 dots | 100 dots | 200 dots | largest size built reliably |
|---|---|---|---|---|---|
| T2 + near-miss N | 60/60 | 53/60 | 17/60 | 16/60 | **50** (random 19/20; the 7 misses stop 1 or 2 dots short) |
| T2 + one-band two-leaf (B) | 60/60 | 60/60 | 29/60 | 13/60 | **50** |
| T2 + any two-leaf move (A, T4) | 60/60 | 60/60 | 43/60 | 19/60 | **50**; 100 for most trees (random 13/20) |
| T2 only | 42/60 | 20/60 | 15/60 | 19/60 | none (only caterpillars and T(a,b,L) at 100 and 200) |

At 200 dots no class builds a random tree, spider or lobster; the 200-dot successes are caterpillars and T(a,b,L)
in every class. For comparison, the capped depth-first search of `src/pairrule` built 1 of 20 random 50-dot trees
with N and 0 of 10 at 100; here N builds 19 of 20 random 50-dot trees (median 2.3 s), A builds 13 of 20 random
100-dot trees (the main session's two-leaf run, FINDINGS row 39, reported 16 of 20 at 100 with a different setup).
What made the difference, each measured in §3: (1) N moves generated directly from the exact rules B4 and B1 of
`src/bandfix`, about five times faster than trial inserts; (2) very short randomised restarts (1,000 nodes, Luby
schedule, random start edge, a shared memo of dead lines) instead of one long search (N at 50: 19/20 against 9/20);
(3) on every other restart a vertex with many leaf children is pinned to slot 0 (no inserts at the left end), so its
leaves stay insertable at the right end at any time (N at 50: 19/20 against 17/20 unpinned and 14/20 always pinned;
for A at 100 the effect is within run-to-run noise, see §3). The wall is the endgame: at 50 dots the undecided N
searches stop 1 or 2 dots short, at 100 they stop 6.6 dots short on average. A chain found is checked; a
miss is not evidence. All results here are **Observation** (sampled trees, sizes as stated); UNDECIDED means the time
cap ran out and says nothing about whether a chain exists.

Everything is in `src/bigbuild/`; how to run it is §6. Nothing here is refereed.

## 1. The tool

`./bigbuild CLASS [options] < trees`, one tree per line, in the `gen.py` / pairrule format (`a-b a-b ...`) or the
replay format (`TREE tag n root a b a b ...`). Output, one line per tree:
`tree TAG n N result FOUND|UNDECIDED|NONE time T method M two K nodes X maxdots D`
(K = two-leaf moves on the chain found; D = most dots any search line reached). `--chain FILE` appends every found
chain in replay format; every chain is also re-checked internally (graceful at every step, each new vertex a leaf on
an old vertex, each move in the class, the rule satisfied) before it is reported.

| option | meaning |
|---|---|
| `T`, `N`, `B`, `A` | T2 only; T2 + near-miss N (`src/bandfix` "wnim", `src/pairrule/core.h`); T2 + any two-leaf move whose intermediate line is a one-band line in some order (B1–B5); T2 + any legal two-leaf move (README §24, T4) |
| `--cap SEC`, `--seed S` | time cap per tree (default 10 s); random seed (default 1) |
| `--rule SPEC` | restriction hook (`rules.h`): `maxtwo=K`, `mindist=d`, `diam`, `lastleaf=x`, `diffpar`, comma-separated |
| `--exhaust` | depth-first search over every start edge with no node cap: answers NONE when it finishes without a chain |
| `--method` | `dfs` (default), `beam`, `nmcs`, `back` (§3) |
| `--dfscap`, `--pin`, `--nopinmix`, `--score`, `--weights`, `--level`, `--beam`, `--reserve` | search knobs measured in §3 |

**Moves.** Single inserts are read off the line by the T2 rule in O(m): a gap is sorted iff it lies in the
intersection of the k longest brackets, k its cover count; the parent sits at distance m − k. N moves are generated
directly: a sorted gap with D = m − 1 − k, leaf at distance D, then on that line every gap whose shadow is all
brackets of length at least D + 2 plus exactly one D-bracket, leaf at distance D + 2 (B4 then B1). Classes B and A use
one O(m²) sweep over gap pairs that keeps the multiset of stretched lengths (a pair is legal iff the old brackets stay
distinct; the two missing lengths are then the new ones), followed for B by an O(m) test of the intermediate line.
Children of a vertex that are isomorphic as rooted subtrees are tried once (automorphism reduction), except vertices
a rule names (`lastleaf`).

**Restriction hooks.** A rule is a predicate on one move, given forwards (smaller line to bigger line, with the new
vertices, their parents, the classification of a two-leaf move, the number of two-leaf moves so far and the bigger
line's positions), plus a predicate on the start edge. Register a new one in `makeRule()` in `rules.h`; it then works
unchanged with every method, forwards and backwards. A rule that counts (`maxtwo`) makes the count part of the memo key.

**Checks** (`selftest.sh`): the direct N generator gives the same moves as the generic sweep filtered to N on every
state visited (500,000 states on ten 40-dot trees, 0 mismatches); the backward (peel) generator re-finds every step of every found chain (27 chains of 20-dot trees in classes T, N, A, 0 steps missed); and on 20
random and spider trees of 20 dots the NONE / FOUND answers of `--exhaust` for class T agree with
`src/pairrule/bigsearch` run over every start edge (15 FOUND / FOUND, 5 NONE / NONE, no disagreement). `maxtwo=1` on S(4,4,6) gives NONE and `maxtwo=2` FOUND,
as in pairrule item 6a.

## 2. Benchmark

Sets: `benchgen.sh` (committed; `gen.py` copied from `src/pairrule`, seed = 10·size + family index): 20 random
(uniform labelled) trees, 10 caterpillars, 10 spiders with 3 to 6 legs, 10 lobsters, 10 T(a,b,L) at each of 30, 50,
100, 200 dots. Each cell: found / tried (median seconds over the found trees, median number of two-leaf moves on
the chains found). No NONE answers occur: the default search never finishes a search space. The second table
gives, for the undecided trees, how many dots short of the whole tree the best line of the search stopped.

Expected before the run (`expected.md`): T at 30 about 40% on random trees, 100% caterpillars, 50 about 10%;
N 100% at 30, ~85% at 50, ~10% at 100; B ~100% at 30 and 50, ~50% at 100, ~10% at 200; A 100% at 30 and 50,
~95% at 100, ~25% at 200.

| dots | family | N | B | A | T |
|---|---|---|---|---|---|
| 30 | random | 20/20 (0.0 s two 4) | 20/20 (0.0 s two 6) | 20/20 (0.0 s two 9) | 14/20 (0.1 s) |
| 30 | caterpillar | 10/10 (0.0 s two 2) | 10/10 (0.0 s two 6) | 10/10 (0.0 s two 9) | 10/10 (0.0 s) |
| 30 | spider | 10/10 (0.0 s two 3) | 10/10 (0.0 s two 4) | 10/10 (0.0 s two 7) | 3/10 (0.0 s) |
| 30 | lobster | 10/10 (0.1 s two 4) | 10/10 (0.0 s two 4) | 10/10 (0.0 s two 10) | 6/10 (0.2 s) |
| 30 | tab | 10/10 (0.0 s two 4) | 10/10 (0.0 s two 2) | 10/10 (0.0 s two 8) | 9/10 (0.0 s) |
| 30 | **all** | **60/60** | **60/60** | **60/60** | **42/60** |
| 50 | random | 19/20 (2.3 s two 10) | 20/20 (0.2 s two 12) | 20/20 (0.1 s two 16) | 0/20 (– s) |
| 50 | caterpillar | 10/10 (0.0 s two 0) | 10/10 (0.1 s two 2) | 10/10 (0.0 s two 14) | 10/10 (0.0 s) |
| 50 | spider | 9/10 (0.0 s two 7) | 10/10 (0.1 s two 7) | 10/10 (0.1 s two 10) | 2/10 (0.0 s) |
| 50 | lobster | 7/10 (5.2 s two 7) | 10/10 (0.2 s two 10) | 10/10 (0.0 s two 18) | 0/10 (– s) |
| 50 | tab | 8/10 (0.2 s two 1) | 10/10 (0.1 s two 2) | 10/10 (0.2 s two 14) | 8/10 (0.1 s) |
| 50 | **all** | **53/60** | **60/60** | **60/60** | **20/60** |
| 100 | random | 0/20 (– s) | 3/20 (7.7 s two 30) | 13/20 (13.5 s two 37) | 0/20 (– s) |
| 100 | caterpillar | 10/10 (0.0 s two 0) | 10/10 (0.2 s two 11) | 10/10 (0.2 s two 40) | 10/10 (0.0 s) |
| 100 | spider | 0/10 (– s) | 3/10 (0.5 s two 15) | 3/10 (0.5 s two 29) | 0/10 (– s) |
| 100 | lobster | 0/10 (– s) | 4/10 (17.3 s two 19) | 7/10 (18.1 s two 35) | 0/10 (– s) |
| 100 | tab | 7/10 (0.4 s two 1) | 9/10 (0.9 s two 2) | 10/10 (0.1 s two 36) | 5/10 (0.0 s) |
| 100 | **all** | **17/60** | **29/60** | **43/60** | **15/60** |
| 200 | random | 0/20 (– s) | 0/20 (– s) | 0/20 (– s) | 0/20 (– s) |
| 200 | caterpillar | 7/10 (0.2 s two 1) | 5/10 (1.0 s two 1) | 10/10 (3.3 s two 54) | 10/10 (0.1 s) |
| 200 | spider | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) |
| 200 | lobster | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) |
| 200 | tab | 9/10 (0.0 s two 0) | 8/10 (0.6 s two 0) | 9/10 (1.0 s two 78) | 9/10 (0.0 s) |
| 200 | **all** | **16/60** | **13/60** | **19/60** | **19/60** |

| dots | N | B | A | T |
|---|---|---|---|---|
| 30 | none undecided | none undecided | none undecided | 18 undecided, 2.1 short (max 5) |
| 50 | 7 undecided, 1.1 short (max 2) | none undecided | none undecided | 40 undecided, 4.4 short (max 11) |
| 100 | 43 undecided, 6.6 short (max 13) | 31 undecided, 3.0 short (max 9) | 17 undecided, 2.8 short (max 10) | 45 undecided, 16.5 short (max 35) |
| 200 | 44 undecided, 44.5 short (max 90) | 47 undecided, 38.7 short (max 91) | 41 undecided, 29.0 short (max 79) | 41 undecided, 70.7 short (max 124) |

Reading.

* The expected numbers were right for N and B at 30 to 50 and too optimistic for A at 100 (95% expected, 72% found)
  and at 200 (25% expected; 32% found, but only caterpillars and T(a,b,L)). T2 alone did better than expected at 30
  on random trees (14/20) and worse at 50 (0/20).
* Families: caterpillars and T(a,b,L) are easy for every class (T2 builds caterpillars by end inserts; README §24,
  T6). Spiders are the hard family at 100 for every class (3/10 at best), lobsters next. Random trees separate the
  classes: at 100, N 0/20, B 3/20, A 13/20.
* Number of two-leaf moves on the chains found grows with size: N uses a median of 10 near-miss moves on random
  50-dot trees (pairrule found at most 2 needed up to 16 dots and at least 3 for one 29-dot spider; these chains are
  not minimal, so 10 is an upper figure for what is needed). A uses about one two-leaf move per three dots.

## 3. What each idea buys (and what did not work)

Same trees, same caps, final binary (`methods.sh`): class N on the 20 random 50-dot trees (20 s each), class A on the 20
random 100-dot trees (30 s each). "Dots reached" = mean over trees of the most dots any line of the search reached.

| class, trees | setting | found | mean dots reached |
|---|---|---|---|
| N, 50 random, 20 s | default (dfs, restarts of 1,000 nodes, pin on every other restart) | **19/20** | 50.0 |
| | no pin (`--pin 0`) | 17/20 | 49.9 |
| | pin on every restart (`--nopinmix`) | 14/20 | 49.6 |
| | restarts of 20,000 nodes, no pin | 17/20 | 49.8 |
| | one search of 10^6 nodes per start (pairrule-like), no pin | 9/20 | 49.2 |
| | nested Monte Carlo, level 1 (`--method nmcs`) | 13/20 | 49.6 |
| | beam, width 8 doubling (`--method beam`) | 7/20 | n/a |
| | one-step lookahead score over all class moves (`--score 2`) | 8/20 | 49.2 |
| | backwards from annealed lines (`--method back`) | 0/20 | n/a |
| A, 100 random, 30 s | default | 12/20 | 99.5 |
| | no pin | 18/20 | 99.8 |
| | pin on every restart | 15/20 | 99.7 |
| | beam | 1/20 | n/a |

The same default run on the same trees gave 13/20 in the §2 benchmark and 12/20 here, and the always-pinned
setting gave 15/20 in an earlier benchmark run (`out/A_pinned.res`, not shown): at 100 dots with A the three pin
settings are within noise of each other on random trees, while on the benchmark families the mixed setting was
better (lobsters 7/10 against 0/10, T(a,b,L) 10/10 against 2/10). The default stays mixed; `--pin 0` is worth a
try on random trees.

Ideas from the brief, one line each:

* **Work backwards from annealed lines** (`--method back`): annealing gives graceful lines of whole 100-dot trees in
  well under a second, and peeling is deterministic and cheap; but a random graceful line almost never peels back to
  one edge (`backstat.sh`: of 2,379 annealed lines of ten 20-dot random trees 6 peel to one edge and 67% admit
  no peel at all; of 1,573 lines of 30-dot trees none peels to one edge and 83% admit no peel). Kept as an option; **Fails** as a strategy.
* **Bidirectional / meet in the middle**: every line of a chain is the restriction of the final line, so meeting needs
  a forward line to equal a peeled one exactly; with the peel step itself this rare (above), not attempted.
* **Beam search** over line sizes with the line score, width doubling: clearly worse than restarts (table).
* **Score from the n ≤ 16 corpus**: not trained. Hand-weighted scores were tried instead (never-strand, sorted gaps,
  end dots with children, children of inner dots, one-step lookahead over all class moves): on four 100-dot random
  trees, class N, 10 s each, every weighting reached 89 to 91.5 dots on average and none built a tree. The ordering
  among good lines is not where the time goes; a learned score fitted to the same features is unlikely to change that.
* **Randomised restarts with a memo of dead lines**: the main gain (table: long single searches lose).
* **Choosing the build order to keep end gaps open**: the pin of item (3) above. A *reservoir* variant (hold back the
  leaves of one vertex and add them last at the far end) gave 0 of 8 random 50-dot trees with N, against 7 of 8
  without; holding leaves back removes exactly the flexible moves the search needs in the middle.
* **Exact rules instead of trial inserts**: T2 in O(m), N by B4/B1 (five-fold node rate: about 300,000 lines a second
  at 50 dots, against 60,000 with the generic sweep).
* **Bitset lines**: not needed; the line is a vector of at most 200 vertex ids and move generation dominates.
* **Nested Monte Carlo search** (`--method nmcs`, Cazenave 2009): level 1 below the restarts at 50 (13/20 against 19/20), 0 of 8 at 100 in the coarse scan.

## 4. The pairrule candidate rules at 50 and 100 dots

`rulebench.sh`: class N, each rule as a hook, same benchmark trees (random, spider, lobster, T(a,b,L); 50 trees per
size), caps 20 s at 50 and 30 s at 100. Plain class N on the same trees (§2): 43/50 at 50, 7/50 at 100 (all T(a,b,L)). The prescribed leaf for `lastleaf`
is drawn by `pickleaf.py` (one random leaf per tree, seeded). UNDECIDED
means the cap ran out; at 50 dots plain N itself leaves 7 of 60 undecided, at 100 it builds only T(a,b,L) and
caterpillars, so the 100-dot rows can kill nothing and confirm little.

| dots | family | rule_maxtwo | rule_mindist | rule_diam | rule_lastleaf |
|---|---|---|---|---|---|
| 50 | random | 1/20 (10.5 s two 1) | 14/20 (2.2 s two 9) | 2/20 (3.3 s two 6) | 13/20 (3.2 s two 11) |
| 50 | spider | 3/10 (0.0 s two 0) | 8/10 (0.0 s two 7) | 4/10 (0.0 s two 2) | 7/10 (0.1 s two 8) |
| 50 | lobster | 0/10 (– s) | 5/10 (1.4 s two 5) | 0/10 (– s) | 6/10 (0.9 s two 8) |
| 50 | tab | 8/10 (0.1 s two 1) | 8/10 (0.0 s two 1) | 8/10 (0.1 s two 1) | 8/10 (0.1 s two 0) |
| 50 | **all** | **12/50** | **35/50** | **14/50** | **34/50** |
| 100 | random | 0/20 (– s) | 0/20 (– s) | 0/20 (– s) | 0/20 (– s) |
| 100 | spider | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) |
| 100 | lobster | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) | 0/10 (– s) |
| 100 | tab | 5/10 (0.2 s two 1) | 6/10 (0.5 s two 1) | 6/10 (1.1 s two 1) | 7/10 (1.0 s two 1) |
| 100 | **all** | **5/50** | **6/50** | **6/50** | **7/50** |

| dots | rule_maxtwo | rule_mindist | rule_diam | rule_lastleaf |
|---|---|---|---|---|
| 50 | 38 undecided, 3.6 short (max 9) | 15 undecided, 1.3 short (max 3) | 36 undecided, 2.9 short (max 7) | 16 undecided, 1.4 short (max 3) |
| 100 | 45 undecided, 15.5 short (max 34) | 44 undecided, 8.2 short (max 15) | 44 undecided, 15.2 short (max 33) | 43 undecided, 7.1 short (max 12) |

Reading (rough rates; each is **Observation** on these samples, and a miss is UNDECIDED, not a counterexample):

* **N pairs at distance ≥ 5** (pairrule's surviving rule) and **last move adds a prescribed leaf** (pairrule item
  12a) cost little at 50 dots: 35/50 and 34/50 against 43/50 plain, and their undecided searches stop as close to the
  end as plain N's (1.3 and 1.4 dots short). Nothing here argues against either rule; they are the two that survive.
* **At most one N** (12/50) and **N pairs at the ends of a longest path** (14/50) lose most random trees and every
  lobster at 50, and their undecided searches stop further from the end (3.6 and 2.9 dots short). Both are already
  dead (pairrule: at most one N fails at 15, diametral pairs at 29); at 50 dots they look not just false but
  typically false. The at-most-one-N chains found are almost all T(a,b,L) and spiders with 0 or 1 N moves.
* At 100 dots every rule builds only T(a,b,L) (5 to 7 of 10), as plain N does; the 100-dot runs discriminate nothing.

## 5. Where the wall is

Every class fails the same way: the search gets almost all the way and cannot place the last few vertices. Typical (`SHOWSTUCK=1 ./bigbuild N ...` prints such lines)
stuck line (class N, random 100-dot tree, 96 dots placed): the four unplaced vertices are leaves whose parents sit on
inner dots (slots 18, 46, 73, 81), the two end dots have no unplaced children, and no sorted gap lies at the right
distance from any of the four parents. An end insert is always available for a child of the far end dot, which is
why pinning a leaf-rich vertex to an end helps; but holding its leaves back for the end (the reservoir) only moves
the same problem a few dots earlier. Score tuning does not change where the dives stop (89 to 91.5 dots of 100 for
every weighting tried). What would help, untested: a lookahead that reasons about the remaining unplaced vertices
as a whole (which distances their parents will need, against the sorted gaps the line can still offer), i.e. a
rule for the endgame rather than a better ordering of the middle.

Speed is not the wall at 50 to 100 (300,000 lines a second for N at 50, about 35,000 for A at 200); at 200 dots the
undecided searches end 29 to 45 dots short on average, so there both speed and endgame matter.

## 6. How to run

```sh
cd src/bigbuild
g++ -O2 -o bigbuild bigbuild.cpp
python3 gen.py random 50 5 1 | ./bigbuild N --cap 20 --chain chains.txt     # build; then:
python3 ../peelreplay/replay.py < chains.txt                                # independent replay
echo "0-1 1-2 ..." | ./bigbuild N --rule mindist=5,maxtwo=3 --cap 60       # a restricted class
echo "0-1 1-2 ..." | ./bigbuild N --exhaust --cap 600                      # NONE only from here (small trees)
./benchgen.sh                                     # the fixed benchmark sets in bench/
./bench.sh N; ./bench.sh B; ./bench.sh A; ./bench.sh T   # with CAP30=10 CAP50=20 CAP100=30 CAP200=30 (about 25 min each on 4 cores)
python3 summarize.py out/N.res out/B.res out/A.res out/T.res              # the §2 table
./methods.sh                                     # §3 table (about 20 min)
./rulebench.sh                                   # §4 (about 40 min); python3 summarize.py out/rule_maxtwo.res out/rule_mindist.res out/rule_diam.res out/rule_lastleaf.res
./backstat.sh; ./selftest.sh                     # §3 backward statistics; §1 checks
```

Files: `bigbuild.cpp` (search), `rules.h` (restriction hooks), `gen.py`, `benchgen.sh`, `bench/` (the benchmark trees),
`bench.sh`, `summarize.py`, `methods.sh`, `rulebench.sh`, `pickleaf.py`, `backstat.sh`, `selftest.sh`, `expected.md`. Raw results
go to `out/` (not committed).
