# Does the par-universal hypothesis survive at 30, 50 and 100 dots?

**What was found.** It breaks, and far below 30 dots. The trees that break it are *thin*: long bare paths, few leaves.

1. **Par-universal lines: Fails from 12 dots on.** 1, 2, 3, 7, 18 and 35 rooted trees with two or more spares have none at 12 to 17 dots. Smallest: `(()()((())(())(())(())))`.
2. **Universal lines (up to symmetry): Fails at 16**, on exactly one tree of 32,973, on one of 87,811 at 17 and on two of 235,381 at 18. None fails to 15 dots. Smallest: `(()()((((((()((())(()())))))))))`, 41 lines.
3. **LAST(2): Fails at 22 dots.** The tree is v with two spares and two bare legs of 4 and 15 edges. It has *one* buildable line, and only one of the two tips can go in last.
   LAST(2) does hold for every tree to 18 dots (**Observation**).
4. **"With two spares, v can sit on an end of a buildable line": Fails at 23 dots.** With bare legs of 5 and 15 edges there is no buildable line at all.
   More spares only delay this: LAST(3) fails at 24, LAST(4) at 26 (two-leg trees; for four spares only 26 and 28 dots were run).
5. **What stands** (§4). (a) *Form G*: one graceful line with v on an end from which every leaf class peels, the rest only graceful; **Observation** for all trees to 18 dots,
   and found on every LAST(2) failure to 25 dots. (b) *R2*: a par-universal line exists when
   every non-leaf other than v has at least two children; **Observation** for all 44,374 such trees on 15 and 17 to 21 dots.
6. **Bushy trees are a different matter.** On random trees the finder gets a par-universal line, every rest *buildable*, for 30/30, 29/30, 5/30 and 0/30 trees at 20, 30, 50 and 100 dots.
   Those misses are undecided. But two caterpillars and two spiders of the benchmark at 30 dots, all with long bare paths, are proved by exact count to have no such line.

All of this is about our moves (class A), not about gracefulness: the 23-dot tree of item 4 is graceful. Nothing here is refereed. Expected results, often wrong, are in [`expected.md`](expected.md).

---

## 1. Why thin trees break it

A build can only add a dot next to a placed one. On v with two spares and two bare legs, at most three places are ever waiting: v and the two leg tips. Each needs a gap at one exact
distance. So a line has few ways forward, and the number of lines does not grow with the legs. A bushy tree has more waiting places the larger it is.
This is a picture that fits the counts, not an argument for all sizes.

| dots, two legs or a stem with two legs, two spares | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| trees | 55 | 63 | 71 | 80 | 89 | 99 | 109 | 120 | 131 | 143 | 155 |
| no universal line | 1 | 1 | 0 | 1 | 6 | 3 | 9 | 13 | 15 | 23 | 23 |
| LAST(2) fails | 0 | 0 | 0 | 0 | 2 | 2 | 4 | 4 | 10 | 17 | 20 |
| no buildable line | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 3 | 8 | 10 |

Every count is exact ([`legs.py`](legs.py), `fam32`). Among all the thin trees decided here with two spares, U failed only when some bare path had at least 5 edges, and LAST(2) only when one had at least 13
([`bare.py`](bare.py); **Observation**, on the families of §5, not on all trees). The 285 small heads on a bare stem never break LAST(2) to 30 dots, and break U for 0 to 3 heads at each size.

**Par-universal alone** breaks sooner, for another reason: four or more *equal* legs of 2 edges on one dot. One line cannot serve all the tips, though it serves one, and they are alike.
Hubs with 2 or 3 leaves each, or with unequal numbers up to 1, 2, 3, 4, 5 on 24 dots, do not break it.

**With no dot prescribed on the end**, every three-legged spider on 14, 17, 20, 22 and 24 dots still has a buildable line. But the fewest lines, summed over all end dots, go 48, 52, 46, 42, 26.
Whether some long spider has none at all is open, and would decide whether every tree can be built in class A.

## 2. How sure the counterexamples are

`fam32` is laststep's `fam` with room for 31 dots. Two programs written here share no code with it. [`indep.py`](indep.py) lists all graceful lines and peels them down; [`fwd.py`](fwd.py) builds up from the definition.
`indep.py` gives 5,961 graceful, 41 buildable and 0 universal lines on the 16-dot tree. `fwd.py` agrees on that tree, on both 22-dot trees, on three trees with no line (23, 25, 26 dots) and on the 24-dot tree for
LAST(3). The bare-dot worker found the 17-dot tree separately ([`src/bareleaf`](../bareleaf/WRITEUP.md) §9), with the same 50 lines.
v is pinned to slot 0 throughout; by the fixed-end lemma (README §27, **Proved**) nothing is lost.

The counts come in two steps. The finder clears nearly all trees by producing a line; the 3, 4, 9, 32 and 99 it misses at 13 to 17 dots are decided exactly.
At 18 dots it looked for universal lines only; its 18 misses were decided exactly, and 2 have none. So there is no par-universal count at 18. Its lines there are checked inside the
finder only, not by `check.py`.

## 3. The finder and the benchmark

[`par.cpp`](par.cpp) keeps a small population of full buildable lines. Each round takes off random peelable leaves, in any order, then builds the pool back up level by level, keeping the lines with fewest unserved dots.
A dot counts as served only if a build of the rest is found. [`check.py`](check.py) replays every build: 356 rows on the benchmark, 0 bad.
Two spares sit on a random dot v (on chosen dots for binary trees, F and "noone"). Caps: 10, 30, 60, 60 s a tree at 20, 30, 50, 100 dots. *noone* = no dot but v has exactly one child.

| family | dots | found | full line, not all served | no full line | median share served | lowest | median time of the found, s |
|---|---|---|---|---|---|---|---|
| F | 20 | 5/5 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| F | 30 | 6/6 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| F | 50 | 6/6 | 0 | 0 | 1.00 | 1.00 | 0.1 |
| F | 100 | 6/6 | 0 | 0 | 1.00 | 1.00 | 2.4 |
| binary | 17 | 3/3 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| binary | 33 | 3/3 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| binary | 65 | 0/3 | 3 | 0 | 0.88 | 0.81 | – |
| caterpillar | 20 | 10/10 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| caterpillar | 30 | 8/10 | 2 | 0 | 1.00 | 0.71 | 0.0 |
| caterpillar | 50 | 6/10 | 3 | 1 | 1.00 | 0.00 | 0.1 |
| caterpillar | 100 | 4/10 | 5 | 1 | 0.94 | 0.00 | 1.2 |
| lobster | 20 | 10/10 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| lobster | 30 | 9/10 | 1 | 0 | 1.00 | 0.92 | 0.3 |
| lobster | 50 | 5/10 | 5 | 0 | 0.97 | 0.71 | 0.5 |
| lobster | 100 | 0/10 | 10 | 0 | 0.55 | 0.19 | – |
| noone | 20 | 30/30 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| noone | 30 | 29/30 | 1 | 0 | 1.00 | 0.90 | 0.0 |
| noone | 50 | 14/30 | 16 | 0 | 0.94 | 0.79 | 10.3 |
| noone | 100 | 0/30 | 20 | 10 | 0.17 | 0.00 | – |
| random | 20 | 30/30 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| random | 30 | 29/30 | 1 | 0 | 1.00 | 0.90 | 0.3 |
| random | 50 | 5/30 | 25 | 0 | 0.93 | 0.69 | 7.3 |
| random | 100 | 0/30 | 17 | 13 | 0.14 | 0.00 | – |
| spider | 20 | 10/10 | 0 | 0 | 1.00 | 1.00 | 0.0 |
| spider | 30 | 7/10 | 3 | 0 | 1.00 | 0.67 | 0.1 |
| spider | 50 | 2/10 | 6 | 2 | 0.71 | 0.00 | 0.1 |
| spider | 100 | 1/10 | 0 | 9 | 0.00 | 0.00 | 17.2 |

"Share served" counts a tree with no full line as 0. Four things to read off:

* At 30 dots earlier work had 19 of 20 with graceful rests; here 29 of 30 with buildable rests. At 50 it had 0 of 8.
* The median share on random trees is 1.00, 1.00, 0.93, 0.14. The drop at 100 is mostly the search failing to complete lines at all, so it says little about the hypothesis.
* Five of the eight misses at 30 dots were decided exactly (`out/miss30b.res`): two caterpillars and two spiders have **no** par-universal line, and no universal one either; the third spider has 3 among 156 lines.
  On all five every leaf can still be last. One random tree, one lobster and one *noone* tree are undecided after 20 minutes.
* In lines found at 30 dots, 157 dots are served in pairs and 38 alone, and only 8 of the 157 partners are spares.

## 4. What survives

**Form G.** *v has two spares: then some graceful line with v on slot 0 lets every leaf class peel, alone or in a true pair, each rest graceful.* **Observation** for all rooted trees with two or more spares to 18 dots.
Every universal line is such a line, so only the 1, 1 and 2 exceptions at 16, 17 and 18 dots needed a separate search, and all four have one. Beyond that no tree is known to fail it, but the evidence is thinner:

| where | trees | form G line found | open |
|---|---|---|---|
| trees that fail LAST(2), 22 to 25 dots | 12 | 12 | 0 |
| the same, 26 / 27 / 28 dots | 10 / 17 / 20 | 8 / 6 / 8 | 2 / 11 / 12 |
| killer trees of `src/mine/universal.py`, two spares on the middle or last dot, to 37 dots | 92 | 89 | 3 |
| benchmark, 20 dots | 95 | 95 | 0 |
| benchmark, 30 dots | 96 | 89 | 7 |
| benchmark, 50 dots | 96 | 38 | 58 |
| benchmark, 100 dots | 96 | 11 | 85 |

*Open means not found, not absent.* On the benchmark every line found is a buildable one from §3, except that one 30-dot spider was settled by exact count. The search made for form G ([`gsa.cpp`](gsa.cpp), annealing over all placements)
added nothing there: at 50 dots it did not reach a single graceful line on the 15 trees tried. So the 50 and 100 rows measure the search. On the thin trees it does work, until about 26 dots, and it
finds a line on the 23-dot tree that has no buildable line at all. [`checkg.py`](checkg.py) rechecks its lines from the definition: 0 bad.

**R2.** *v has two spares and every other non-leaf has at least two children: then there is a par-universal line.* No exception among all 375, 1,434, 2,837, 5,650, 11,311 and 22,767 such trees at 15, 17, 18, 19, 20 and 21 dots.
It is tight in places: `(()()()()()()()(()(()()()()()()()()())))` has one such line out of 97. The class is not closed under taking off a leaf, so an induction would have to remove a whole hub, or carry a weaker condition.

## 5. How to run

```sh
cd src/bigpar; mkdir -p out         # networkx is needed by ../whyend/rgen.py only
for p in par fam32 gsa hunt; do g++ -O2 -march=native -pthread -o $p $p.cpp; done
for n in 12 13 14 15 16 17; do python3 roots.py $n > out/roots$n.txt; W=20 ./par 1.5 < out/roots$n.txt > out/r$n.res   # item 1, 2 (17: about 6 min)
  python3 br.py out/r$n.res out/roots$n.txt | ./fam32 > out/fam$n.txt; done; awk -f sum.awk out/fam17.txt
python3 indep.py '(()()((((((()((())(()())))))))))'; python3 fwd.py 2 4 15; python3 fwd.py 2 5 15; python3 fwd.py 3 5 15   # items 2 to 4, no shared code
for n in $(seq 18 28); do python3 legs.py $n 2 | ./fam32 > out/leg${n}_2.res; awk -f sum.awk out/leg${n}_2.res; done       # §1 (3 min); second argument 3, 4: more spares
for n in $(seq 12 30); do ./sweep.sh $n 3 9; done                                                    # heads on a stem (5 min)
for n in 15 17 18 19 20 21; do python3 red.py $n > out/red$n.txt; W=20 ./par 5 < out/red$n.txt | grep -v FOUND; done       # R2 (6 min; the one miss at 20 needs ./par 25 7)
python3 freeend.py 24 3 > out/fe24.lab; cut -d' ' -f2 out/fe24.lab | sort -u > out/fe24.txt; ./fam32 < out/fe24.txt > out/fe24.res; python3 freesum.py 24
python3 bench.py bench; ./bench.sh 17 20 30 33 50 65 100; python3 table.py; python3 check.py out/b_*.txt                  # §3 (about 70 min)
python3 roots.py 18 > out/roots18.txt; ./formg.sh; ./rest.sh                                          # §4 and 18 dots (45 min); inputs: see the head of each file
```

`fam32` prints, per tree: lines, then universal (`orb`) and par-universal (`par`) lines, leaf classes with the spare (`orbits`) and those that can be last (`LASTorbits`).
Searches use the clock, so found / undecided counts vary a little. `hunt.cpp` and `thin.py` are attacks by random trees; they found nothing smaller. Saved to the scratch store: found lines, their builds, benchmark outcomes, exact counts, killed rules.
