# Thin trees: what makes them fail, and a hypothesis that does not

**What was found.**

1. **Thin trees fail only because the rest is asked to be *buildable*.** Along a bare path the number of class A lines stays flat or falls while the number of graceful lines grows by a steady factor per dot.
   Ask only that the rest be *graceful* and long bare paths become the easy case. S(3,5,23), 32 dots, has no class A line at all with its centre on the end; a graceful line with its centre on the end from which every tip comes off is found in
   under a second (§3).
2. **A one-sentence candidate, PD.** *Put any dot v of largest degree on the end: there is a graceful line from which every leaf, up to symmetry, comes off, alone or in a true pair, and leaves a graceful line.*
   **Observation**, all trees on 6 to 18 dots and every dot of largest degree (197,291 pairs at 18, every line checked by a separate program). At scale: 57 of 58 pairs from the notebook's killer trees, 210 of 210 trees built to hurt it, three-legged spiders to 100 dots; the rest of the large runs is undecided, nothing refuted (§4).
   PD implies the conjecture. "Largest" is sharp: with degree one less it **fails** at 6 dots.
3. **PD has the right shape for an induction.** A leaf y not on v leaves v with the largest degree, so the hypothesis applies to T − y with the same v on the end, and only a star has all its leaves on v. No step is proved (§5).
4. **Gluing lemma** (argued, all sizes, not refereed). A line with a throat beside w takes a whole graceful line rooted at w, and nothing that came off either part is lost. The gracefulness is **Classical** (Huang, Kotzig, Rosa 1982); the part about leaves is what is added (§2).
5. **Which dot to put on the end, class A.** Class A never recovers on thin trees by rooting well: "a centroid dot" **fails** at 32 dots, "any dot, one line serving every leaf" **fails** at 31 dots on S(4,7,19). But the end dot matters a great deal: on v + two spares + legs 5 and 15 (23 dots) only v and
   its spares have no line, all other 20 roots do (§1).
6. **A new move does not repair class A.** Two consecutive dots of a path at once moves the first two-spare, two-leg tree without a line from 23 to 26 dots, no further (§1).

7. **UL with a leaf on the end, rest only graceful, survives everything tried.** *Every tree has a leaf l and a graceful line with l on the end from which every other leaf comes off.* **Observation**, all trees on 5 to 15 dots (7,741 at 15); at scale a good leaf was found for every one of 132 trees,
   thin spiders at 100 dots included. The buildable version **fails** at 31 dots. No rule tried for *which* leaf holds; the best, a leaf on the leaf-bearing dot of largest degree, misses one tree, at 9 dots (§4b).

**Argued** (written here, not refereed): §2, and the short remarks marked so. **Only checked**: everything else. No literature search was made for PD or for the leaf part of the gluing lemma; no claim of novelty.
Related work in the notebook, found in parallel: the "form (c)" of [`src/bigpar`](../bigpar) (v with two spares, rest only graceful) is the statement Ug of §3, and [`src/f2`](../f2/WRITEUP.md) §8 has the first graceful-rest lines of the 22- and 23-dot trees and the hypothesis UL (some *leaf* on the end).
Expected results, written first and often wrong, are in [`expected.md`](expected.md); kills in [`kills.txt`](kills.txt).

Words: *comes off alone*: README §24, T1. *True pair*: two leaves, neither coming off alone, that leave a graceful line together (T4). *Spare*: a leaf on v. **P(T, v)**: some graceful line of T has v on slot 0 and every leaf class of (T, v), spares too, has a leaf that comes off, alone or in a true pair.
If v is itself a leaf it is not asked for (it is on the end). S(a,b,c) is the spider with legs of a, b, c edges.

---

## 1. Class A: which end dot, and how thin trees die

Exact counts. `ends.cpp` fixes both end dots (README §27) and prunes by the depth bound of `src/mine/PATHLAW.md`; it agrees with `fam32` on every root of every tree on 8, 10 and 11 dots, with and without pruning (`cmp.py`).

*A path with an inner dot on the end, legs a and b* (this is what S(a,b,c) becomes with the tip of leg c on the end, because an end leaf strips off). Number of class A lines for a = 1, 2, 3, …:

| dots | lines |
|---|---|
| 12 | 4 3 **0** 4 4 |
| 20 | 3 4 2 **0 0 0** 1 3 4 |
| 30 | 5 4 **0 0 0 0 0 0 0** 1 1 **0** 2 6 |

Lines survive when one leg is very short or the two are nearly equal; the zero zone between widens. That is the path law at work: with v held on the end only a throat feeds a path for ever, so of two long legs one must be braided with the other.
The smallest case with none is legs 3 and 8, 12 dots (`legtab.sh`).

| rule for the end dot (class A) | holds | killed by |
|---|---|---|
| any leaf | to 6 dots | 7 dots (the leaf strips off and leaves a dot that cannot carry 0) |
| the most evenly cutting edge as outer bracket | to 5 | 6 dots |
| a centroid dot | all trees on 5 to 14 dots, three-legged spiders at 20, 26, 29, 30 | S(3,5,23), S(3,6,22), S(3,7,21), S(4,6,21), S(4,11,16), 32 dots |
| some dot, one line serving every leaf | all trees to 12 dots, three-legged spiders at 24, 28 | S(4,7,19), 31 dots, all 31 roots exact |
| some dot, a line at all | all three-legged spiders at 32 dots, 97 of 102 at 36 (5 not run in time) | none known |

*Three long legs are not hopeless:* S(10,14,20), 45 dots, has 36,451 class A lines with one outer bracket. The rich brackets cut the tree into parts of comparable size.

*Two consecutive path dots at once* (`PM=1`): on v + two spares + legs (and stems) the mean number of lines still falls, 55, 37, 32, 24, 22, 20 at 16, 20, 22, 24, 26, 28 dots, and 1 of 131 trees at 26 dots and 3 of 155 at 28 have none.

## 2. The gluing lemma

```
   L, throat beside w              H, w on slot 0                  glued
   … o  o  w | o  o …              w  h1 h2 … hr            … o  o  w  h1 h2 … hr  o  o …
        every bracket of L                                  every bracket of L still passes over the block,
        passes over  |                                      so it is r longer; H keeps its own lengths 1..r
```

**Lemma.** Let L be a graceful line with a throat and w a dot beside it. Let H be a graceful line on r + 1 dots with w on slot 0, sharing only w with L. Put the other dots of H into the throat, in H's order going away from w. The result G is graceful. Let S be a set of
leaves of L other than w, or a set of leaves of H other than w. Then G − S is graceful iff (that part) − S is graceful. A leaf of L and a leaf of H never form a true pair in G.

1. Every bracket of L passes over the throat, so over the whole block of r new dots (if it ends at w, it comes in from the far side of the throat). Its length goes up by r. The brackets of H stay inside w and the block. So the lengths are 1..r from H, r+1.. from L, each once.
2. Take S from L. L − S still has a throat there and w is still beside it, so G − S is L − S glued with H: H's lengths are 1..r and those of L − S move up by r. They are 1, 2, 3, … without repeats iff those of L − S are.
3. Take S from H, s dots. H − S has w at its end, and L's brackets move up by r − s. Same argument.
4. Take y from L and z from H. H − z has brackets of length at most r − 1, those of L − y have length at least 1 + (r − 1) = r. So the two sets never mix, and G − y − z is graceful iff L − y and H − z both are. Then by 2 and 3 each comes off alone. So {y, z} is not a true pair. ∎

*Check.* `glue.py`: 45,000 random gluings, 249,798 leaves that come off alone, 29,859 true pairs inside a part, 0 across, 0 violations.

**Corollary.** If L has v on slot 0 and serves all its leaves without using w, and P(H, w) holds, then P(T, v) holds for the glued tree T. With H one edge this is the throat lemma of README §29.

* *How many trees split this way.* Among rooted trees with two spares (spares not asked for), all but 10 of 286, 17 of 719, 26 of 1,842, 37 of 4,766 at 11 to 14 dots split into smaller parts that are good (`split.py`; most often simply by taking all spares off v).
* *It does not shorten legs.* A line with a throat beside the tip of a bare leg exists iff one exists beside the leg's base: the tip is a leaf beside the throat, so its bracket is the length-1 bracket and comes off. So the idea "a long enough leg always has a throat" **fails**.
  A spider rooted at its centre does not split at a dot of a leg.

## 3. Rest graceful instead of buildable

*v with two spares and bare legs a + b on a stem or on v, all leaves asked for* (`ug.cpp`, every graceful line listed):

| dots | trees | mean graceful lines | mean P lines | fewest P lines |
|---|---|---|---|---|
| 10 | 11 | 60 | 14 | 7 |
| 12 | 19 | 348 | 25 | 11 |
| 14 | 29 | 2,378 | 75 | 23 |
| 16 | 41 | 19,435 | 234 | 53 |

The share of good lines falls, their number grows. In class A the mean falls (37, 29, 20, 18 at 12, 16, 20, 22 dots).

**Ug** (v with at least two spares; spares not asked for): **Observation**, all rooted trees on 6 to 18 dots with at least two spares (235,381 at 18), 1,204 star shapes to 22 dots, 320 trees with two big stars at 25 to 36 dots. This is `src/bigpar`'s form (c); they report it to 17.
With the spares asked for too it **fails** at 13 dots on `(()()((())(()()()()()())))` (5 graceful lines). With one spare it **fails** at 8 on `(()((())(()())))`.

## 4. PD

**PD.** *P(T, v) holds for every dot v of largest degree.*

How it was found: P fails for only 1, 1, 5, 6, 14, 16, 34, 44, 83 rooted trees at 6 to 14 dots (of 32,973 at 14), and in every one of them the root has degree below the largest (`maxdeg.py`). The closest are roots of degree one less, already at 6 dots: `((())(()()))`, whose root cannot carry 0.

| test | result |
|---|---|
| all trees, every dot of largest degree | 0 failures: n = 6 to 14; 12,085, 30,405, 77,123 and 197,291 (tree, dot) pairs at 15, 16, 17, 18 |
| tied stars: v with D branches, each a star of at most D − 1 leaves, D = 3, 4, 5 | 171 of 171 |
| v of degree 4, all multisets of 4 branches from leaf, legs of 2, 3, stars of 2, 3 leaves, u[1,2], u[1,3] (to 29 dots) | 210 of 210 |
| killer trees of `src/mine/universal.py` to 60 dots, 58 (tree, dot) pairs | 57, one undecided at 50 dots |
| the thin trees without a class A line at a centroid (32 dots), S(4,7,19), S(4,12,12), centre on the end | 7 of 7, under 1 s |
| 12 random three-legged spiders per size, centre on the end | 40, 50 dots: all; 60: 11; 80: 9; 100: 10 of 12 |
| random thin trees, 4 leaves | 30 dots: 12 of 12; 50 dots: 12 of 12 |
| random thin trees, 6 leaves | 30 dots: 12 of 12; 50 dots: 6 of 12 |
| random trees, largest degree 3, 4, 5, 30 dots, up to 12 leaf classes | 30 of 36 |
| spiders with legs 2, 3, …, k + 1 | k = 5, 6 (28 dots) found; k = 7, 8 undecided |
| v with hubs of 1, 2, …, k leaves | k = 5, 7 (36 dots) found; k = 9 undecided |

Everything not found is *undecided*: the searches (`rug.cpp`, `parg.cpp`) prove nothing when they stop. What costs is the number of leaf classes that one line has to serve. That is also where PD could break: nothing here rules out a ceiling on that number for some shape.
Every line counted in the large runs, and one line for every pair at 12, 14, 15 and 16 dots (48,158), passes `pchk.py`, which shares no code with the searches.

**If PD breaks there**, the natural fallback has the same v: *every leaf comes off on **some** graceful line with v on the end* (one line per leaf). PD implies it, and it still gives the conjecture.

**Rules for v that fail** (P asked): a centroid dot (10 dots, `((())(()())(()()()))`); a dot with one spare (8), with two spares (13); degree one less than the largest (6).

## 4b. A leaf on the end, and both ends given

**UL-leaf.** *Some leaf l can stand on the end of a graceful line from which every other leaf, up to symmetry, comes off, alone or in a true pair, leaving a graceful line.* The end leaf strips off, so this says: some leaf l with neighbour p has P(T − l, p). The hypothesis is `src/f2`'s; here the rest is only asked to be graceful.

*All trees* (`ulleaf.py`, `legrule.py`; number of trees where the rule fails):

| dots | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| **some leaf** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| some leaf on the leaf-bearing dot of largest degree | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| some end of a longest path | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| some tip of a longest bare leg | 0 | 1 | 1 | 3 | 5 | 12 | 14 | 30 | 37 |
| every leaf | 1 | 1 | 5 | 6 | 13 | 16 | 33 | 41 | 77 |

The one exception to the second rule is `1-0 1-2 1-3 0-4 0-7 4-5 4-6 7-8`.

*At scale* (`ulbig.py`, every leaf class tried; "not found" is undecided, not refuted):

| trees | with a good leaf | tip of a longest bare leg | other leaves |
|---|---|---|---|
| killer trees to 60 dots | 48 of 48 | 47 of 51 | 32 of 34 |
| three-legged spiders, 50 dots | 12 of 12 | 12 of 12 | 22 of 22 |
| three-legged spiders, 100 dots | 12 of 12 | 12 of 12 | 21 of 23 |
| random thin, 30 dots, 6 leaves | 12 of 12 | 13 of 13 | 48 of 52 |
| random thin, 50 dots, 4 leaves | 12 of 12 | 12 of 12 | 27 of 31 |
| random thin, 50 dots, 6 leaves | 12 of 12, one after 7 s a leaf | 10 of 14 | 21 of 56 |
| random, 30 dots, up to 7 leaf classes | 12 of 12 | 15 of 22 | 40 of 75 |
| random, largest degree 5, 30 dots | 12 of 12, four after more time | 6 of 22 | 20 of 92 |

So on thin trees the tip of the longest leg is the leaf to try first, although as a rule it fails on small trees.

UL-leaf and PD are different statements: PD names the dot, UL-leaf leaves the choice open. PD is the one with a rule for the end dot that has no exception so far.

**Both ends given.** On a graceful line the longest bracket joins the two end dots, so the far end of a PD line is always a neighbour u of v, and "some u works" *is* PD. Which u (`ug2.cpp`, exact, rest graceful; pairs (T, v) where every such u fails):

| dots | 6 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|
| pairs | 7 | 29 | 63 | 145 | 338 | 811 | 1,970 |
| u with a largest branch | 3 | 9 | 3 | 23 | 9 | 49 | 15 |
| u with a smallest branch | 0 | 0 | 3 | 1 | 1 | 1 | 1 |

A given u **fails** from 6 dots on; the smallest branch **fails** at 9, on the path `((())(((((()))))))` with v the third dot and on two more pairs, and misses one pair per size after that to 13. The two-end version with the rest *buildable* was not run as a rule of its own; §1 has the class A counts per outer bracket.

## 5. How PD could join the bushy side

* **Twin leaves.** The sibling and clone lemmas (README §28, §29) need only graceful lines, so they apply to P lines as they stand: a leaf added beside a leaf that comes off alone, or a clean pair doubled. Conditions on true pairs are as stated there. Adding a leaf elsewhere than on v can make another dot the largest; then the claim at v is not needed any more.
* **Leaves on v.** P(T, v) gives P(T + spare, v): put the spare outside the far end; its bracket passes over everything and nothing is lost (argued; the ends lemma of §27).
* **Bare dots.** This is the open part. *Step:* some P line of (T, v), minus a leaf or true pair not on v, is a P line of the smaller tree. It **fails** at 9 dots on `(()()((())(()())))`. Exceptions: 1, 1, 3, 4, 4, 3 pairs at 9 to 14 dots (of 63 to 4,857).
  After those handled by the spare step, 1, 0, 2, 2, 3, 0 are left and five of the eight are paths. So one move back is almost always enough, but not always.
* **Gluing** says which trees need no step at all.

*Next:* referee §2; run PD on trees with many different leaf classes at 20 to 24 dots exactly; look for a rule that picks, for given (T, v), the leaf whose removal keeps a P line.

## 6. Commands

```sh
pip install networkx; mkdir -p out; export SPARES=1
g++ -O2 -w -pthread -o fam32 ../bigpar/fam32.cpp; python3 mkp.py; python3 mkparg.py
for p in ends ustar ug ug2 alp step rug famp parg; do g++ -O3 -march=native -w -pthread -o $p $p.cpp; done
for n in $(seq 5 18); do python3 ../gentrees.py $n | awk '{for(i=1;i<NF;i+=2)printf "%s-%s ",$i,$(i+1); print ""}' > out/trees$n.txt; done
for n in 8 10 11 12; do ./sweep.sh $n; done; python3 cmp.py 11                 # §1: class A, all roots; ends.cpp against fam32
./cent.sh 14; python3 sp3.py 32 | python3 cbr.py > out/s; ./ends < out/s > out/s.res; python3 tot.py out/s out/s.res          # centroid rule
python3 sp3.py 32 > out/t; ./ends < out/t > out/t.res; python3 tot.py out/t out/t.res; python3 prof.py 3 5 23               # all outer brackets
python3 sp3.py 31 | ./ustar                                                     # S(4,7,19); minutes
./legtab.sh; for n in 16 22 26 28; do python3 ../bigpar/legs.py $n 2 | PM=1 ./famp | awk -f sum.awk; done   # inner dot of a path; the path move
python3 glue.py 15000 1                                                         # §2
./tables.sh 14; python3 split.py 14; ./alp < out/r14.2.txt                      # splits; throat lines by leg length
python3 ../bigpar/legs.py 16 2 | grep -E '^\(\(\)\(\)\(+\)+\(+\)+\)$' | ./ug     # §3 table
SPARES=0 ./ugall.sh 18 2; SPARES=1 ./ugall.sh 13 2; python3 stars.py 22 2 | SPARES=0 FIRST=1 ./ug          # Ug
python3 maxdeg.py out/hh14; ./pd.sh 17; python3 maxroot.py < out/trees18.txt | cut -f1 > out/pd18.txt; ./hyb.sh 18; ./cg.sh 10                              # §4: PD, all trees; centroid kill
python3 shapes.py stars 5 | FIRST=1 ./ug; SHOW=1 FIRST=1 ./ug < out/pd16.txt | python3 tochk.py | python3 pchk.py /dev/stdin
python3 lib4.py > out/lib4.txt; ./hunt.sh out/lib4.txt 1.5 1 2 21 22 23         # hunt.sh FILE SEC SEEDS: random search, all lines checked
python3 ../mine/universal.py 60 | cut -f3 | python3 maxroot.py | cut -f1 > out/killD.txt; ./hunt.sh out/killD.txt 5 1
python3 s3.py; ./hunt.sh out/s3_100.txt 20 1; python3 shapes.py sub 30 12 7 > out/b.txt; ./hunt.sh out/b.txt 6 1 2
python3 thin.py 50 12 1 6 | python3 maxroot.py | sort -u -k2,2n | cut -f1 > out/tD.txt; ./hunt.sh out/tD.txt 8 1 2
python3 rootline.py < out/legs.txt | OUTF=out/L ./parg 30 1; python3 pchk.py out/L   # second search
for n in 6 8 9 10 11 12 13; do ./ug2 < out/pd$n.txt | python3 two.py; done       # §4b
python3 ulleaf.py 15; python3 legrule.py 15                                      # reads out/hh14 of tables.sh; same for smaller N
python3 ulbig.py out/s3_100.txt 1.2; python3 tochk.py < out/ulbig.r | python3 pchk.py /dev/stdin   # other files as in §4 (out/kill.txt, out/b.txt, out/tD.txt)
FIRST=1 ./step < out/pd14.txt                                                   # §5
```

The random searches stop on a clock. The large-run counts in §4 are totals over all seeds and both searches (up to 25 s a tree and run), so one run finds a few less. Runs with `rug.cpp` before it had its local step are included.
