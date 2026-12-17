# Move B (block insertion): report

## Findings

1. **The five "stuck" spiders are built by L + D + one B.** S(5,20,26), S(6,14,33), S(6,15,32), S(5,16,33)
   and S(6,15,33) have no L + D build from one edge (search2 `exact138.out`). Each one does have the build
   [L/D moves on the path formed by the two shorter legs, ending at an all-crossing placement] + [one B move whose
   block is the long leg]. The block is a graceful path that is itself L + D-buildable. All 5 chains, and the 5 block
   chains, replay from the definitions (`chainB.py`). **Observation** (these 5 trees).
2. **Exact validity rule for a graceful block at any gap.** Insert a graceful block of b vertices at gap g of a
   graceful placement on 0..m, joined by one connector of length ℓ. The result is graceful **iff** the lengths that
   do NOT cross g are exactly {b, 2b, …, kb} for some k ≥ 0, and ℓ = (k+1)b.
   - k = 0 is Move B.
   - b = 1 is the L rule: the non-crossing lengths are {1..k}, so the crossing lengths are the top c, and the new
     length is k+1.

   Brute force agrees in all 10,681,950 cases with m ≤ 8 and b ≤ 4, with 0 mismatches. **Observation** (m ≤ 8, b ≤ 4; candidate
   lemma); the derivation is in §5 and is short enough to go into Lean next.
3. **B extends the reach of leaf moves, but only partly.** Take the L+D+B closure, in which each block must itself
   already be in the closure.
   - Stuck placements (level 99, no leaf-only build) that the closure reaches: 6/24 (m=7), 54/306 (m=8), 442/3218
     (m=9), 2998/31252 (m=10). So 25% → 18% → 14% → 10%, falling with m.
   - Level-3 placements reached: 3% or less.
   - Level ≥ 4 placements reached: none at m ≤ 9 and 46 at m = 10.
   - Adding B* (k ≥ 1) raises the stuck counts to 8 / 72 / 638 / 4382.

   Every tree with n ≤ 11 is in the closure, but trivially: each already has an L+D placement. **Observation**
   (all graceful placements m ≤ 10, all trees n ≤ 11).
4. **At n = 100, B with path blocks rescues spiders but not general trees.**
   - Spiders at n = 100: 5/5 with B, against 2/5 for L+D in the same 15 s cap.
   - The 15 uniform, thin and leafy trees at n = 100: 0/15 with B in every variant tried, and 0/15 for L+D.
   - With B the search strands earlier (deepest m 67–94 of 99) than plain L+D (74–98). The extra branching costs more
     than it gains.
   - At n = 50: 16/20 with B against 17/20 for L+D. The two sets differ, and together they build 19/20.

## 1. Move B is sound (item 1)

`bm.apply_B` builds the result as a raw edge list. `bm.from_edges` checks it from the definition: labels 0..m+b,
lengths exactly 1..m+b, and a tree.

`brute.py 8 4` covers every graceful P with m ≤ 8 edges, every gap g = 0..m+1, every graceful block Q on b ≤ 4
vertices (b = 1 included) and every connector pair. At all-crossing gaps (94,050 cases at m = 8), the result is
graceful exactly when the connector length is b. There were 0 mismatches at every m (`brute.out`). B is the
Huang–Kotzig–Rosa / Panpa–Imnang–Wasuanankul (2025, Lemma 3.5) block step with the end-at-0 requirement removed:
any old vertex can carry the connector, as long as its block end lands in g..g+b−1.

Decompositions were also checked in reverse. `check_decomp.py 9` took 14,704 B/B* decompositions found in
placements with m ≤ 9 and recomposed each one forward with `apply_B`. 0 failed.

## 2. The five spiders (item 2)

Chains are in `chains/<tag>.chain` (format at the top of `chainB.py`; it extends `search2/verify_chain.py` with a
`B g p y v q …` line). Block certificates are in `chains/<tag>.block.chain`.

| spider | pre-B part (two legs as a path) | B move: gap g, centre's old label X, block end label q | block (long leg) built by |
|---|---|---|---|
| S(5,20,26) | 12 L + 6 D, path of 26 vertices | g=13, X=22 (above the gap), q=9, connector 26 | 12 L + 6 D |
| S(6,14,33) | 19 L | g=11, X=3, q=25, connector 33 | 27 L + 2 D |
| S(6,15,32) | 20 L | g=11, X=3, q=24, connector 32 | 16 L + 7 D |
| S(5,16,33) | 20 L | g=11, X=19 (above), q=8, connector 33 | 15 L + 8 D |
| S(6,15,33) | 20 L | g=11, X=3, q=25, connector 33 | 27 L + 2 D |

The connector always has length c = the long leg, and it hangs C_1 at block label q. The centre is not at label 0,
which Panpa's Lemma 3.5 needs. The general connector rule removes that need.

`bsearch` (below) also builds all five independently in under 0.1 s each, using 3–6 B moves (`ch/`), and one of
those B moves is a B*. All of these chains replay from the definitions (`replay.out`).

Side finding (`pathgrow.out`): L+D-buildable graceful paths are rare. There are only 10–28 of them per length up to
40 vertices, up to reversal. The set of end labels they reach has holes from c = 9 on; for example, c = 34 reaches
only {0, 8, 9, 14, 16, 17, 19, 24, 25, 33}. **Observation** (c ≤ 40).

## 3. Closure (item 3)

`closure.py` works backwards over every graceful placement. A placement is in R if:
- deleting 1 or 2 leaves gives a member of R; or
- it splits as one B move (brackets 1..b−1 fill b consecutive labels, bracket b is the only bracket leaving them, and
  all longer brackets jump over them) with both the old part and the block in R.

Levels come from `gog/levels.py`. Level ≤ 2 means L+D-buildable.

| m | all | level 3 (in R) | level 4 | level 5 | level 6 | stuck 99 (in R) | stuck in RS (B and B*) |
|---|---|---|---|---|---|---|---|
| 6 | 164 | 2 (0) | – | – | – | 0 | 0 |
| 7 | 752 | 30 (0) | – | – | – | 24 (6) | 8 |
| 8 | 4020 | 368 (16) | 38 (0) | – | – | 306 (54) | 72 |
| 9 | 23576 | 3548 (118) | 538 (0) | 16 (0) | – | 3218 (442) | 638 |
| 10 | 155632 | 32236 (988) | 6620 (46) | 624 (0) | 4 (0) | 31252 (2998) | 4382 |

Smallest stuck placement that B rescues (m = 7), written as pos = lower end of each bracket, lengths 1..7:
(2,3,1,1,2,0,0).
- It is the old placement (0,0) (a cherry 1–0–2) opened at g = 1.
- The block is the 5-vertex placement (1,2,0,0) on labels 1..5.
- The connector is 0–5, and the old brackets become 6 and 7.

Trees (3b): every tree on n ≤ 11 vertices (1+1+2+3+6+11+23+47+106+235) has a placement in R. This says nothing new,
because each already has an L+D placement.

## 4. Big random trees (item 4)

Trees come from `tourney/genbig.py`, 5 per family (uni, thin, leafy, spider) per size. `bsearch.cpp` is
`search2/ldsearch.cpp` plus B/B* moves. Each block is an L+D-buildable path from `paths_all.txt`, laid along unplaced
vertices from a child of a placed vertex. Every child is re-checked from the definition. All runs used W=2, HEUR=4,
seed 7.

| set | L+D (ldsearch) | L+D+B (bsearch) |
|---|---|---|
| n=50, 20 trees, cap 15 s | 17/20 | 16/20 (union 19/20; leafy50_2 fails both) |
| n=100 spiders, 5, cap 15 s | 2/5 | 5/5 (4–10 B moves each) |
| n=100 uni/thin/leafy, 15, cap 15–20 s | 0/15, deepest m 74–98 | 0/15 in each of 5 variants (default, B-first, BMAX=12, B only without B*, HEUR=15), deepest m 67–94 |

Where it strands: in non-spider trees, all-crossing (or {b,2b,…}-non-crossing) gaps are rare mid-build. When they do
appear, the path blocks rarely fit the bushy part that remains. The large B branching then takes nodes away from L/D.
This is the same orphan wall as before, reached sooner.

## 5. The validity rule for a graceful block at any gap (item 5), derivation

Setting:
- P is graceful on 0..m, and the gap is g.
- C is the set of lengths crossing g, and N is the set of the rest.
- Q is graceful on b vertices, placed at g..g+b−1.
- One connector of length ℓ joins an old vertex to a block vertex.

After the shift, lengths in N are unchanged and lengths in C become d+b. The block has lengths 1..b−1. The graph is
always a tree (two trees joined by one edge), so the result is graceful iff N ∪ (C+b) ∪ {ℓ} = {b, …, m+b}, with no
overlaps.

Derivation:
1. N ⊆ [b, m], because 1..b−1 are taken by the block.
2. Split 1..m into residue chains r, r+b, r+2b, … (mod b).
3. Inside a chain, "j stays" (j ∈ N) and "j−b jumps" (j−b ∈ C) both produce the value j. So once a chain starts
   jumping it cannot stay again: each chain is some stays followed by jumps.
4. In a chain with r < b, its first element is below b and cannot stay, so every element jumps. Such a chain then
   covers its targets exactly.
5. In the chain of multiples of b, the first k elements stay and the rest jump. That covers every multiple of b in
   [b, m+b] except (k+1)b.
6. Hence N = {b, 2b, …, kb} and ℓ = (k+1)b, and conversely.

**Candidate lemma (B\*).** Let P be graceful on 0..m, g a gap, and Q graceful on 0..b−1. Shift the labels ≥ g by b,
lay Q on g..g+b−1, and add a connector. The result is a graceful tree iff the brackets of P not crossing g have
lengths exactly {b, 2b, …, kb} for some k ≥ 0, and the connector has length (k+1)b.
- The connector joins old label x ≤ g−1 to block label x+(k+1)b−g, or old label u ≥ g to block label u−g−kb; the
  block label must lie in 0..b−1.
- b = 1 recovers the L rule (`lean/LeafInsert.lean`).

Status: **Observation** (m ≤ 8, b ≤ 4; 0 mismatches in 10,681,950 cases), with the derivation above written out. It
has not gone through a referee or Lean, so it is not marked Proved.

## Expected vs actual (`EXPECTED.txt`, written first)

| | expected | actual |
|---|---|---|
| E1 | 0 mismatches | 0 mismatches (checked to m ≤ 8, b ≤ 4) ✓ |
| E2 | 5/5 | 5/5 ✓. The pre-B part is L-only for 4 of 5; S(5,20,26) needed D. The blocks are L+D-buildable too. |
| E3a | 10–30% of stuck placements, falling | 25, 18, 14, 10% (m = 7..10) ✓. Level 3 is much lower (≤ 4%), which I did not predict. |
| E3b | all trees, trivially | all n ≤ 11, trivially ✓ |
| E4 | n=50 ≥ 15/20, n=100 about half | n=50 16/20 (L+D 17/20); n=100 5/20, all of them spiders. Wrong for general trees. |
| E5 | non-crossing = {b,…,kb}, ℓ = (k+1)b | exactly that ✓ |

## Commands (run from `src/attack2/explore/blockmove/`)

```sh
python3 brute.py 8 4                      # items 1+5: brute force, ~45 s      -> brute.out
python3 check_decomp.py 9                 # reverse decompositions recompose
python3 pathgrow.py 40                    # L+D-buildable graceful paths        -> pathgrow.out, paths_all.txt, paths_LD.json
python3 spiders.py                        # item 2 chains                        -> chains/, spiders.out
python3 chainB.py chains/*.chain          # replay from definitions              -> replay.out
python3 ../gog/levels.py 10               # levels_10.pkl (~15 s)
python3 closure.py levels_10.pkl          # item 3                               -> closure10.out (closure9.out from levels_9.pkl)
g++ -O2 -o bsearch bsearch.cpp; g++ -O2 -o ldsearch ../search2/ldsearch.cpp
python3 ../tourney/genbig.py 2026 5 50 > big50.txt; python3 ../tourney/genbig.py 2027 5 100 > big100.txt
./bsearch 15 2 4 7 ch50 < big50.txt > b50.out;  ./ldsearch 15 2 4 7 cl50 < big50.txt > l50.out      # same for 100
./bsearch 20 2 4 7 < ns100.txt            # variants: BFIRST=1, BMAX=12, BSTAR=0, HEUR 15  -> v_*.out; L+D: DUMP=1 ./ldsearch -> ld100_dump.out
```

Long runs were piped through `tools/relay/relay_tail.py`, with JSON progress lines carrying the current placement.
The pickles and binaries were deleted; they regenerate in seconds.
