# Referee glue_B: the gluing lemma and the candidates PD and UL-leaf of `src/thin/WRITEUP.md`

**Result.** The gluing lemma is right as stated, all four steps, and holds in a slightly stronger form (any set of leaves, from both parts at once). Its corollary has a small gap:
"serves all its leaves" must mean up to symmetries **that fix w**. Without those words the argument breaks at 8 dots. Two side remarks need a correction: the one on spiders is **false** at 5 dots, and the one on
twin leaves breaks at 7 dots. **PD and UL-leaf both survive.** PD: every tree on 2 to 17 dots and every dot of largest degree. UL-leaf: every tree on 3 to 16 dots, one size further than the write-up.
Of 6,848 (tree, dot) pairs designed to hurt PD, up to 57 dots, 6,034 have a checked line and 814 are undecided. None is refuted.

Refereed text: [`src/thin/WRITEUP.md`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/thin/WRITEUP.md). My code is in
[`work_glue_B/`](https://github.com/mbruinoo/graceful/tree/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B), written from scratch. I opened `glue.py`, `split.py`, `pchk.py` and the head of `alp.cpp`
to settle definitions, and ran none of them. I have not read `glue_A.md` or any other report on this file.

| claim | verdict |
|---|---|
| §2 step 1: the glued line is graceful | **NO GAP FOUND** (statement **Classical**, as the write-up says) |
| §2 step 2: a set S of leaves of L comes off G iff it comes off L | **NO GAP FOUND**, one empty case to name |
| §2 step 3: the same for H | **NO GAP FOUND** |
| §2 step 4: no true pair crosses the parts | **NO GAP FOUND** |
| §2 corollary: P(T, v) from the two parts | **GAP REPAIRED** (symmetries must fix w) |
| §2: a throat beside the tip of a bare leg iff one beside its base | **NO GAP FOUND** |
| §2: "a spider rooted at its centre does not split at a dot of a leg" | **FALSE**, S(1,1,2), 5 dots; true when two or more legs have length 2 or more |
| Findings 2, 3, §4: PD implies the conjecture; T − y keeps v largest; only a star has all leaves on v | **NO GAP FOUND** |
| §4b: the end leaf strips off, so UL-leaf is "some l with P(T − l, p)"; the far end of a line is a neighbour of v | **NO GAP FOUND** |
| §5: P(T, v) gives P(T + spare, v) | **NO GAP FOUND** |
| §5: the sibling and clone lemmas "apply to P lines as they stand" | **GAP REPAIRED**; read as "P is kept" it is **FALSE** at 7 dots |
| PD | **Observation**, all trees n ≤ 17, no counterexample |
| UL-leaf | **Observation**, all trees n ≤ 16, no counterexample |

---

## 1. The gluing lemma

```
   L:  left | right      every bracket of L crosses |     w touches |
   G:  left w [h1 … hr] right                             L's brackets jump the whole block: length + r
                                                          H's brackets stay inside w h1 … hr: length ≤ r
```

**Hypotheses, and where each is used.**

1. *Every bracket of L crosses the gap.* Used for "+r on every bracket". A bracket that does not cross keeps a length ≤ its old one and collides with H.
2. *w is one of the two dots next to the gap.* Used so that w and the new dots are one block with w at its end.
3. *w is on the end of H.* Used so that no bracket of H leaves the block and H fills lengths 1..r.
4. *L and H are graceful.* Needed for G graceful. For step 2 one needs H graceful, for step 3 L graceful; the part S is taken from may be anything satisfying 1 to 3.
5. *S does not contain w.* If w is taken away the two parts fall apart; w is not a leaf of G anyway.

*Not* needed: that v is on an end, that the lines are trees, that H has a throat, anything about buildability. The lemma says nothing about buildable lines and does not claim to.

**Step 1.** L has m dots, H has r + 1. L gives lengths r+1..r+m−1, H gives 1..r. Two trees sharing one dot make a tree. Holds. For w on the right of the gap, mirror H.

**Steps 2 and 3.** Let s dots of H be taken off and any set from L. What is left of H has w on the end and r − s brackets on r − s + 1 slots, all of length ≤ r − s. What is left of L has its brackets raised by exactly r − s, so they
have length > r − s. The two sets of lengths cannot meet. So

> **(\*)** for S_L a set of leaves of L and S_H a set of leaves of H, neither containing w: G − S_L − S_H is graceful **iff** L − S_L and H − S_H both are.

Steps 2, 3 and 4 are three cases of (\*). The empty case to name in step 2: S may use up the whole far side of the throat. Then L was a star at w, L − S is the single dot w with no bracket left, G − S is H, and the statement still holds.

**Step 4.** By (\*) with one leaf from each part, G − y − z graceful gives L − y and H − z graceful, and then by (\*) again y and z come off G alone. A true pair needs that neither does. Holds.
For a pair inside one part, (\*) for the pair and for each single leaf shows that it is a true pair of G iff it is one of its own part.

Also true, and useful for gluing again: G has a throat iff H has one, and it is H's.

**Break test** ([`gluetest.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B/gluetest.cpp)). Every removal is recomputed from the definition, and (\*) is tested on
sets of leaves, not only on single leaves and pairs. For lines with many leaves the list of sets is capped. The random lines are grown by random leaf inserts; 200 of the smallest (24 dots) came from an earlier
version of the program that drew the brackets longest first instead, so that they need not be buildable.

| | gluings | sets tested | of them with leaves of both parts | true pairs inside a part | across | violations |
|---|---|---|---|---|---|---|
| **every** pair (L, throat, side, H), glued line ≤ 12 dots | 582,330 | 41,423,276 | 23,542,118 | 466,636 | 0 | 0 |
| random, 24 to 30 dots | 3,200 | 1,775,816 | 1,520,836 | 4,005 | 0 | 0 |
| random, 60 dots | 500 | 461,508 | 411,801 | 320 | 0 | 0 |
| random, 120 and 200 dots | 70 | 80,724 | 72,911 | 4 | 0 | 0 |

## 2. The corollary: symmetries must fix w

**Where it breaks.** P counts leaves up to symmetry. Two leaves of L that are images of each other in (L, v) need not be images in the glued tree, because H now hangs on w. A leaf that let its twin branch speak for it can lose its voice.

*Smallest case, 8 dots after gluing.* L has brackets 0-6 1-6 1-5 0-3 2-4 2-3, v on slot 0, throat between slots 2 and 3, w on slot 3. H is one edge.

```
   v ── a ── b ── c          two equal legs of 3 edges.  The tip of one comes off and speaks for the other tip.
   v ── w ── d ── e          Hang a leaf on w: the legs differ, and the other tip is served by nothing.
```

L serves its one leaf class without using w, and P(H, w) holds, but the glued line of `(((())())((())))` does not serve every class.

**Repair.** Ask that every leaf of L other than w has an image *under a symmetry of (L, v) that fixes w* that comes off alone, or in a true pair without w. Such a symmetry extends to T by the identity on H. A symmetry of (H, w) extends by the
identity on L. So every leaf of T is an image, under a symmetry of (T, v), of a leaf that comes off its own part, and by (\*) comes off G. If w was a leaf of L it is no longer a leaf and is not asked for. ∎

**Checked** ([`corollary.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B/corollary.py)), every pair with glued size ≤ 11: repaired reading, 38,440 gluings, all serve every class. Loose reading only, 135 more gluings, 85 of
them bad (1, 4, 16, 64 at 8 to 11 dots). In all 85, P(T, v) is true by some other line, so I have a counterexample to the argument, not to the bare sentence "then P(T, v) holds".
The worker's `alp.cpp` already uses "symmetries of (T, v, w)", so the table of trees that split is not affected; only the text is. I did not recount that table.

*"With H one edge this is the throat lemma of [README §29](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/README.md)"*: true of its graceful half. The buildable half does not follow from §2.

## 3. The other argued remarks

* **Throat at the tip of a bare leg.** Every bracket crosses the throat, so the length-1 bracket joins the two dots beside it. If the tip t is one of them and hangs on q, then q is the other. Every other bracket crosses the gap without ending at t, so it
  passes over t. Taking t out lowers all of them by 1 and leaves a throat beside q. Back again: put t into the throat beside q. Repeat down the leg. By (\*) with H one edge, the other leaves are served or not exactly as before. **NO GAP FOUND**; v must not be the tip.
  0 exceptions on every line to 9 dots.
* **A spider does not split at a leg dot: FALSE.** S(1,1,2), 5 dots: v on slot 0 with leaves s₁, s₂ and u. All brackets end at v, so there is a throat between v and u; u sits beside it and carries one more dot. L is the star, H an edge.
  *True version:* the spider splits at a dot of a leg iff all its **other** legs have length 1. By the remark above, a throat beside w exists iff one exists beside v with that leg taken off. With v on slot 0 a throat beside v is the first gap, so every bracket ends at v, and what is
  left is a star. The write-up's thin spiders have several long legs, so its use of the remark stands.
* **PD's shape.** T − y lowers only the degree of y's neighbour, which is not v. A dot farthest from v is a leaf, and it hangs on v only in a star. Holds.
* **End leaf strips off.** The bracket l–p of length m − 1 passes over everything, and stays the longest bracket after any other leaves go. So a set comes off with l there iff it comes off without l. l itself always comes off alone, so it is in no true pair.
  Say explicitly that a pair may not contain the end dot; this matters when p is a leaf of T − l. 0 exceptions to 9 dots.
* **A spare outside the far end.** The same picture. Every symmetry of (T, v) extends to T + spare. Holds for one more leaf, whether or not v had spares.
* **Twin leaves, "as they stand".** The lemmas do apply: the new line is graceful and each clean leaf stays clean. But P need not be kept, for the reason in §2. Smallest case, 7 dots before doubling (in the range v ≠ w): brackets 0-6 0-5 0-4 2-5 1-3 0-1, double the leaf on slot 3;
  the 8-dot line of `((()())(())()())` does not serve every class. v has the largest degree here, so this is inside PD's range. README §28 records the same line for "universal". **Repair:** ask that every leaf is served up to
  symmetries that fix the dot w whose leaf is doubled, or that every leaf-carrying dot is served.

## 4. PD: exhaustive

[`plines.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B/plines.cpp) lists every graceful line with v on slot 0, longest bracket first, one line per symmetry class.
[`trees.cpp`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B/trees.cpp) makes the trees. Every hit is re-checked by
[`check.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B/check.py), which shares nothing with the search.

| dots | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| rooted trees without a P line | 1 | 1 | 5 | 6 | 14 | 16 | 34 | 44 | | | | |
| of rooted trees | 20 | 48 | 115 | 286 | 719 | 1,842 | 4,766 | 12,486 | | | | |
| (tree, dot of largest degree) pairs | 7 | 14 | 29 | 63 | 145 | 338 | 811 | 1,970 | 4,857 | 12,085 | 30,405 | 77,123 |
| **PD fails** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| dot of degree one less: fails | 1 | 0 | 1 | 0 | 1 | 0 | 2 | 0 | | | | |

PD also holds at 2 to 5 dots. Every number the write-up gives in this range agrees with mine, the count of 5 graceful lines on its 13-dot tree included. The write-up's "P fails" row covers 6 to 14 dots; I recounted it to 13.

## 5. PD: trees built to hurt it (sampled, or complete lists of a narrow shape)

"Found" is a line that passes `check.py`. Everything else is *undecided*: the search stopped on its budget. **No pair was refuted.** An undecided pair is not evidence against PD: in the hard cases below, longer searches kept finding lines.

| family ([`fam.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B/fam.py)) | dots | pairs | found |
|---|---|---|---|
| **cubic**: every inner dot of degree 3, all such trees with 9 and 10 inner dots, every inner dot as v | 20, 22 | 402 | 402 |
| **4-regular** inside, all with 7, 8 inner dots | 23, 26 | 138 | 138 |
| the same with 9 inner dots | 29 | 229 | 130 |
| 5-regular inside, 6 and 7 inner dots | 26, 30 | 66 | 47 |
| 6-, 7-, 8-, 10-, 12-regular inside, 3 to 5 inner dots | 17 to 57 | 75 | 73 |
| regular inside with every leaf pushed out to a leg of 2 | 19 to 25 | 27 | 27 |
| inner degrees D or D − 1 at random, (D, inner dots) = (4, 7), (5, 7) | 18 to 30 | 353 | 353 |
| the same, (4, 9) | 22 to 29 | 272 | 100 |
| random caterpillars, heavy dot v at the end of the spine | 10 to 35 | 195 | 195 |
| the same with legs of 1 or 2 | 10 to 29 | 100 | 94 |
| **bad roots plus spares**: every rooted tree on 10 to 13 dots with no leaf on the root, plus just enough spares to make v largest, total 18 or more | 18 to 24 | 785 | 785 |
| v with spares, a stem of 1 to 4 edges, then 3 to 5 different branches | 14 to 24 | 2,404 | 1,918 |
| every tree on 3 or 4 dots, each dot given 0, 1, or leaves up to degree D − 1 or D, D = 4 to 8 | 5 to 30 | 804 | 804 |
| 700 random ones of the same on 5 dots, D = 5 | 7 to 22 | 700 | 700 |
| paths, every inner dot (all tie) | 18 to 50 | 177 | 177 |
| complete binary trees, also with a leaf or cherry missing | 13 to 46 | 64 | 36 |
| killer trees of [`src/mine/universal.py`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/src/mine/universal.py) to 60 dots | 7 to 54 | 57 | 55 |

The undecided pairs are listed in [`undecided.txt`](https://github.com/mbruinoo/graceful/blob/claude/youthful-keller-1aenwz/tools/meet/referee/work_glue_B/undecided.txt) (the 28 binary ones have 29, 30, 44 or 45 dots; the two killers are S(3,4,5,6,10) and S(5,9,11,24)).
I did not run the trees of `src/bigpar/killers.py` as a set of their own.

**Is there a ceiling?** The write-up's worry is that one line may not be able to serve many classes. Exact counts of good lines (P lines) say the opposite on the shapes where many dots tie. The fewest over all trees and all v:

| shape | fewest P lines |
|---|---|
| cubic trees on 12, 14, 16 dots | 22, 32, 84 |
| the same shape with every leaf pushed out to a leg of 2, on 10, 13, 16 dots | 16, 77, 214 |

* *Rare, but there.* The 13 hardest 22-dot cubic pairs have 6 to 10 classes. Random search passed 80,000 to 1,460,000 graceful lines before the first P line. So the share of P lines falls fast while their number grows.
* *Thinnest place found.* v with D − 1 spares and a path of 2 edges to a dot with D − 1 leaves. It has exactly 3 graceful lines, all 3 of them P lines, at D = 3, 6, 9, 12. With stems of 1, 3, 4, 5 or 6 edges the numbers grow with D.
* *Next thinnest.* `(((()())(()))()()())`, 12 dots, 2 P lines of 17. Widening it does not reach 0: over all 211 trees on 14 to 18 dots with v, spares, a stem and 3 to 5 different branches, counted in full, the fewest is 15.

If PD fails, my evidence says it will not be at a near-regular tree. Trees with few lines and three or more classes, such as the 12-dot one, are the place to keep looking.

## 6. UL with a leaf on the end

*Exhaustive.* One entry is one tree; every leaf is tried up to symmetry.

| dots | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|
| trees | 11 | 23 | 47 | 106 | 235 | 551 | 1,301 | 3,159 | 7,741 | 19,320 |
| **no good leaf** | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| some leaf is bad | 1 | 1 | 5 | 6 | 13 | 16 | 33 | 41 | 77 | 101 |

It also holds at 3 to 6 dots. The last row agrees with the write-up's "every leaf" row to 15. The column for 16 dots is new; its count of 101 is exact, since every leaf without a quick hit got a full search.

*Near misses.* The smallest share of good leaves is 1 in 3: a middle dot joined to hubs with 8, 3 and 1 leaves (16 dots) has one good leaf class of three. So I attacked with star-heavy trees.

| trees (T, repeats removed) | with a good leaf | refuted | undecided |
|---|---|---|---|
| all trees on 3 or 4 dots with leaves filled in as in §5, D = 4 to 12 | 860 of 862 | 0 | 2 |
| the same on 5 dots, D = 5, 6, 7 | 2,042 of 2,042 | 0 | 0 |
| the cubic, regular, caterpillar, stem and killer families of §5, to 30 dots | 2,002 of the 2,002 reached (2,660 listed) | 0 | 658 not reached |

The two undecided trees are paths of four heavy dots of degree 9 and 12.

## 7. Requested changes to the write-up

1. Corollary of §2: "serves all its leaves, up to symmetries of (L, v) that fix w, without using w".
2. Replace the last sentence of §2 by the true version in §3 above.
3. §5, twin leaves: add that P is kept only when symmetries fixing w suffice.
4. Definition of P: a true pair may not contain v.
5. Optionally state the lemma as (\*); it is shorter and says more.

## 8. Commands

```sh
cd tools/meet/referee/work_glue_B; export W=$PWD O=/tmp/glueB TREES=/tmp/glueB/trees KILL=$PWD/../../../../src/mine/universal.py; mkdir -p $O
for p in trees plines beam gluetest; do g++ -O3 -march=native -pthread -o $O/$p $p.cpp; done; cp attack.sh $O; cd $O
./gluetest 12; ./gluetest 30 1 3000; ./gluetest 60 2 500; ./gluetest 120 3 60; ./gluetest 200 4 10      # section 1
for n in $(seq 2 13); do ./trees $n r | ./plines -first > R$n; ./trees $n D | ./plines -first > D$n; done   # section 4; d1 for degree one less
for n in 14 15 16 17; do ./trees $n D | ./plines -first -max 30000 -rs 100 > D$n; python3 $W/check.py < D$n; done   # 17 dots: about 12 minutes
for n in $(seq 3 16); do ./trees $n l | ./plines -first -max 30000 -rs 30 > L$n; done                     # section 6
python3 $W/corollary.py 11 $O; python3 $W/remarks.py 9                                                      # sections 2, 3
python3 $W/fam.py reg 3 10 > f; ./attack.sh f 4 15; ./plines -first -max 60000000 -rs 30 -nofull < f.r        # section 5, any family
python3 $W/fam.py reg 3 7 | ./plines                                              # exact counts of P lines
python3 $W/fam.py skel 5 6 | python3 $W/ul.py > u; ./plines -one -first -max 400000 -rs 10 -nofull < u > u.p; python3 $W/ul.py -sum u.p
```

`plines` without `-first` and `-max` is exact. With `-rs R -max M -nofull` it stops after R random restarts and proves nothing when it finds nothing. `beam` never proves anything. How many of a large family are found depends on time; the table in §5 adds up several runs.
