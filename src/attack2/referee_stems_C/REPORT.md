<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee C report: `src/attack2/explore/k3/REPORT.md` (S(3,2,M), m = 3M+6)

**Bottom line: I found no gap in any of the four claims.** I checked each argument by hand, line by line, for general M, and paid particular attention to M = 2, 3, 4 and the boundary indices. I also wrote my own checker and my own exhaustive search from the definition, without reusing the repo's code. Every program result agrees with the report.

My code is in `/home/user/graceful/src/attack2/referee_stems_C/`:
- `rules_check.py`: builds Rule U and Rule E for a given M and checks them from the definition. It checks the shape (3 stems, M leaves each), that the labels are a bijection onto 0..m, that the lengths are 1..m once each, the growth order (first edge 0–m, every later edge has exactly one endpoint already seen), and the number of runs after every step.
- `s32ref.cpp`: an exhaustive longest-first growth search over all placements, with leaves of one hub placed in a fixed order and stems labelled (divide by 6 to count up to automorphism). Adding the `nat` argument restricts it to completions of the natural opening.
- `endgame.py`: an independent solver for the §5 end game, over every k for each M.
- `full678.log`: the run log for M = 6, 7, 8.

Nothing was committed.

### (1) Rule U is a growth placement for every M ≥ 2: NO GAP FOUND
**By hand:**
- Leaf counts: hub 2 has (M−1) + 1 leaves, hub 3 has 1 + (M−2) + 1, hub 4 has M.
- Labels: 0..4, then 5..2M+3 split odd to hub 4 and even to hub 2, then B's block 2M+4..3M+1, then 3M+2..3M+6. This is a bijection.
- The eight long edges m..m−7 are as stated, and each adds a new vertex next to one already met.
- Leaf lengths: hub 4 gives the odd lengths 1..2M−1, hub 2 gives the even lengths 4..2M, and hub 3 gives 2 and 2M+1..3M−2. Together these are 1..m−8, each once.
- Growth order: all three hubs are met by length m−7, and each leaf appears in only one edge.
- M = 2: B's block is empty and the ranges degenerate correctly (labels 0..12 = {0, 1, 2, 3, 4, 5, 7 | 6, 8 | 10 | 9, 11, 12}).
- M = 1 fails exactly as stated: the block would have −1 leaves.

**By program:** valid for every M = 2..300. The largest number of runs is exactly 3 for every M; the report says "never more than 3", which is accurate. M = 1 is rejected (wrong leaf count).

### (2) Rule E, every even M ≥ 2, one run at every step: NO GAP FOUND
**By hand:**
- With x = M/2 + 2, the labels are a bijection.
- The lengths m..m−M+2, m−M+1, m−M, m−M−1, m−M−2 (= 2M+4), 2M+3, 2M+2..M+3, M+2 and 1..M+1 cover 1..m. In the last range, hub M+4 skips length M+4−x = x, and hub 0 supplies length x.
- One run: every step takes either the top or the bottom free cell. At length x, hub 0 fills cell x, which is exactly the cell hub M+4 would have filled at that length. So the fill stays bottom-up and the free cells stay one interval.
- M = 2 (x = 3) and M = 4 checked explicitly.

**By program:** every even M = 2..300 is valid with 1 run throughout. As expected, every odd M fails (at M = 3, a length is repeated).

**By search:** for M = 2, 4, 6, 8 there are 12 labelled one-run placements, which is 2 up to automorphism, i.e. one mirror pair. This is consistent with "only one-run placement up to mirror". I did not confirm that this pair is Rule E itself.

**Wording:**
- "This is where the parity enters" shows only that this particular construction needs M even. The report says this correctly: "odd M needs three runs" is labelled an Observation.
- The one-run step ("The free cells stay one interval at every step") is stated in one line, without the top/bottom explanation. It is correct, but a reader has to rebuild that explanation.

### (3) Parity lemma and its consequences: NO GAP FOUND
**The lemma.** Since |u−v| ≡ u+v (mod 2):
- the sum of the lengths is congruent to Σ deg(v)·f(v);
- both the lengths and the labels sum to m(m+1)/2.

So Σ (deg v − 1)·f(v) is even, and deg v − 1 is odd exactly when deg v is even. This is correct for any graceful labelling, not only growth placements.

**Degrees in S(3,2,M):** centre 3, mids 2, hubs M+1, leaves 1. So:
- M even: the even-degree vertices are the mids only, so the three mid labels sum to an even number. Also m is even, so mids at m and m−1 force the third mid to be odd. This rules out m−2 and m−4, which matches the gaps in §2.
- M odd: the even-degree vertices are the mids and hubs, so their labels sum to an even number. This includes M = 1.

**Wording:** the report says it "did not check the exact citation". Under CLAUDE.md, the lemma should not be called Classical until a citation is found.

### (4) The natural opening extends only at M = 3: NO GAP FOUND
I checked every forced and dead step by hand:
- **Forced start.** After hub 0 and its top M leaves, the mid must be at m−M, the centre at 1, and P at m−M−1: at each of these lengths the only seen vertex with an unseen neighbour is the one used. In the sub-puzzle, length t−1 gives only two options, h1 = 1 or y = t−1.
- **Case h1 = 1.** The placements are forced to "j top leaves, then y = t−2−j". At the next length L = t−3−j:
  - h1+L = y is used;
  - y−L = 1 is used;
  - y+L = 2t−5−2j is above the top free cell y+1, because 2M > j. When j = M it equals t−1, which is used.
  - Dead, as claimed.
- **Case y = t−1.**
  - If h1 = 2: at length t−3 the only target, y−L = 2, is used. Dead.
  - So h2 = 1. Then h2 places k leaves on top and h1 lands at k+3. If k = M, h1 would land on h2's last leaf (t−1−M = M+3), so k ≤ M−1.
  - Count check: the remaining lengths 1..2M−k match the free cells, (d−1) + s = 2M−k with s = 2M−1−2k.
- **Peeling.**
  - The top cell is out of reach of hub 1, since d+s exceeds the largest remaining length d+s−1. So it must go to q at length s.
  - When s ≥ d, the lengths s+1..s+d−1 cannot use q (q−L ≤ 0, q+L is too high). They go to hub 1 at cells s+2..s+d, all of which lie in the right block.
  - The remaining configuration has the same shape, with s replaced by s−d.
  - s = d−1: at length d, hub 1 hits q. Dead.
  - 1 ≤ s ≤ d−2: length d is unreachable. Dead.
  - Hence d | s, which is equivalent to d | 2M+3 (since s + 2d = 2M+3), with e ≥ 3 because s ≥ 1.
- **Count.** h1 (at q) gets (e−2) + (at most d−1) leaves. Setting this ≥ M gives (d−2)(e−2) ≤ 1, and d, e are odd and at least 3, so d = e = 3, M = 3, k = 1.

**By program:**
- `s32ref M nat` (exhaustive completions of the natural opening): 0 for M = 1, 2, and 4..40; 2 labelled completions, i.e. 1 up to automorphism, at M = 3.
- `endgame.py`, M ≤ 13:
  - the end game is solvable, ignoring leaf counts, exactly when (k+2) | (2M+3) with quotient at least 3 (no mismatch);
  - with the counts, it is solvable only at M = 3, k = 1;
  - the largest number of leaves the hub at q can receive equals d+e−3, matching the bound.

**Wording:** "the natural opening" is a definition that includes the forced steps (mid at m−M, centre at 1). That is fine, since those steps are forced.

### Side checks of §1–2 tables (my own search)
For M = 1..8, my counts up to automorphism match the report: 8, 22, 108, 154, 644, 1470, 4110, 14816. So do all opening-class counts. The fewest runs are 2 at M = 1, 1 at even M and 3 at odd M (3, 5, 7). The natural opening (j = M) occurs only at M = 3, once up to automorphism.

I did not check the C(2M−3, M−2) Observation or the counts for M = 9..11.

### Overstatement
None of substance. The report correctly avoids "Proved", and it notes that the literature on graceful diameter-6 lobsters was not checked. That literature check is still needed before any novelty claim.
