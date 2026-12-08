<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Report: adding two leaves at once builds every tree up to 17 vertices from one edge

**Finding.** The move that grows a trapped leg is **D, double-leaf insertion**: put two new points on the rail at once and hang a new leaf on each. Every placement along the way is graceful.
- **D alone builds every tree on n ≤ 17 vertices** (48,629 trees at n = 17). It starts from one edge when n is even and from the path 0–2–1 when n is odd. **Observation, all trees n ≤ 17.**
- **On samples at 40–80 vertices, D alone builds almost everything from that one-edge or 0–2–1 start**, so no seed is needed. Counts of trees built (D alone, 16 trees per sample, 30 s cap per tree):

| sample | n = 30 | n = 40 | n = 50 | n = 80 | n = 100 |
|---|---|---|---|---|---|
| thin | 16 | 16 | 16 | – | 9 |
| uniform | – | 16 | – | – | – |
| leafy | – | – | 16 | 15 | – |

- Every witness was replayed independently by `verify.py`: 86,089 witnesses, 0 bad.

**Conjecture D.** Every tree can be built by D moves from one edge (n even) or from 0–2–1 (n odd). It implies the Graceful Tree Conjecture. Two web searches found nothing like it. The nearest things are the Hrnčiar–Haviar leaf transfers, which keep every label, and a 2026 blog post on "graceful moves" (extreme sprouts, leaf-pair transfers, no double insertion). Gallian's survey was not checked.

### The drawable criterion (Lemma IC2)
Insert new points at gaps g1 ≤ g2 (they may share a gap). Each old bracket stretches by the number of new points it straddles: 0, 1 or 2. Write that number for each length d = 1..m.
- **Criterion:** the stretched lengths are all different exactly when the word has the form `0^a (1 | 20)* 2^b`. A "20" is a bracket straddling both points overtaking the next length, which straddles neither.
- **New lengths:** the two free lengths are a+1 and m−b+2. The two new brackets must take exactly these.
- **Proof:** written by me, not refereed. Injectivity forbids the patterns "10", "21" and "2?0", and those force the form.
- **Status: Observation**, all placements m ≤ 7 (no mismatch in `brute.out`). It needs two referees before it can be called Proved.
- Lemma IC is the one-point case, with word `0^a 1^b`.

**Corollary (end gaps)** (proved here, not refereed): a D move with a point at gap 0 or m+1 is always two single-leaf insertions done one after the other. The data agree: every D step that cannot be split into two single insertions has both points at interior gaps.

### Why this frees the trapped leg
These are D-only builds of thin trees.
- The most common D step (694) hangs one leaf on the end vertex of the rail and one on a leg tip in the middle. These steps can be split into two single insertions.
- Next come 480 steps with both points inside the rail, each hanging on a leg tip in the middle.
- The steps that cannot be split are all interior–interior. Neither half alone stays graceful, but the two breaks cancel.
- Every one of the 113 hard trees at n = 15 needs at least one such step (331 of their 678 D steps). In the thin builds at 30–50 vertices, 15 or 16 builds out of 16 at each size need one.
- **Reading, not proved:** this is how a third long leg grows in the middle of the rail. Single-leaf insertion can only feed two legs, one at each end.

### Other candidates, all from one edge with single-leaf insertion L as well
"Hard" below means the 1,514 trees on n = 12–17 with no buildable placement (none can be built by L alone). Caps: 10 s per hard tree, 30 s per sample tree.

| moves | hard trees n = 12–17 | thin n = 30 | thin n = 40 |
|---|---|---|---|
| L only | 0 | 4 | 3 |
| L + subdivision | 1,509; 5 provably impossible | 0 (all hit the cap) | 0 (all hit the cap) |
| L + pendant 2-path | 1,514 | 14; 2 provably impossible | 10; 6 provably impossible |
| L + D | 1,514 | 16 | 16 |

"Provably impossible" means the search finished: no build exists with those moves.

L + D at larger sizes (out of 16 unless stated):
- thin 50: 16; thin 100: 12; leafy 50: 16; leafy 80: 13.
- uniform 40: 16, and 16 of 16 on the earlier 40-vertex sample from the large-tree study (`../large2/`), where L alone found 5.
- All 19 trees from that study that no seed of 12 vertices or fewer could build.
- **Uniform 100: 1 of 16.** This is the search's limit, not the move's: generating the moves costs O(m³) per search step.

### Dead ends (kept)
- **Subdividing an edge with the new point inside its bracket never works.** Status: Observation, m ≤ 7, with a hand proof. Outside the bracket the exact rule is: the two free lengths must be a and a+d (Observation, m ≤ 7). As a search move, subdivision blows up.
- **Pendant 2-path** is weaker than D.
- **"Double conveyor"** (after a D move, feed the same two new leaves again with one D) works only sometimes, so D has no analogue of the conveyor Lemma C. For m ≤ 6 it worked in 2,064 of 4,652 two-gap D moves and 103 of 1,974 same-gap ones.
- **Not tried:** candidates (b) and (c). D made them unnecessary.

### Next steps
- Look for a class of placements that is closed under D and contains a placement of every tree, as the conveyor did for single-leaf insertion. The "20" tiles of IC2 are where the new freedom lives.
- Write a faster finder (incremental hole bookkeeping) to test Conjecture D at 100 vertices.

### Files
Everything is in `/home/user/graceful/src/attack2/explore/legmove/`. Nothing was committed or pushed.

- **Rebuild:** `run.sh` reruns everything.
- **Expectations:** `EXPECTED.txt`, written before each run, with outcomes marked RIGHT or WRONG (E1–E10).
- **Code:** `lfind.cpp` (finder with moves L, S, P, D), `verify.py`, `brute.py`, `dconv.py`, `dstats.py`, `dnew.py`, `draw.py`, `par.sh`.
- **Outputs:** `brute.out`, `dconv.out`, `verify.out`, `summary.out`, `dstats_LD.out`, `dstats_D.out`, `dnew.out`, `h*_*.out`, `samples/*.out`.
- **Drawings:**
  - `draw_m12_1_D.out`: the first tree with no buildable placement (n = 12), built by 5 D moves.
  - `draw_thin30_11_D.out`: drawing C from the large-tree study, now built from one edge by 14 D moves with no seed.
- **Do not commit:** `all*.txt` and `all*_D.out` are raw logs of about 30 MB, and `lfind` is a compiled binary.
- **REPORT.md:** the brief asked for one, but the tool refused to let me write it, so this message is the report. The coordinator may want to save it as `REPORT.md`.

After the container restart, the finder's memo of dead states is capped at 1M states (it was 4M), to avoid the out-of-memory kill seen at n = 80–100.

Sources: [arXiv math/0503484](https://arxiv.org/abs/math/0503484v5), [arXiv 1403.1564](https://arxiv.org/pdf/1403.1564.pdf), [Graceful Graph Moves blog](https://prideout.net/blog/graceful-moves/graceful-moves-20260601-a.md), [dergipark article](https://dergipark.org.tr/en/download/article-file/892672), [MathWorld: Graceful Tree Theorem](https://mathworld.wolfram.com/GracefulTreeTheorem.html)
