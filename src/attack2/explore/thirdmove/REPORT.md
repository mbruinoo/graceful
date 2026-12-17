# One more two-label move builds the five spiders that L + D cannot

**Transfer on general trees: no number.** I did not run the Hrnčiar–Haviar transfer on general trees at n = 50 or 100. Every
transfer run here is on the five 3-leg spiders.

**Main finding.** Every placement in a build below is graceful, and every build was replayed from the definitions by `replay.py`.

- Add **P** to L and D. P inserts two labels and hangs a new vertex on an old one, with a new leaf on that new vertex: a pendant
  2-path. With P allowed, **all five spiders are built, each with exactly one P move**. That one is the least number, because
  L + D alone is exhaustively impossible for all five.
- **D and P together are "insert two labels and add any two new vertices"**: either two leaves on old vertices (D), or a path of
  two (P).
- S(5,20,26) is built by D moves and a single P, with no L at all. The P is the last step.

**Status.**
- All five built by L + D + P: **Observation** (exhaustive 0-1 BFS, replayed).
- Is P needed below n = 52? Among 3-leg spiders, only these five need it (earlier L + D verdicts, n ≤ 55). D alone builds every
  tree on n ≤ 17. So the answer is no, within those bounds.
- The literature was not searched for P as a move.

## Q1: why the five fail (a description, not a law)

- **All 1,399 proper sub-spider shapes of S(5,20,26) are L + D reachable** (`LD_s52_shapes.out`, `shapes.py`). The obstruction is
  in the last step only, as it was for D alone at S(6,13,20). There is no frontier of shapes.
- **Only a few placements survive one vertex short of the target.** S(4,20,26) has 4 reachable placements, S(5,19,26) has 14 and
  S(5,20,25) has 18.
  - In 22 of these 36, some leg tip can take a leaf by one L move (it is a Lemma IC receiver). In every one of the 22, that tip is
    on a leg that is already full, so the move leads to a neighbouring spider, not to the target.
  - The other 14 can grow no tip at all.
  - D from two vertices short also fails (exhaustive).
  - Script: `near.py`; output: `near_summary.out`.
- **One-sentence version:** the placements one step short exist, but each can only grow the wrong leg.
- **Built neighbours look the same one step short.** S(5,20,27), S(5,19,26) and S(5,20,25) also have only 4 to 36 such placements,
  and they get through on 0 to 2 of them. Some finish with a D step instead. S(6,20,26) and S(6,13,20) have hundreds to thousands.
  So near the five, success looks like luck among a handful of rigid placements, not a structural threshold.
- **The failures are point defects in the lattice of shapes, and failure is not monotone in the leg lengths.**
  - S(5,20,26) and S(5,16,33) are isolated holes: all three lower and all three upper neighbours are built. The n = 56 neighbours
    were checked here (`up56_LD.out`).
  - S(6,14,33), S(6,15,32) and S(6,15,33) form one small cluster; every other neighbour is built.
  - Non-monotone examples: S(6,14,33) fails while S(6,14,34) and S(6,13,34) are built. S(5,16,33) fails while S(5,16,32) is built.
  - So no statement of the form "legs beyond a threshold" separates the five from the 133. I found no separating statement.

## Q2: wider moves (every build replayed by `replay.py`)

Each row gives the least number of extension moves, or the result of an exhaustive search.

| move | S(5,20,26) | S(6,14,33) | S(6,15,32) | S(5,16,33) | S(6,15,33) |
|---|---|---|---|---|---|
| (b) P, pendant 2-path | **1** | **1** | **1** | **1** | **1** |
| (a) T, three leaves | 1 | 2 | stopped | stopped | stopped |
| (e) E, subdivide an edge | 6 | 2 | 3 | **none (exhaustive, 662,417 states)** | 1 |
| H, transfer (labels fixed), at most one | 1 | 1 | 1 | 1 | 1 |
| (d) seeds of 3–7 vertices | none (exhaustive) | none | none | none | none |
| (d) seeds of 8 vertices | **built** | none | none | none | none |
| (c) 4 or 5 leaves at once | never applies | — | — | — | — |

Notes on the rows:
- **(c)** In a 3-leg spider, at most 3 placed vertices have an unplaced neighbour, so four or five leaves on old vertices never
  fit. A run on spiders confirmed that it adds nothing (gm agreed with brute on LDT4).
- **(d)** Every graceful placement on at most 4 vertices has an end leaf, so it is L-reachable from an edge. Seeds that small
  therefore provably change nothing.
  - The 8-vertex seed that builds S(5,20,26) is the path labelling 3-4-6-0-7-2-5-1. It is one of the 10 of the 20 graceful
    labelled P8's that L + D does not reach from an edge.
- **H** is the coordinator's suggestion: L + D plus Hrnčiar–Haviar transfers, with every state kept as a subtree of the target.
  - With unlimited transfers the state set ran past 6.5 GB, so I capped it at one transfer.
  - Transfers through other spider shapes were not tried.
  - In the builds found, the single transfer sits mid-build (m = 24 of 51 for S(5,20,26)).
- **Where the single P sits** in the builds found:
  - S(5,20,26), S(6,15,32): last step.
  - S(6,14,33), S(5,16,33): third and second from last.
  - S(6,15,33): step 12 of 30.

## Q3: the minimal extension

The minimal extension is **P**, the pendant 2-path. With D it gives "insert two labels, add any two new vertices".

**Why it is minimal:**
- It is the smallest addition: two labels, the same count as D.
- One use suffices for every one of the five.
- T is a three-label move and needs 2 moves for S(6,14,33).
- E fails S(5,16,33) outright.
- Seeds fail on four of the five.

**The last step of S(5,20,26), as a picture.**
- Before it: S(5,20,24) on labels 0..49, centre 23. The long leg is 28 0 49 1 48 … 40 10 39 21, ending at tip 21.
- The P step inserts labels 24 and 26. The free lengths are then 2 and 5.
- New vertex 26 hangs on 21 (length 5), and new leaf 24 hangs on 26 (length 2).
- Neither single leaf is graceful on its own.

All builds are in `min_LDP_five.out`, each a TREE line and one line per placement. Replay: `python3 replay.py min_LDP_five.out`
gives 5 × OK. Also replayed: `min_LDT_five.out` (2), `min_LDE_five.out` (4), `minH_s52.out` and `minH_other4.out` (5),
`seed8_s52.out` (1).

## Checks

- **Engine (`gm.cpp`).** States are labelled trees, kept iff they embed in the target (as a subtree; as a topological minor when
  E is on). This is exact for buildability.
- **Brute force from the definitions.**
  - `brute.py` uses the vertex-identity model. Its L + D finals equal `search2/bc.out` on all 36 trees.
  - gm agrees exactly with `brute.py`, on labelled states and finals, for: LD, LDT, LP, LDP, P, D seed 3, LD seeds 3 and 4, and
    LDT4.
  - gm agrees with `brute_e.py` (labelled model, networkx) for LE, LDE and LDH on 24 trees of 8–9 vertices. A bug in the first
    `brute_e` (it treated H as E) was found and fixed.
- **Earlier result reproduced.** gm with L + D on S(5,20,26) gives 230,077 states and 0 finals, matching both earlier
  exhaustive searches.
- **`replay.py`** rejects a corrupted chain (tested).

## Not tested / dead ends

- The T move on the last three spiders was stopped at the wrap-up request. Each run takes about 25 minutes.
- Transfers with more than one use, transfers through other spider shapes, and the "final transfer from any L+D-buildable tree"
  version were not done; the state set is too large here.
- **Transfer on general trees: not run.**
- L + D + P on the n = 80 and n = 100 D-hard spiders S(9,26,44), S(10,27,42), S(8,30,41) and S(10,33,56): all hit the
  600 s / 5 GB cap. This proves nothing; the BFS expands the whole L + D closure first.
- L + D + P on general trees at n = 50 or 100: not run. The coordinator reports that block insertion builds 0 of 15 random trees
  at n = 100, the same as L + D, so this is the next test for P.

## Commands (in this folder)

```sh
g++ -O2 -o gm gm.cpp
python3 sp.py 5 20 26 > s52.txt                       # spider edge lines
MOVES=LD ./gm count SHAPES < s52.txt                  # closure, shape table (230,077 states, 0 finals)
MOVES=LDP ./gm build < five.txt > min_LDP_five.out    # 0-1 BFS: least number of non-L/D moves (minext=1 for all five)
MOVES=LDE ./gm build < five.txt;  MOVES=LDT ./gm build < five.txt
EXTMAX=1 MOVES=LDH ./gm build < five.txt              # at most one transfer
MOVES=LD SEED=8 ./gm count < s52.txt                  # seeds: all graceful labelled trees on SEED vertices
python3 replay.py min_LDP_five.out                    # independent replay
python3 brute.py LDP 2 < ../search2/small.txt; python3 brute_e.py LDE < small24.txt
./nearall.sh 5 20 26                                  # near-final placements and receivers
```

## Files

- **Code:** `gm.cpp`, `brute.py`, `brute_e.py`, `replay.py`, `sp.py`, `shapes.py`, `near.py`, `nearall.sh`
- **Expectations:** `EXPECTED.txt`, with outcomes marked RIGHT or WRONG.
- **Outputs:** `min_*_five.out`, `minH_*.out`, `seed8_s52.out`, `seeds_other4.out`, `LD*_s52*.out`, `LDH1_s52.out`,
  `LD_five_shapes.out`, `near_*.txt`, `near_summary.out`, `up56_LD.out`, `b_*` / `g_*` / `be_*` / `ge_*` (validation).
- **Not to commit:** the `gm` binary.
