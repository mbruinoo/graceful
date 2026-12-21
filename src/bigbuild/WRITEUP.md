# Building big trees: a chain-search tool for T2 plus two-leaf moves

**What was achieved.** `bigbuild` finds build chains (single sorted-gap inserts T2, plus one chosen class of two-leaf
moves) for trees of 50 to 200 dots in seconds, and every chain it reports passes `src/peelreplay/replay.py`.
On the fixed benchmark (60 trees per size: random, caterpillars, spiders, lobsters, T(a,b,L); caps 10 / 20 / 30 / 30 s
at 30 / 50 / 100 / 200 dots, one core per tree):

| move class | 30 dots | 50 dots | 100 dots | 200 dots | largest size built reliably |
|---|---|---|---|---|---|
| T2 + near-miss N | @N30 | @N50 | @N100 | @N200 | **50** (random trees 19/20; failures stop 1 or 2 dots short) |
| T2 + one-band two-leaf (B) | @B30 | @B50 | @B100 | @B200 | **50** |
| T2 + any two-leaf move (A, T4) | @A30 | @A50 | @A100 | @A200 | **50**; about half at 100 |
| T2 only | @T30 | @T50 | @T100 | @T200 | none beyond caterpillars (T2 alone already fails at 12 dots) |

For comparison, the capped depth-first search of `src/pairrule` built 1 of 20 random 50-dot trees with N and 0 of 10
at 100. The new tool builds 19 of 20 random 50-dot trees with N (median 2.3 s). Three things made the difference, each
measured in §3: (1) the N moves are generated directly from the exact rules B4 and B1 of `src/bandfix`, about five
times faster than trial inserts; (2) very short randomised restarts (1,000 nodes, Luby schedule, random start edge,
shared memo of dead lines) instead of one long search; (3) on every other restart a vertex with many leaf children is
pinned to slot 0 (no inserts at the left end), so its leaves stay insertable at the right end at any time.
At 100 dots and beyond the wall is the endgame: the failed searches reach 93 dots on average at 100 (class N), and at
50 the N failures stop at 48 or 49. All results here are **Observation** (sampled trees, bounds as stated);
UNDECIDED means the time cap ran out and says nothing about whether a chain exists.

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
state visited (@CHECKN); the backward (peel) generator re-finds every step of every found chain (@SELF2); and on 20
random and spider trees of 20 dots the NONE / FOUND answers of `--exhaust` for class T agree with
`src/pairrule/bigsearch` run over every start edge (@SELF3). `maxtwo=1` on S(4,4,6) gives NONE and `maxtwo=2` FOUND,
as in pairrule item 6a.

## 2. Benchmark

Sets: `benchgen.sh` (committed; `gen.py` copied from `src/pairrule`, seed = 10·size + family index): 20 random
(uniform labelled) trees, 10 caterpillars, 10 spiders with 3 to 6 legs, 10 lobsters, 10 T(a,b,L) at each of 30, 50,
100, 200 dots. Each cell: found / tried (median seconds over the found trees, median number of two-leaf moves on
the chains found). No NONE answers occur: the default search never finishes a search space.

Expected before the run (`expected.md`): T at 30 about 40% on random trees, 100% caterpillars, 50 about 10%;
N 100% at 30, ~85% at 50, ~10% at 100; B ~100% at 30 and 50, ~50% at 100, ~10% at 200; A 100% at 30 and 50,
~95% at 100, ~25% at 200.

@TABLE

Reading.

@READING

## 3. What each idea buys (and what did not work)

Same trees, same caps, final binary (`methods.sh`): class N on the 20 random 50-dot trees (20 s each), class A on the 20
random 100-dot trees (30 s each). "Dots reached" = mean over trees of the most dots any line of the search reached.

@METHODS

Ideas from the brief, one line each:

* **Work backwards from annealed lines** (`--method back`): annealing gives graceful lines of whole 100-dot trees in
  well under a second, and peeling is deterministic and cheap; but a random graceful line almost never peels back to
  one edge. @BACK Kept as an option; **Fails** as a strategy.
* **Bidirectional / meet in the middle**: every line of a chain is the restriction of the final line, so meeting needs
  a forward line to equal a peeled one exactly; with the peel step itself this rare (above), not attempted.
* **Beam search** over line sizes with the line score, width doubling: no better than restarts (table).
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
* **Nested Monte Carlo search** (`--method nmcs`, Cazenave 2009): level 1 equals the restarts at 50, no gain at 100.

## 4. The pairrule candidate rules at 50 and 100 dots

`rulebench.sh`: class N, each rule as a hook, same benchmark trees (random, spider, lobster, T(a,b,L); 50 trees per
size), caps 20 s at 50 and 30 s at 100. The plain row is the class-N benchmark of §2 on the same trees. UNDECIDED
means the cap ran out; at 50 dots plain N itself leaves 7 of 60 undecided, at 100 it builds only T(a,b,L) and
caterpillars, so the 100-dot rows can kill nothing and confirm little.

@RULES

@RULEREADING

## 5. Where the wall is

@WALL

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
./rulebench.sh                                   # §4 (about 40 min); python3 summarize.py out/rule_*.res
./selftest.sh                                    # §1 checks
```

Files: `bigbuild.cpp` (search), `rules.h` (restriction hooks), `gen.py`, `benchgen.sh`, `bench/` (the benchmark trees),
`bench.sh`, `summarize.py`, `methods.sh`, `rulebench.sh`, `pickleaf.py`, `selftest.sh`, `expected.md`. Raw results
go to `out/` (not committed).
