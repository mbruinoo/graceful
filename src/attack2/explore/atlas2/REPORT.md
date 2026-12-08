<!-- Helper hand-back, saved verbatim by the coordinator. -->

Atlas of LD-buildable placements: every vertex, every pair and every leaf can be served at every tree size checked; only label 0 fails

**Main finding.** I built the full LD closure up to m = 13 (n ≤ 14 vertices) and every graceful placement up to m = 12. Every universal statement asked for in item 2 holds for every tree n ≤ 14, except "every vertex can sit at label 0". They also hold inside the **D-only** class. So the induction hypothesis was not narrowed by a counterexample in this range. The first walls appear only in the stronger single-placement and every-member forms, listed below. Status of every claim below: **Observation**, with the bound stated. Nothing here is proved, and I did no literature search.

### 1. Atlas: forward closure from 0-1, 0-2-1 and 2-0-1
| m | graceful | LD | L-reachable | D-reachable | mixed (neither alone) |
|---|---|---|---|---|---|
| 6 | 164 | 162 | 76 | 156 | 6 |
| 7 | 752 | 698 | 224 | 612 | 86 |
| 8 | 4,020 | 3,308 | 694 | 3,060 | 248 |
| 9 | 23,576 | 16,256 | 2,148 | 13,842 | 2,414 |
| 10 | 155,632 | 84,896 | 6,826 | 75,556 | 9,340 |
| 11 | 1,112,032 | 452,586 | 21,580 | 374,440 | 78,146 |
| 12 | 8,733,628 | 2,504,156 | 69,270 | 2,149,108 | 355,048 |
| 13 | – | 13,964,202 | 221,404 | 11,232,192 | – |

- **Coverage of all placements.** LD is every graceful placement for m ≤ 5. After that it is 98.8, 92.8, 82.3, 69.0, 54.5, 40.7 and 28.7% at m = 6..12.
- **Every tree is covered.** Every tree n ≤ 14 has LD placements and D-only placements. L alone misses 4, 11 and 37 trees at n = 12, 13, 14.
- **L-only counts match the README** (1, 2, 4, 10, …, 221,404).
- **Checks.**
  - A brute-force closure that inserts points and tests gracefulness directly matches all placements and their L/D flags for m ≤ 9.
  - Every stored field matches a Python recomputation: receivers, D moves, removable leaves and pairs, and the canonical map. That is 20,483 placements with 0 mismatches.
- **Cost.** Generating m = 13 takes under 20 s; the per-placement analysis is the cost (about 4.5 min at m = 13). m = 14 would be about 78M placements and over 30 minutes of analysis, so I stopped at 13.

### 2. What is always available (class LD, every tree n ≤ 14; the same holds in the D-only class)
- **(a) Labels 0 and m.** "Every vertex at label 0" fails first at **n = 6**: tree 0-1 0-4 1-2 1-3 4-5, vertex 0 (degree 2, next to the degree-3 vertex and to the vertex carrying leaf 5).
  - It fails for all graceful placements too, so it is not a buildability artefact; this is the 0-rotatable question the README credits to Van Bussel.
  - Trees failing in LD: 1, 1, 3, 3, 6, 7, 13, 14, 22 at n = 6..14. Over all graceful placements: 1, 1, 3, 3, 4, 5, 9, 9 (n ≤ 13).
  - **Refined statement that holds:** every vertex of degree ≥ 3, and every vertex with a leaf neighbour, sits at 0 in some LD placement, n ≤ 14. Every vertex that never sits at 0 is a leaf, or a degree-2 vertex with no leaf neighbour.
  - LD loses label-0 positions that some graceful placement has from n = 10. First case: tree 0-1 0-8 1-2 … 1-7 8-9, vertex 0, which has exactly one graceful placement with it at 0.
  - Label m gives the same sets as label 0: the moves and seeds are symmetric under z → m−z.
- **(b) Receivers.** Each statement below holds for every tree n ≤ 14 in some LD placement:
  - every vertex is an L receiver;
  - every vertex is one end of a D pair;
  - every pair u < v is a D pair;
  - every vertex can take both D leaves at once (pair v = v).
  - These are not tight: each vertex orbit receives in at least about 86% of its tree's LD placements, and each pair orbit is a D pair in at least about 11%.
- **(c) Removal.** Each statement below holds for every tree n ≤ 14:
  - every leaf is removable to a graceful placement, and to an LD-buildable one;
  - every leaf pair is jointly removable, again to graceful and to LD-buildable.
- **(d) The universal statements:** "every T, every v: v receives by L or as one end of a D pair" and the pair version **never fail for n ≤ 14**, in LD and in D-only.
- **Where L alone fails (for contrast).** The first failures inside the L-only class:
  - every vertex an L receiver, every pair a D pair: n = 8, tree 0-1 0-4 0-6 1-2 1-3 4-5 6-7, vertices 5 and 7;
  - pair v = v: n = 9;
  - leaf removal and leaf-pair removal: n = 9;
  - every vertex a receiver of either kind: n = 14.

### 3. Stronger statements: where the walls are
- **Holds, n ≤ 14 (LD and D-only):** every tree has one placement in which every vertex is an L-or-D receiver. Call this set of placements U.
- **Holds, n ≤ 13 (hereditary versions of U):**
  - H1: for every tree and every leaf l, some placement in U has l removable with the remainder still in U.
  - H2: the same for every leaf pair.
- **Fails:**
  - "Every vertex is a receiver in every LD placement" fails at m = 6: 0-5 0-6 1-4 2-6 3-4 4-6, label 2.
  - "One placement with every leaf removable" fails at n = 7, spider 2,2,2.
  - "One placement with every pair a D pair" fails at n = 6.
  - "Every vertex an L receiver in one placement" fails at n = 4.
  - H4, "from every placement in U, every vertex has a move whose child is in U", fails at m = 7: 12 of 688 placements, first 0-1 0-3 0-4 0-6 0-7 2-7 5-7 with the leaf at label 3. The failing share grows: 1.7, 2.8, 5.4, 11.5% at m = 7..10.

**Candidate hypothesis.** "Every pair (u, v), u = v allowed, of every tree is a D pair in some D-buildable placement." It implies D-buildability of every tree by induction, so it implies the Graceful Tree Conjecture. It holds for n ≤ 14 and no counterexample was found. The H1/H2 property of U is the most self-sustaining class seen; it is also unbroken at n ≤ 13.

### 4. Query tool: `atlasq.py`
Its docstring documents every field.
```python
import sys; sys.path.insert(0, '/home/user/graceful/src/attack2/explore/atlas2'); import atlasq
A = atlasq.Atlas('/home/user/graceful/src/attack2/explore/atlas2/data_ld')   # LD only, m<=13; or data_g (all graceful, m<=12)
for T in A.trees(9):                          # T.edges, T.vorb, T.counts, T.sets[cls][...], T.counts_by[cls][...], T.pair_orbit(u,v)
    for P in A.placements(9, tree=T.id, cls='LD'):   # cls: 'LD', 'L', 'D', 'mixed', 'G'
        P.edges, P.tag, P.vert(z), P.label(v), P.gaps, P.Lmoves, P.Dmoves, P.receivers, P.Dreceivers, P.removable, P.removableB, P.removable_pairs(buildable=True), P.draw()
```
- **What is stored.** Per placement, the stored fields come from C++ as masks: receivers, D receivers, removable leaves, and leaves removable to an LD-buildable placement. `Dmoves`, `gaps` and `removable_pairs` are recomputed in Python.
- **Speed.** Iterating in Python is fine up to m ≈ 10–11. For m = 12–13, filter with numpy on `A.records(m)` first.
- **Per-tree sets.** `T.sets` holds the orbit-closed vertex and pair sets per class: zero, Lrecv, Drecv, rem, remB, Dpair, remPair, remPairB.
- **Command line:** `python3 atlasq.py DATA m [tree_id]`.

### Files
Everything is in `/home/user/graceful/src/attack2/explore/atlas2/`. Nothing was committed.
- **Code:** `atlas.cpp`; `atlasq.py`; check scripts `universal.py`, `describe.py`, `tight.py`, `single.py`, `zero.py`, `hered.py`, `hered2.py`; verifiers `verify_closure.py`, `verify_fields.py`.
- **Rebuild:** `run.sh` reruns everything (about 20 minutes).
- **Expectations:** `EXPECTED.txt`, X1–X9, each with its RIGHT/WRONG outcome. I was wrong that pair statements would fail early, and wrong about LD's share of all graceful placements.
- **Outputs:** `universal_g12.out`, `universal_ld13.out`, `describe_*.out`, `tight_g12.out`, `single_ld13.out`, `zero_*.out`, `hered_ld12.out`, `hered2_ld10.out`, `run_*.log`.
- **Do not commit:** about 1.1 GB in all. Everything in `data_ld/` (686 MB) and `data_g/` (396 MB), in particular `m10`–`m13` `.bin` and `trees10`–`trees13` `.txt` (each over 1 MB, up to 559 MB), plus the binary `atlas` and `__pycache__/`.
