# Referee A: the gluing lemma, and an attack on PD and UL-leaf

**Result.** The gluing lemma holds for all sizes. The corollary drawn from it needs one more word (symmetries must fix w too), and one remark beside it is **false** at 5 dots: a spider rooted at its centre *does* split at a dot of a leg when all its other legs are single edges.
Neither candidate broke. **PD** has no counterexample among all trees on 5 to 17 dots, and **UL-leaf** none among all trees on 6 to 16 dots (the worker had 15). No tree built to hurt them refutes either.
The trees I expected to kill PD, those with as many different leaf classes as fit, have a *growing* number of good lines: 2, 7, 11, 24, 43, about 91 at 6, 8, 10, 12, 14, 16 dots (§3, being written).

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

