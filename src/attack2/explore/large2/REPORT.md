<!-- Helper hand-back, saved verbatim by the coordinator. -->

Report: buildable placements at 25–80 vertices, from random samples

Everything is in `/home/user/graceful/src/attack2/explore/large2/`, with `run.sh` and `EXPECTED.txt` (expectations written before each run, wrong ones marked). Nothing was committed or pushed.

**Status:** everything below is an **Observation** on random samples. "Not found" means the search ran out of time. It never means the tree is impossible. The one exception is "exhausted": there the memoised search finished, so the computer checked that no buildable placement exists from a single edge.

### Findings

1. **A big leafy build is one conveyor walking the tree.** The typical build at 40–50 vertices has three parts:
   - a short caterpillar seed of about 6–25 vertices, made by end insertions;
   - then one long conveyor run of 20–42 insertions, with its gap near the start of the rail (about 0.1–0.6 of the way along);
   - and that run walks the skeleton from one end to the other. The number "sweep" in `buildstats.out` is the correlation between when a vertex is inserted and its distance from the start edge. It is typically 0.6–0.98.

   The mechanism, read off the drawings:
   - the receiver is fed all its own leaves; those leaves and its next inner neighbour drop into the queue on the other side of the gap;
   - the side switches, and that inner neighbour becomes the receiver.

   So inner vertices land alternately left and right of the gap, as in a zigzag deal, and leaves pile up beside the gap.

   A second run, when there is one, is a mop-up. It sits near the middle of the rail and finishes the vertices the first conveyor passed before they were complete. Shown in drawing B (steps 39–48 refeed J, I, L, K).

   Runs of length 1 also appear: a single interior insertion that repairs the seed before the real conveyor starts.

2. **Number of runs (residue a).**
   - At n = 25 and 30, every sampled leafy tree was built with 0 or 1 run, plus one tree with 2.
   - At n = 40–80, when the skeleton has at most 9 inner vertices, the least runs found are 0 or 1 for 25 of 31 trees, 2 for 4, and 4 and 7 once each.
   - With 10–16 inner vertices: 1, 2, 3 and 4 runs found (4, 3, 3 and 2 trees).
   - Four runs were found (n = 50, 80), but these are upper bounds only. Counts of 5–13 come from the fallback search with no run limit and are poor bounds.
   - So I cannot say whether 4 or more is really needed. What drives difficulty is the number of inner vertices, not n.

3. **The finder fails on leafy trees with at least 17 inner vertices** (each inner vertex then has only 1–2 leaves): 12 of 17 such trees were not found, even with 4 independent restarts of 30 s each. This does not count against Conjecture L. The conveyor-limited search simply explodes once the skeleton is large.

4. **Thin trees.** Most sampled thin trees have no buildable placement from a single edge, and this was decided exactly ("exhausted", in under 0.2 s): 8, 12 and 13 of 16 at n = 25, 30, 40.

5. **Smallest seed (residue b) creeps up clearly.**
   - Seeds tried, in order: P5, P6, P7, two forks, P8, the spider with legs 1, 1, 5, P9, then every stuck labelling of P10, P11 and P12 (78, 216 and 490 of them).
   - Thin trees: of 33 not built from an edge, 21 were built from a seed and 12 not found. Seeds used: P5 ×4, P6 ×4, P8 ×2, P9 ×4, P10 ×2, P11 ×3, P12 ×4.
   - Uniform random trees: of 25 not built from an edge, 18 were built from a seed. Seeds used: P5 ×2, P6 ×4, P7 ×3, P9 ×6, P11 ×1.
   - At n = 15 the largest seed needed was 8 vertices; here, seeds of 11–12 vertices are common by n = 30–40.
   - In the seeded thin builds, after the seed come almost only end insertions: the long bare legs are grafted at labels 0 and m.
   - **My reading, not proved:** only two legs can be grown at the two ends, so every other leg, up to where the legs meet, has to sit inside the seed. That would make the seed size grow with leg length when there are three or more long legs.

### Tables (cap 30 s per tree per search, 4 processes)

**Leafy trees.** Sampling: the number of inner vertices k is uniform in 2..n/2; the skeleton is a random labelled tree on k vertices (from a Prüfer code); the leaf counts are a uniform random way of splitting n−k into k positive parts. The best of the first pass and the retries is shown (`leafy_summary.out`).

| n | trees | found | least runs found |
|---|---|---|---|
| 25 | 24 | 24 | 0:7, 1:17 |
| 30 | 24 | 24 | 0:3, 1:20, 2:1 |
| 40 | 24 | 22 | 0:5, 1:10, 2:4, 3:1, 5:1, 7:1 |
| 50 | 24 | 18 | 0:4, 1:6, 2:2, 3:3, 4:1, 10:1, 13:1 |
| 80 | 12 | 8 | 0:4, 2:1, 4:2, 7:1 |

**General trees from a single edge**, 16 trees each. "Uniform" means uniform random labelled trees from a Prüfer code. "Thin" means 3–6 leaves: a bare path plus further bare paths hung at random vertices.

| family | n | found | exhausted (no buildable placement) | unresolved |
|---|---|---|---|---|
| uniform | 25 | 9 | 7 | 0 |
| uniform | 30 | 9 | 6 | 1 |
| uniform | 40 | 5 | 1 | 10 |
| thin | 25 | 8 | 8 | 0 |
| thin | 30 | 4 | 12 | 0 |
| thin | 40 | 3 | 13 | 0 |

Seed results: `samples/noedge_seed.out` (P5–P9) and `samples/noseed_big.out` (P10–P12). 19 trees remain with no seed found: 9 uniform at n = 40, 2 thin at 30, 8 thin at 40.

### Drawn builds

On the rail, labels run left to right. Capital letters are inner vertices (lower case while they still lack children), `.` is a leaf, `|` is the conveyor gap. The move column shows `a` or `b` (feed the left or right receiver), or `B`/`T` (end insertion).

**Drawing A** (`draw_leafy50_21.out`): n = 50, skeleton path A–C–D–E–F–H plus pendant vertices B and G, one run.

```
  6 T r0  B  B.a.....                         seed: caterpillar on 8 vertices
 10 b r1  A  B..c.|.A.....                    A fed right; its child C drops in on the left
 14 a r1  C  B..C.|.d...A.....                C fed left; D drops in on the right
 21 b r1  D  B..C......e.|.D...A.....
 27 a r1  E  B..C......E.|gf.....D...A.....
 36 b r1  F  B..C......E........h.|gF.....D...A.....
 37 a r1  H  B..C......E........H.|.gF.....D...A.....
 48 b r1  G  B..C......E........H............|.GF.....D...A.....
```

**Drawing B** (`draw_leafy50_9.out`): n = 50, 13 inner vertices, two runs. Run 2 starts at step 39 and refeeds J, I, L, K, the vertices run 1 left incomplete.

**Drawing C** (`draw_thin30_11.out`): a thin tree that has no buildable placement from an edge. It starts from a 9-vertex stuck path seed, makes one interior insertion, then 20 alternating end insertions.

### Validation of the finder (`wfind.cpp`)

It is a randomised depth-first search with restarts, a time cap and memory of dead states. Each new point is mapped into the target tree as it is created. The run count is the README's definition (end insertions commuted to the front), and the search lowers it with run-limited searches.

- It reproduces the exact least run counts of `leafy3/cv16..cv20.out` for every one of the 25,939 leafy trees, in at most 0.33 s each.
- It finds all of a 2,000-tree sample of buildable 17-vertex trees.
- It proves non-buildable (search finished) all 998 trees on 17 vertices with no buildable placement.
- In seed mode it matches the exact smallest seed on 24 of the 15-vertex hard trees.
- Every witness reported is replayed independently by `verify.py`: 0 bad.

### Dead ends (kept)

- Tuning the move weights, putting end insertions first, and a one-step look-ahead counting "stranded" vertices changed nothing systematic (`tune_*.out`, `hk*.out`, `hla*.out`).
- Large-skeleton leafy trees are still out of reach of this search.
- Not done: star skeletons S1;3^k at larger k, because the parallel study in `../large/` covers them; and drawings at 80–100 vertices.

### Files

In `/home/user/graceful/src/attack2/explore/large2/`:
- **Code:** `wfind.cpp`, `verify.py`, `gen_large.py`, `stuckpaths.py`, `stuckbig.py`, `describe.py`, `draw.py`, `summary.py`, `cmp.py`, `par.sh`, `retry.sh`
- **Seed lists:** `seeds.txt`, `seeds_big.txt`
- **Outputs:** `samples/*.out`, `leafy_summary.out`, `buildstats.out`, `draw_*.out`, `v16..v20.out`, `vm17.out`, `vg17.out`, `h15a.out`

The compiled binary `wfind` is in the directory and should not be committed.
