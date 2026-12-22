# Referee A: the gluing lemma, and an attack on PD and UL-leaf

**Result.** The gluing lemma holds for all sizes. The corollary drawn from it needs one more word (symmetries must fix w too), and one remark beside it is **false** at 5 dots: a spider rooted at its centre *does* split at a dot of a leg when all its other legs are single edges.
Neither candidate broke. **PD** has no counterexample among all trees on 5 to 18 dots (the worker had 17), and **UL-leaf** none among all trees on 6 to 16 dots (the worker had 15). No tree built to hurt them refutes either.
The trees I expected to kill PD, those with as many different leaf classes as fit, have a *growing* number of good lines: 7, 11, 24, 43, 85 (median) at 8, 10, 12, 14, 16 dots. Larger attack trees, to 44 dots: all decided in favour but five, which are undecided (§3).

Refereed: [`src/thin/WRITEUP.md`](../../../src/thin/WRITEUP.md). I read no other referee report on this file. The code is my own, in [`work_glue_A/`](work_glue_A/), and shares nothing with `src/thin` except that the attack list is read from [`src/mine/universal.py`](../../../src/mine/universal.py).

## 1. Verdicts

| # | Claim | Verdict |
|---|---|---|
| 1 | §2, L with a throat beside w takes a whole graceful line H with w on slot 0; the result is graceful | **NO GAP FOUND** |
| 2 | §2, a set S of leaves of L (not w) comes off G iff it comes off L | **NO GAP FOUND** (one end case to say aloud, below) |
| 3 | §2, the same for leaves of H (not w) | **NO GAP FOUND** |
| 4 | §2, no true pair has one leaf in each part | **NO GAP FOUND**; the same lines prove more (below) |
| 5 | §2 Corollary, L serves its leaves without w and P(H, w) give P(T, v) | **GAP REPAIRED**: classes must be taken under symmetries of L fixing v *and* w |
| 6 | "With H one edge this is the throat lemma of README §29" | **GAP REPAIRED**: only its graceful half; the buildable half does not follow |
| 7 | Headline 4, "nothing that came off either part is lost" | **GAP REPAIRED**: except w itself, when w was a leaf of L or of H |
| 8 | §2, a throat line beside the tip of a bare leg exists iff one exists beside the leg's base | **NO GAP FOUND**, if something other than the leg is there |
| 9 | §2, "a spider rooted at its centre does not split at a dot of a leg" | **FALSE**, smallest S(1,1,2), 5 dots; true as soon as one other leg has 2 edges |
| 10 | §5, P(T, v) gives P(T + spare, v) | **NO GAP FOUND** |
| 11 | §3 of the headlines, a leaf y not on v leaves v largest; only a star has all leaves on v | **NO GAP FOUND** |
| 12 | §4b, UL-leaf says: some leaf l with neighbour p has P(T − l, p) | **GAP REPAIRED**: "up to symmetry" must mean symmetries fixing l |
| 13 | §4b, the far end of a PD line is a neighbour of v, so "some u works" is PD | **NO GAP FOUND** |
| 14 | §4, PD implies its fallback, and both imply the conjecture | **NO GAP FOUND** |
| 15 | §5, "the sibling and clone lemmas apply to P lines as they stand" | True of single peels; P itself is **not** kept. **GAP** if read as a step for P: it can fail at 7 dots |

**Hypotheses the lemma needs, all of them.** L is a graceful tree line of at least 2 dots with a gap that every bracket passes over; w is one of the two dots at that gap; H is a graceful tree line of at least 2 dots with w on an end; the parts share only w. Nothing is needed about v, about degrees, or about H having a throat.
A single dot counts as graceful (used when S takes everything but w).

## 2. The arguments, where something is added

**Items 1 to 4 in one stroke.** Let S₁ be any set of leaves of L and S₂ any set of leaves of H, neither with w. Say s₂ dots leave H.

1. What is left of H is w and r − s₂ dots in one block, so its brackets have lengths at most r − s₂, and there are r − s₂ of them.
2. Every bracket left of L still passes over the whole block, so it is r − s₂ longer than in L − S₁, hence at least r − s₂ + 1.
3. The two groups of lengths cannot meet. So G − S₁ − S₂ is graceful **iff** L − S₁ is graceful and H − S₂ is graceful.

So leaves of the two parts never help or hurt each other, in sets of any size. A pair across the parts comes off iff each leaf comes off alone, so it is never a *true* pair. The end case: if S₁ is all of L but w there is no throat left, but also no bracket left to need one.
Leaves of G are exactly the leaves of L and of H other than w, because w has at least one edge in each part.

**True pairs never use w, so "without using w" is free.** If w is a leaf of L, it is beside the throat, so its bracket has length 1 (the length-1 bracket must cross the throat). All other brackets pass over w. So w comes off alone and is in no true pair. If w is a leaf of H it is on an end, its bracket is the longest, and again it comes off alone.
The same argument shows that v, when it is a leaf, is in no true pair, so P needs no special rule for it.

**Item 5, the repair.** Two leaves of L can be exchanged by a symmetry of (L, v) that moves w. In L one of them speaks for both. After gluing at w they are different leaves, and the one that does not come off is missed. Smallest gluing where the glued line fails, 8 dots:

```
L:  0-6 1-6 1-5 | 0-3 2-3 2-4     v on slot 0, the middle of a path on 7 dots; w on slot 3, throat between 3 and 4
    the two tips are twins in (L, v), and one of them comes off
G:  0-7 1-7 1-6 | 0-4 2-4 2-5 3-4 one leaf hung on w: the tips are no longer twins, one class is missed
```

*Corollary, repaired:* L has v on slot 0 and serves every class of its leaves other than w **under symmetries fixing v and w**, and P(H, w). Then P(T, v). This is complete: a symmetry of (H, w) extends to T, a symmetry of (L, v, w) extends to T, and each part keeps its peels.
The unrepaired wording has no false instance that I know: to 13 dots all 701 such lines L and 1,682 gluings give a (T, v) that has P by some other line. The worker's `alp.cpp` already uses symmetries of (T, v, w), so the split counts are not touched.

**Item 7.** What survives is every peel except w's own. With w a leaf that stood for a class (README §28 has the 7-dot case), a class can be lost; the corollary is worded safely, the headline is not.

**Item 8.** Tip w beside the throat: its bracket has length 1 and comes off; its neighbour is then beside the throat of what is left. Repeat down the leg until the base is beside the throat. Backwards: glue a zigzag path at the base. If T is only the leg, the last step leaves one dot and no throat to speak of.

**Item 9, why it fails and when it is true.** Split at a dot w of a leg. L then has the centre v on slot 0 and w a leg tip beside the throat. By item 8 the spider without that leg has a throat beside v itself, on slot 0. Every bracket then passes over the gap next to slot 0, so every bracket ends at v: a star. So:

(The centre is always in L: H lies inside the throat, so its other dots are never on an end of G.)

*A spider rooted at its centre splits at a dot of a leg iff all its other legs are single edges.* Smallest case, S(1,1,2), v on slot 0:

```
L:  v w a b   (star, throat between v and w)      brackets 1 2 3
G:  v x w a b (x hung on w, put in the throat)    v-w 2, v-a 3, v-b 4, w-x 1     x, a, b all served
```

This is v with two spares and one bare leg, a tree inside the family §2 counts.

**Item 10.** The spare goes on slot m. Its bracket m passes over every other dot. It comes off alone; and G − S has the brackets of L − S plus one longest, so every old peel and true pair is as before. Checked: 7,435 P lines on 3 to 10 dots, 0 lost.

**Item 12.** Under symmetries of the whole tree the statement would be weaker and would not be P(T − l, p). With symmetries fixing l the two agree line by line: on 10, 13 and 15 dots the lines and P lines of (T, l) equal those of (T − l, p), 32,890 rows at 15.

**Item 15.** A twin can break a symmetry. Doubling the leaf on slot 3 of `0-6 0-5 0-4 2-5 1-3 0-1` turns a P line into one that is not (this is the line of README §28). Of 12,508 twin steps on P lines on 3 to 10 dots, 533 lose P. So a twin step for PD needs the condition "every class of the *new* tree is served".

### Break-test of the lemma

[`glue.cpp`](work_glue_A/glue.cpp). **Exhaustive:** every pair (L, w, H) with at most 13 dots in total, 3,823,458 pairs, every set of at most 4 leaves, 307,563,724 sets: 0 violations; 2,874,856 true pairs, 0 across the parts. **Sampled:** 3,000 random gluings of parts of 10 to 69 dots, 5,269,986 sets of one or two leaves, 0 violations, 467 true pairs, 0 across.

## 3. PD and UL-leaf

### Exhaustive

Two programs. [`table.cpp`](work_glue_A/table.cpp) lists every graceful tree line on m dots without being given a tree, tests each, and sorts them by (T, v). [`exact.cpp`](work_glue_A/exact.cpp) starts from (T, v); used on its own it lists every line, and with a random order it stops at the first good one. They agree on every rooted tree on 10 and 11 dots.
The trees come from my own list ([`cover.py`](work_glue_A/cover.py)), not from networkx.

| dots | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| (T, v), v of largest degree | 7 | 14 | 29 | 63 | 145 | 338 | 811 | 1,970 | 4,857 | 12,085 | 30,405 | 77,123 | **197,291** |
| PD fails | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| any root: P fails | 1 | 1 | 5 | 6 | 14 | 16 | 34 | 44 | 83 | **105** | | | |
| trees where no leaf is good (UL-leaf) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** | | |
| trees where some leaf is bad | 0 | 1 | 1 | 5 | 6 | 13 | 16 | 33 | 41 | 77 | **101** | | |

Every entry the worker gives is confirmed; bold entries are new. PD at 18 and UL-leaf at 16 (19,320 trees) are one size past the worker. One good line for each of the 304,819 pairs at 16, 17 and 18 dots passes a separate check from the definition ([`check.py`](work_glue_A/check.py)).
PD also holds at 5 dots (4 pairs).

### Where the good lines are scarcest

* **Two leaf classes, paths.** v next to the end of a bare path has 1 to 4 good lines at 13 to 22 dots (1 of 76,550 at 22), and the number does not grow. It never reaches 0: `0 | n−1 | n−2 1 n−3 2 n−4 …` (v first, its leaf last, the rest a zigzag) serves both tips at every size. Other places of v on a path have more each time, at least 56 at 16 dots and 4,598 at 22.
* **Just enough spares.** v with 6 spares and, two edges away, a hub of 5 leaves has 3 good lines out of 3; in this family almost every line is good.
* **As many leaf classes as fit.** This is where I expected PD to break. It goes the other way:

| dots | 8 | 10 | 12 | 14 | 16 |
|---|---|---|---|---|---|
| most leaf classes | 4 | 5 | 6 | 7 | 8 |
| pairs | 1 | 1 | 2 | 3 | 5 |
| graceful lines, median | 33 | 192 | 1,610 | 18,441 | 280,798 |
| good lines, median (least) | 7 (7) | 11 (11) | 24 (23) | 43 (37) | 85 (69) |

One more class costs two more dots, and the good lines nearly double each time. The *share* of good lines falls four- to eightfold per step, which is why random search gets slow there: slow is not a sign of a counterexample. At a fixed number of classes the median also grows with every dot from 12 on, for 2 to 7 classes ([`classes.py`](work_glue_A/classes.py)).
**Observation**, not an argument: nothing here proves the growth goes on.

### Attack trees beyond the exhaustive range

A tree counts as decided only by a good line that passes `check.py`. *Undecided* means the search stopped; no tree was shown to fail.

| PD, trees | dots | decided | undecided |
|---|---|---|---|
| v with just enough spares to be largest, one branch: every branch on 9 to 12 dots | 11 to 24 | 7,613 of 7,613 | 0 |
| the same, two branches: every pair on 11 to 13 dots in all | 13 to 22 | 7,032 of 7,032 | 0 |
| the same, a stem of 0 to 4 edges to a dot with 1 to 3 hubs of any size | 18 to 34 | 2,414 of 2,414 | 0 |
| v with D branches from the "dangerous" list u[1,2], u[1,3], stars, D = 3, 4, 5 | to 24 | 633 of 633 | 0 |
| unique largest dot at the far end of a stem from a big tree of degree one less | 18 to 26 | 399 of 399 | 0 |
| legs of one or two lengths, 3 to 7 legs | 18 to 26 | 328 of 328 | 0 |
| v with hubs of 0 to D − 1 leaves, D = 2 to 6 | 18 to 26 | 310 of 310 | 0 |
| long equal legs, 3 to 5 of them, 0 to 2 spares, one odd leg | 27 to 44 | 107 of 107 | 0 |
| combs, teeth of 1 to 3 edges, v anywhere on the spine | 18 to 26 | 31 of 33 | 2 |
| killers of `src/mine`, bare and with two spares as in `src/bigpar` | 7 to 40 | 190 of 193 | 3 |
| random, no symmetry at all, at least 8 leaves, largest degree 3 or 4 | 20 | 60 of 60 | 0 |
| the same | 22 | 60 of 60 | 0 |

| UL-leaf, trees | dots | trees with a good leaf | good leaf classes |
|---|---|---|---|
| the killers | 7 to 40 | 135 of 135 | 321 of 326 |
| random, no symmetry, at least 8 leaves | 20 | 57 of 57 | 439 of 469 |

The families are complete as described; the last two rows for PD and the last for UL-leaf are random samples.

**Undecided for PD:** five trees, each after 240 s of local search on top of earlier runs. Two combs on 24 dots (8 spine dots, teeth of 2 edges, v the third or the fourth spine dot); and S(3,4,5,6,10), 29 dots, centre on the end, bare, with two spares on the centre, and with two leaves on the last tip. None is refuted. They have 5 to 8 leaf classes and are the first places to look.

*A link the write-up does not state.* If a dot v carries a leaf l and still has the largest degree in T − l, then PD for (T − l, v) gives UL-leaf for T with that l. So, given PD, UL-leaf is new only on trees without such a dot.

## 4. What I would change in the write-up

1. Corollary of §2: "serves every class of its leaves other than w, under symmetries fixing v and w"; drop "without using w", which is automatic.
2. Replace the spider remark by: a spider rooted at its centre splits at a dot of a leg iff all its other legs are single edges.
3. Headline 4: "nothing is lost, except w's own peel when w was a leaf".
4. §2, throat lemma: "the graceful part of the throat lemma".
5. §4b: "up to symmetries fixing l". §5: a twin step keeps P only if no class of the new tree is left unserved.
6. PD to 18 dots, UL-leaf to 16.

## 5. Commands

```sh
cd tools/meet/referee/work_glue_A; mkdir -p /tmp/w
g++ -O2 -o /tmp/glue glue.cpp; /tmp/glue 13 3000                      # 1 min
g++ -O3 -march=native -pthread -o /tmp/table table.cpp; for n in $(seq 5 15); do /tmp/table $n > /tmp/w/t$n; done   # 4 min at 15
python3 cover.py /tmp/w $(seq 5 15); python3 classes.py /tmp/w $(seq 6 15)
python3 remarks.py; python3 corline.py; python3 corol.py /tmp/w 13     # items 5, 8, 9, 10, 15
g++ -O3 -march=native -pthread -o /tmp/exact exact.cpp
python3 roots.py 18 > /tmp/w/r18; RND=4 CUT=1000 SEC=8 /tmp/exact < /tmp/w/r18 > /tmp/w/pd18; python3 check.py < /tmp/w/pd18   # 20 min; the few left open: LNS=1 WB=3 SEC=60
python3 maxcl.py /tmp/w/r16 8 | /tmp/exact                             # exact counts, most classes
python3 fam.py paths 22 | /tmp/exact; python3 fam.py far 18 26 | RND=1 SEC=10 /tmp/exact      # also: minus 24, hubs, legs, combs
python3 tight.py onebranch 12 | RND=1 SEC=15 /tmp/exact               # also: two 13, hubs 9
python3 big.py killers 40 | LNS=1 WB=3 RND=1 SEC=60 /tmp/exact        # also: asym 20 8 60 1, asym 22 8 60 2, long
python3 big.py killers 40 > /tmp/w/k; python3 ul.py make /tmp/w/k > /tmp/w/ul; cut -d' ' -f2 /tmp/w/ul | RND=1 SEC=3 CUT=200 /tmp/exact > /tmp/w/ulr; python3 ul.py read /tmp/w/ul /tmp/w/ulr
```

Searches stop on a clock, so one run may leave a few more undecided than the totals above, which add all runs.
