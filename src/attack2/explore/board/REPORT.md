<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Board induction: helper report

**Main result (Observation, all trees on n ≤ 13).** Every tree can be built from a single edge by repeating one step. The step is a clean gap insertion (README Lemma 8) followed by exchanging the labels of any two vertices ("S5" below).
- At every stage I kept only the growth placements produced by earlier steps.
- Every growth placement made along the way is kept, so the next step can start from any of them.
- So this one step works as a forward induction for n ≤ 13. The clean gap insertion alone does not: it misses S(2,2,2) at n = 7.

The weak point: the share of all growth placements this step reaches keeps falling (100% at n ≤ 7, then 97, 94, 89, 82, 74, 65% for n = 8..13). So it may start missing trees at larger n. The tree-by-tree answer to "is there a uniform construction" is **no**: the exchanged pairs that work follow no pattern I could see.

Two more things held in every case checked:
- **Prefix version of Horton's conjecture (Observation).** For every n ≤ 13 and every number of moves j, every tree on j+2 vertices is the tree built by the first j moves of some play on n cells. The same holds with "of some complete play". It also holds for j ≤ 11 at n = 14..21 and n = 26.
- **Monotonicity: Fails.** Moving a used cell one step outward does not preserve either tree set, in either direction.

Status words follow CLAUDE.md. Nothing is refereed and nothing was committed. All code is in /home/user/graceful/src/attack2/explore/board/.

### 1. Prefix trees on the board
`prefix.cpp` enumerates all partial plays for each n. For each depth j (moves made) and each reachable used set S it records T_j(S), the unlabelled trees on j+2 vertices that some play reaching S has built. It also records the final trees of complete plays through S.

- **Every tree appears at every depth (Observation, n ≤ 13, all j).** Restricting to used sets that can be completed changes nothing. At j = n−2 this is Conjecture B itself, which agrees with the README.
- **Per-set counts at n = 13** (j, then min/mean/max of |T_j(S)|):

  | j | min | mean | max | trees on j+2 vertices |
  |---|---|---|---|---|
  | 5 | 1 | 2.2 | 6 | 11 |
  | 6 | 1 | 4.0 | 15 | 23 |
  | 7 | 3 | 15.9 | 35 | 47 |
  | 8 | 17 | 61 | 91 | 106 |
  | 9 | 105 | 202 | 229 | 235 |
  | 10 | 534 | 541 | 550 | 551 |

  - No single set carries every tree at a middle depth.
  - Every tree is carried by at least 2 sets; that is just the mirror pair S and its reflection.
  - A greedy cover needs at most 5 sets per depth.
- **The game far from the middle becomes a "sum game" (argument).** For j < m/2, an edge of length m−t cannot join two cells on the same side. So the first j moves are exactly this game:
  - Each used cell is a left vertex L_a (cell a) or a right vertex R_b (cell m−b).
  - The start edge is L_0–R_0. The move at time t joins L_a to R_b with a + b = t, and exactly one of the two is new.
  - Equivalently, it is a k-graceful labelling for large k, which is automatically α-type, plus the growth order. I have not checked k-graceful labellings in the literature.
- **Sum-game results (`sumgame.cpp`).**
  - **Observation:** it builds every tree on ≤ 13 vertices. This is checked directly for ≤ 11 vertices, and via the prefix runs at n = 14..21 and 26 for 13 vertices.
  - **Fails:** "every vertex can be L_0". The first failures are on 9 vertices (2 of 286 rooted classes).
  - **Fails:** "every edge can be the start edge".
  - **Fails:** two simple explicit rules (edges timed in breadth-first or depth-first order, children sorted by subtree size). They first miss a tree at 7 vertices and cover only 136 of 235 trees at 11.

  I looked for a proof that every tree has a sum-game labelling and did not find one. That statement is far weaker than the conjecture, and the counting favours it heavily. I think it is the most promising thing here to try to prove. Not found in this repo; not checked against the literature.

### 2. Adding a leaf by surgery (`ext.cpp`, all trees T on N ≤ 13 vertices, every vertex v up to symmetry)
Take any growth placement P of T on labels 0..m. Each surgery must produce a growth placement on 0..m+1 whose tree is T plus a leaf at v.
- **S1, end (Lemma 6):** v is at label 0 or m.
- **S2, clean gap (Lemma 8):** open a gap at g, shift labels ≥ g up by one, hang the leaf at g on v.
- **S3:** S2, then swap the new leaf's label with one other vertex.
- **S4:** S2, then reverse one label interval [a,b].
- **S5:** S2, then exchange any two labels. This contains S3, and S4 with intervals of length 2.

Number of (T,v) classes where no growth placement of T works:

| N | (T,v) classes | S1 | S2 | S3 | S4 | S5 |
|---|---|---|---|---|---|---|
| 6 | 20 | 1 | 0 | 0 | 0 | 0 |
| 8 | 115 | 5 | 1 | 0 | 0 | 0 |
| 9 | 286 | 9 | 2 | 0 | 0 | 0 |
| 10 | 719 | 13 | 2 | 1 | 0 | 0 |
| 11 | 1842 | 18 | 3 | 0 | 1 | 0 |
| 12 | 4766 | 32 | 2 | 1 | 0 | 0 |
| 13 | 12486 | 50 | 2 | 0 | 0 | 0 |

- **S1 fails exactly when v is not an anchor.** Smallest case, N = 6: the caterpillar where v has two neighbours, one carrying 2 leaves and one carrying 1 leaf, with v the middle vertex.
- **S2: in every failure v is a leaf**, and the new leaf creates a third long arm at a branch vertex.
  - Smallest, N = 8: T = spider S(4,2,1), v = the end of its length-1 leg, target S(4,2,2).
  - Then S(3,3,2) → S(3,3,3) at N = 9, and S(3,3,3) → S(4,3,3) at N = 10, plus a few caterpillars whose target is not a caterpillar.
  - This is README §9's "leaf clean in no growth labeling" read from the other side, counted by symmetry class instead of by leaf. The counts agree (for example 5 leaves = 2 classes at n = 10).
- **S3, smallest failure, N = 10:** T has edges 0-1, 1-2, 1-6, 2-3, 3-4, 3-5, 6-7, 7-8, 7-9, with v = 0. In words: a vertex with arms 2-3 ending in a cherry (3-4, 3-5), 6-7 ending in a cherry, and the leaf v.
- **S4, smallest failure, N = 11:** the same shape with v's arm one edge longer (edges 0-1, 1-2, 2-3, 2-7, 3-4, 4-5, 4-6, 7-8, 8-9, 8-10, v = 0).
- **S5 never fails for N ≤ 13.**
- **These hits are not luck.** A random relabelling would succeed with expected about 0.04 hits over the search, so a local surgery really is doing the work. Still, the witnesses look ad hoc. Example: the S(4,2,1) case is fixed by a gap at 0 followed by exchanging labels 0 and 5.

**Forward closure from a single edge, keeping only the placements produced (`closure.cpp`):**

| step | trees reached | placements reached |
|---|---|---|
| S2 only | 10/11 at n = 7, 93/106 at 10, 205/235 at 11 (matches README) | |
| S2 + S3 | all for n ≤ 10; first miss is S(4,3,3) at n = 11 | |
| S2 + S5 | all for n ≤ 13 (1301/1301) | 831,442 of 1,275,368 at n = 13 |

### 3. Monotone quantity or exchange property (`exchange.py`, `carry.py`, n = 10 and 13)
Pairs compared: S and S′ reachable at the same depth, where S′ moves one used cell one step toward its nearer end.
- **Inclusion of prefix-tree sets, either direction: Fails.**
  - Smallest at n = 10, j = 4: S = `###..##..#`, S′ = `###..#.#.#`. Each carries one tree and they differ.
  - At n = 13 inclusion holds for only 4 of 262 pairs at j = 8, and for none in the other direction.
- **Inclusion of final-tree sets: Fails** from j = 3 at n = 10 (`###...#..#` → `###....#.#`: 8 final trees are lost) and from j = 2 at n = 13.
- **Size comparison |T(S)| ≤ |T(S′)|:** holds for most pairs (216 of 262 at n = 13, j = 8) but not all, so it is not monotone.
- **Moving a cell to the mirror cell on the other side:** the tree sets are usually incomparable.

I found no monotone quantity on the bare used set. The tree sets depend on more than which cells are used.

### Dead ends
- No uniform rule for the extending surgery.
- No property found that the S2 + S5 step preserves and that would make it always succeed.
- No construction for the sum game.
- No exchange property on used sets.

### Commands (from /home/user/graceful/src/attack2/explore/board)
```sh
g++ -O2 -o prefix prefix.cpp && ./prefix 13 11 dump13.txt   # 11 s
LITE=1 ./prefix 26 11                                     # 100 s
g++ -O2 -o sumgame sumgame.cpp && ./sumgame 9
python3 sumrules.py 11
g++ -O2 -o ext ext.cpp && ./ext 13 1                       # 20 s
python3 describe.py < ext10.txt
g++ -O2 -o closure closure.cpp && ./closure 13 5           # several minutes
./closure 11 3
python3 exchange.py dump13.txt 13
python3 carry.py dump13.txt 13
```

### Files in /home/user/graceful/src/attack2/explore/board/
- **Code:** prefix.cpp, sumgame.cpp, sumrules.py, ext.cpp, describe.py, closure.cpp, exchange.py, carry.py
- **Outputs:**
  - dump13.txt (3.2 MB)
  - ext8.txt … ext13.txt
  - closure5.txt
  - prefix_lite.txt: n = 14..21 confirmed. It has a stray line from a duplicate run, and I stopped the loop at n = 22.
- **Binaries:** compiled binaries sit in the same directory; they should not be committed.
