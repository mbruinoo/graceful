<!-- Helper hand-back, 5 Dec 2026, saved verbatim by the coordinator. Not refereed. -->

## Long stems S(K,A,M) for A = 3 and A = 4: results

The opening from unit 1 works in every cell of the K = 2..6, M = 1..6 grid for A = 3 and A = 4 except one: **S(3,3,2) has none**. Two more cells, S(6,3,6) and S(6,4,6), are undecided because they hit the time limit. The main finding is that the opening question reduces to a smaller tree:

> the opening works for S(K,A,M) ⟺ S(K-1,A,M) has a growth placement with its centre at label 0.

**REPORT.md was not written.** The harness refused to let me create report files, so the full report text is in this message. Please paste it into `src/attack2/explore/longstems/REPORT.md` if you want it on disk.

**Files in `/home/user/graceful/src/attack2/explore/longstems/`** (nothing committed):
- `stemsearch.cpp`: complete depth-first search with a node cap. Children of one vertex that have isomorphic subtrees are tried only once. Modes:
  - `open` is the unit-1 opening.
  - `open<P>` puts only P leaves on top before the walk.
  - `e<t>` has no opening; the first edge comes from edge orbit t, and `e0` means the centre is at 0.
  - `BLOCK=1` makes each hub's leaves one solid block of cells.
  - The `all` argument counts solutions, and an optional count prints that many.
- `check.py`: an independent checker that shares no code with `stemsearch.cpp`. `sol FILE` verifies every SOL line. `brute K A M centre0|open` is a plain search with no symmetry reduction.
- `families.py`: the closed forms (section 4), checked up to M = 100.
- `grid.sh`: runs the K = 2..6, M = 1..6 table.
- Logs: `grid_A3.txt`, `grid_A4.txt`, `big_K6.txt`, `e0_J4_big.txt`. All 61 SOL lines in them pass `check.py`.

As a sanity check, `stemsearch K 2 M open` matches unit 1's `stem2b.py`: for K = 3 only M = 3 is found, and for K = 4, M = 1..4 are all found.

### 1. Reduction (Proved, in this notebook's sense: argument written, not refereed)

- **The walk is forced.** After the leaves are placed, only the last vertex of the walk has an unplaced neighbour. Of its two candidates x ± L, one is off the line or already taken. So the walk is: v_{A-1} at m-M, then 1, then m-M-1, then 2, and so on. The centre ends at 1 (A = 2), m-M-1 (A = 3) or 2 (A = 4).
- **What is left is one interval.** The free cells form a single interval of N = (K-1)(A+M) cells, with the centre on the cell just past one end of it. The lengths left are 1..N, and only the centre has unplaced neighbours.
- **So it is the smaller tree.** Shifting the cells (and reflecting them when the centre is above the interval) turns the rest into exactly a growth placement of S(K-1,A,M) with the centre at 0. The converse also holds.
- **Agreement with the data.** The node counts of `open` on S(K,A,M) and of `e0` on S(K-1,A,M) differ by exactly 1 (for example 765 and 764).

### 2. Found / none tables (opening with all leaves on top; node counts in brackets; cap 2e8)

**A = 3**

| K \ M | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 2 | found (5) | found (6) | found (7) | found (8) | found (9) | found (10) |
| 3 | found (18) | **none (33)** | found (51) | found (60) | found (97) | found (68) |
| 4 | found (99) | found (359) | found (765) | found (2589) | found (9209) | found (33132) |
| 5 | found (33) | found (535) | found (4674) | found (3.4e5) | found (2.65e6) | found (6.26e7) |
| 6 | found (50) | found (7512) | found (3.7e5) | found (1.2e7) | found (1.48e9) | **undecided** |

**A = 4**

| K \ M | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 2 | found (6) | found (7) | found (8) | found (9) | found (10) | found (11) |
| 3 | found (23) | found (33) | found (41) | found (50) | found (64) | found (48) |
| 4 | found (212) | found (91) | found (391) | found (1095) | found (4331) | found (14548) |
| 5 | found (77) | found (316) | found (4091) | found (56950) | found (6.9e5) | found (7.5e6) |
| 6 | found (265) | found (10378) | found (7.2e5) | found (3.5e7) | found (1.74e9) | **undecided** |

- **Undecided cells.** S(6,3,6) and S(6,4,6) ran four at a time and were stopped by a 650-second timeout (roughly 3e9 nodes) without a result. By the reduction they are the questions "S(5,3,6) and S(5,4,6) with the centre at 0".
- **Wider K = 3, A = 3 run.** M = 2 is the only none for M = 1..16.
- **The none is genuine.** `check.py brute 3 3 2 open` (no symmetry reduction) also gives 0.

### 3. Searches without the opening

- **S(3,3,2) does have growth placements:** 70 classes up to local symmetry. Sorted by the edge that carries length 15:

  | First edge | Classes |
  |---|---|
  | centre – v1 (centre at 0) | 29 |
  | v1 – v2 | 27 |
  | v2 – hub | 7 |
  | hub – leaf | 7 |

- **A hub at 0 is fine.** For example: centre 13; stems (1 14 0 ; 11 15), (3 10 5 ; 2 9), (4 12 6 ; 7 8). What fails is putting both leaves on top before the walk.
- **Variant `open<P>` for K = 3, M ≤ 6.**
  - A = 3: every P works except (M = 2, P = 2).
  - A = 5: P = M fails for M ≤ 5; every P < M works.
  - A = 2: P = M fails except at M = 3, and P = 0 fails for M ≤ 2.
  - So "one leaf on top, then walk" (P = 1) fails only at M = 1 for A = 2 and A = 5, where P = 1 is the same as the full opening.
- **The K = 3 row in general** (S(2,A,M) with the centre at 0, all solutions counted, M ≤ 12; Observation):

  | A | none for M in | found for M in |
  |---|---|---|
  | 1 | – | 1..12 |
  | 2 | 1, 2, 4..12 | 3 (matches unit 1) |
  | 3 | 2 | 1, 3..12 |
  | 4 | – | 1..12 |
  | 5 | 1..5 | 6..12 |
  | 6 | 1..3 | 4..12 |
  | 7 | 1..4 | 5..12 |
  | 8 | 1..5 | 6..12 |

### 4. Obstructions

**Parity identity (classical counting).**
- **Derivation.** For any graceful labelling of a tree on labels 0..m, the edge lengths sum to 1 + … + m = m(m+1)/2. Mod 2, |x − y| ≡ x + y, so Σ_v deg(v)·f(v) ≡ m(m+1)/2. Since the labels are exactly 0..m, Σ_v f(v) = m(m+1)/2 as well. Subtracting gives Σ_v (deg(v) − 1)·f(v) ≡ 0. So **the labels on even-degree vertices sum to an even number.**
- **In S(K,A,M).** That means the path vertices, plus the hubs when M is odd, plus the centre when K is even.
- **It decides nothing here.** With this opening only stem 0's path and the centre are fixed. Every other stem has at least 2 free path vertices, so the condition is one easily satisfied constraint. It does not predict the S(3,3,2) none, and I found no other counting obstruction.

**S(2,3,2) has no growth placement with the centre at 0, so the opening fails for S(3,3,2).** Proved by finite case analysis, written out below and checkable by hand (awaiting referees). Both programs agree.
- **Setup.** Labels 0..10. Stems c–a1–a2–H and c–b1–b2–G, where H and G each have 2 leaves. The centre c is at 0, and length 10 puts a1 at 10. At each length, every move x ± L from a placed vertex with a free neighbour is listed.
- **Case A, L = 9: b1 = 9.**
  - L = 8, a2 = 2: at L = 7, H would be 9 (taken) and b2 would be 2 (taken). Dead.
  - L = 8, b2 = 1, then L = 7 has two options:
    - a2 = 3: at L = 6, H is 9 (taken), so G = 7. At L = 5, either a G-leaf at 2 (then L = 4 is dead), or H = 8. In the second case L = 4 puts an H-leaf at 4, L = 3 puts an H-leaf at 5, and L = 2 is dead.
    - G = 8: at L = 6, either a2 = 4 (then L = 5 puts a G-leaf at 3 and L = 4 is dead), or a G-leaf at 2. In the second case L = 5 is either a2 = 5 (then L = 4 puts a G-leaf at 4 and L = 3 is dead), or a G-leaf at 3 (then L = 4 puts a2 at 6 and L = 3 is dead).
- **Case B, L = 9: a2 = 1.**
  - L = 8, b1 = 8: L = 7 is dead.
  - L = 8, H = 9, then L = 7 has two options:
    - b1 = 7: at L = 6 the only move is an H-leaf at 3. At L = 5, either b2 = 2 (then L = 4 is G = 6 or an H-leaf at 5, and L = 3 is dead either way), or an H-leaf at 4 (then L = 4 is dead).
    - H-leaf at 2: at L = 6, either b1 = 6 (then L = 5 puts an H-leaf at 4 and L = 4 is dead), or an H-leaf at 3 (then L = 5 puts b1 at 5 and L = 4 is dead).
- Every branch dies.

There is no explanation for the A = 2 and A ≥ 5 none cells in the K = 3 row; those are Observations only.

### 5. Patterns in M

Each closed form below was read off the search output and checked by the independent `check.py` for every M = 1..100. Each was also checked after lifting through the reduction to S(J+1,A,M). As further checks, 1,638 random swaps of non-sibling labels were all rejected, and `python3 families.py 100` reproduces the ranges.

Status: Observation (M ≤ 100). Each has a written length table that would be the whole argument, but none is refereed, so I do not call them Proved. Notation: centre at 0, stems written (v1 … hub ; leaves), N = J(A+M).

- **S(2,4,M), all M ≥ 1.** N = 2M+8.
  - a = (N, M+5, 3, M+4 ; 4..M+3)
  - b = (N−1, 1, N−2, 2 ; M+6..2M+5)
  - Order: c→v1a, then c→v1b, then walk b, then hub b's block (lengths N−5..M+4), then walk a, then hub a's block (lengths M..1).
- **S(2,3,M), M ≥ 3.** N = 2M+6.
  - a = (N, 1, N−1 ; 2, 4, 5, 7..M+3)
  - b = (2M+2, 3, M+4 ; 6, M+5..2M+1, 2M+3, 2M+4)
- **S(3,3,M), M ≥ 3.** N = 3M+9.
  - a = (N, 4, N−5 ; 5, 6, 2M+3..3M)
  - b = (N−1, 7, N−6 ; 9, 11, …, 2M+1, 3M+1, 3M+2, 3M+6)
  - c = (N−2, 1, N−4 ; 2, 3, 8, 10, 12, …, 2M+2)
  - The middle of the build is a **zipper**: hubs c and b sit two cells apart and take alternate lengths N−14 down to M+2, with c getting even cells and b odd cells. After that, hub a fills a solid block with lengths M+1..4, and hub b takes lengths 3, 2, 1.
- **S(3,4,M), M ≥ 3.** N = 3M+12.
  - a = (N, 3, N−3, 5 ; 1, M+11, M+13, …, 3M+5, 3M+8)
  - b = (N−1, 4, N−6, 7 ; 8, 9, 10, M+12, M+14, …, 3M+4)
  - c = (N−2, 2, N−5, 6 ; 11..M+10)
  - Same shape: hubs a and b (at 5 and 7) zip lengths N−14 down to M+5, then hub c fills a solid block with lengths M+4..5.

Through the reduction, these give the opening for S(3,3,M) for M ≥ 3, S(3,4,M) for all M, S(4,3,M) for M ≥ 3 and S(4,4,M) for M ≥ 3, all checked to M = 100. The small M below these ranges are covered by the search.

The shape that recurs is "the walks first, then two hubs two cells apart zip alternate cells, and one hub fills a solid block". It is easy to draw on the bench.

**J ≥ 4 stems (needed for the opening at K = 5 and 6).** The searches find placements, including J = 4, M = 7 for both A = 3 and A = 4. But the first solutions found do not line up across M. The solid-block restriction (`BLOCK=1`) stops finding solutions as M grows: for J = 3 it finds them only up to M = 1 (A = 3) and M = 2 (A = 4); for J = 5, up to M = 4 and M = 5. So there is no pattern yet. The J = 4, M = 8 runs were stopped before they finished.

### 6. Still unexplained or open

1. A closed form for J ≥ 4 with the centre at 0. Suggested next search: walks first, then pairs of hubs two apart zipping, plus one solid block.
2. Why S(2,A,M) with the centre at 0 fails for A = 2 and for A ≥ 5 below some threshold in M, never for A = 4, and only at M = 2 for A = 3.
3. The two undecided cells, S(6,3,6) and S(6,4,6).
4. Whether one opening works for all K, A and M. "One leaf on top, then walk" (`open1`) is a candidate, but it was tested only for K = 3.
5. The closed forms and the zipper shape were not found in this repo and have not been checked against the literature.
