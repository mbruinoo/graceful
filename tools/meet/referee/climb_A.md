# Referee A on src/blurred/CLIMB.md (31 Dec 2026)

**Verdict: stands, with small repairs (wording only).** No gap found in sections 1 to 5. The theorem
(at least min(n-1, ceil(10n/13)) different lengths, every tree) survived the attack. The new section 7 rule
(commit 148b7e4) is correct. Read with it: the two gluings and the leaf / 2-node-path numberings as written in
`notes/proofs/sevenths_B_31dec.md`. I did not read `box.cpp`, `best13.cpp`, `climb.py` or any writer program
(only the outputs `box.out`, `climb.out`).

## What was checked

| claim | how | result |
|---|---|---|
| section 2: good edge / sink node z / every branch irreducible | by hand | holds |
| 12 irreducible branches, 8 classes, (w, b, lost) | enumerated all rooted trees up to 8 nodes | 12; 10 shapes with w >= 3; table matches (classes s2 and A have two shapes each) |
| every depth free | all numberings of **each of the 10 shapes**, root colour high | all free |
| section 3: lengths M+d, unused W-S_j, catches | by hand; built on 4,000 random centre trees (up to 7 branches of random shape, plus paths and leaves, joined at z), bipartite and size re-measured | size >= W-lost+h+T(s)+t always |
| section 4: h >= c/3+m/4+G/2-5/2 | by hand; and on every mix of the box, with S_0 not counted | holds |
| section 5 arithmetic (coefficients, T(s) >= 20s/13 - 1/13) | by hand | holds |
| the box | second program | **211,725,040** mixes, **1,209** short, rows identical to `box.out` |
| short trees | every shape of every class, my fixed nesting order (no other orders tried, so a superset): 6,551 (mix,s,t), **8,395** trees, at most **212** nodes; own search, each numbering re-checked | all reach ceil(10n/13), bipartite |
| trees on 4-16 nodes | own generator and search | all 32,500 non-five trees reach ceil(10n/13) bipartitely; the five fall one short bipartitely (exhaustive) and are graceful (exhaustive) |
| section 7 rule | by hand; odd q < 1000 by program | lengths are exactly 1..(5q+1)/2 |
| section 7, "five 9-node trees" | all bipartite numberings of all 47 trees | five have best 7 |

The writer's 5,875 / 7,426 (after other orders) were not reproduced exactly: they depend on which orders were tried.
Trying 600 random orders per short mix, I get 5,273 / 6,659. This does not matter, since my 8,395 were all searched
without using any other order.

Controls: blocks made one number shorter in my box program gives about 96.7 million short mixes and breaks the hand
bound; the search does not find 6 lengths for the 7-node Y in a bipartite numbering (best 5).

Not checked: the 13-node tree with share exactly 10/13 (section 7), section 8, the random runs of section 6.

## Small repairs

1. Section 3, "size(H) = W - lost + h": it is **>=**. A branch with lost = 2 leaves a length free inside its own
   range, which a centre edge may also take. Only >= is used.
2. Sections 3 and 5: say whether S_0 = 0 (length W) counts. The box's h does **not** count it: `box.out`'s 1,209
   rows are reproduced only without it. With it (also valid) only 56 mixes are short. Leaving it out is safe.
3. Section 5: 679/156 is unexplained and larger than needed. The stated bounds give the sufficient line
   5/2 + 11/13 = 87/26 = 522/156. The stronger condition is still correct, and the box only gets bigger (the line 522
   gives the same 1,209 short mixes).
4. Sections 0 and 2: say that "every sub-branch" includes the branch itself (it is the far side of the edge at z,
   so it too is under 4 nodes or one of the five). Without that the count of 12 does not follow.
5. Section 6: the box now rests on two programs.
6. Section 7: the displayed rule gives z the number 2q, not 0 (reverse the colour blocks to use it in the second
   gluing). The first bullet's heading "exact family" is exact for the section 3 rule only, as the second bullet says.

## Rebuild

In [`work_climb/`](work_climb), with DIR a scratch folder: build `mybox.cpp` and `srch.cpp` into DIR;
`DIR/mybox > DIR/short.txt`; `python3 -I trees.py DIR`; `python3 -I recipe.py DIR` (writes `DIR/short_trees.txt`);
split that into `part_aa`..`part_ad` (`split -n r/4`), run `srch` on each into `out_part_a?`;
`python3 -I final.py DIR` (add `any` for random orders). A few minutes in all. No outputs are kept in the repository.
