<!-- Helper hand-back, 5 Dec 2026, saved verbatim by the coordinator. Not refereed. -->

I couldn't create REPORT.md: the Write tool refuses report files from a subagent. The full report is below for you to save. The code and raw outputs are in /home/user/graceful/src/attack2/explore/game/. Nothing was committed and nothing outside that directory was touched. None of this is refereed. Where I say "argument" below, a complete written argument is given, but it is not "Proved" in the `CLAUDE.md` sense until it is in the README and two referees have checked it.

**Summary**
1. **The rule simplifies.** The balance rule is exactly |x − y| = k, where k is the number of unused cells (one-line argument). So the number of legal moves from a position is #{x unused : x+k used} + #{x unused : x−k used}, with 0 and m always counting as used.
2. **G(n) is exact to n = 28.** It reproduces the README's list for n = 4..13 and continues: 7,926,160 (14), 53,623,768 (15), 380,045,060 (16), 1,719,803,145,736 (20), 305,997,973,759,312,461,024 (28). The ratio G(n)/G(n−1) rises by about 0.43 per step (alternating about 0.49 and 0.37), so G grows roughly like n!·0.43^n. No recurrence or closed form found; the sequence was not checked against the literature or OEIS.
3. **The DP is cheap because few positions are reachable.** Only about 2^n of them: 21,091,711 at n = 28, which takes 38 s.
   - Rule: a used set with j moves made is reachable iff for every t ≤ j it has at least t cells within distance t of an end.
   - Necessity holds in general (argument). Sufficiency has an argument for j ≤ m/2; for j > m/2 it is an Observation, checked set by set for n ≤ 16.
   - States per layer: Catalan(j+1) for j ≤ k, and C(n−1,k) − C(n−1,k−1) for j ≥ k. Observation: per layer for n ≤ 16, in total for n ≤ 28.
4. **Dead ends exist.** First at n = 10, with `##.##.##.#`; none at n = 12, 13, 15; present at every n from 16 to 28.
   - Characterization (argument): no legal move iff the unused set is a union of whole residue classes mod k, avoiding the classes of 0 and m. In practice that means k cells evenly spaced k apart.
5. **No traps (Observation, n ≤ 28).** Every reachable position that has a legal move can still be completed. So random play that refuses moves landing directly on a dead end always finishes.
6. **Random play almost never fails.** Exact dead-end probability: 0.0194 at n = 10, 2.6e−4 at n = 20, 3.5e−5 at n = 28. Simulated: 1 failure in 10^6 games at n = 40, none in 3·10^5 at n = 80.
7. **Random-play trees look like random recursive trees, not uniform random trees** (sampled). At n = 80:

   | | leaves | degree distribution | diameter | mean max degree |
   |---|---|---|---|---|
   | random play | 0.51n | about 2^(−d) | 12.6 | 8.1 |
   | random recursive tree | 0.50n | about 2^(−d) | 13.6 | 7.1 |
   | uniform labelled tree (Prüfer) | 0.375n | – | 24.9 | 5.0 |

   Hubs sit at the ends of the row: labels 0 and m average degree about 6.1, middle labels about 1.47.
8. **Branching.** The average number of legal moves early in the game is the same for every n (2, 3, 3.33, 4, 4.5, 5.18, …). It peaks around 0.35n mid-game (about 9.9 at n = 28). The geometric-mean branching is 4.78 at n = 20 and 6.14 at n = 28.
9. **Fewest games per shape, n ≤ 12.**
   - The star always has exactly 2 (argument).
   - Next scarcest are mostly the path and caterpillars: the path P7 has 2; the caterpillar "path forked at both ends" has 4 at n = 8 and at n = 12; at n = 11 the caterpillar 5,5,2 has 6.
   - The one non-caterpillar near the bottom is the spider S(3,3,3), with 8 games at n = 10.
10. **Dead ends of this run.** No formula for G(n). The j > m/2 half of the reachability rule has no proof. Nothing connects the all-trees statistics back to whether a given shape is ever produced.

---
## REPORT.md content (for /home/user/graceful/src/attack2/explore/game/REPORT.md)

# The balance game played over all trees at once

Helper run, December 2026. Status words follow `CLAUDE.md`. Nothing here is refereed. Items marked "Argument" have a complete written argument below. Under `CLAUDE.md` they count as **Proved** only after they move into the README and two referees have checked them.

### Commands (run from src/attack2/explore/game)
```sh
g++ -O2 -o gamecount gamecount.cpp && ./gamecount 20       # dense DP over all 2^(n-2) used-sets
g++ -O2 -o gamesparse gamesparse.cpp
for n in $(seq 3 26); do ./gamesparse $n; done > counts.txt; ./gamesparse 27 >> counts.txt; ./gamesparse 28 >> counts.txt   # n=28: 38 s
python3 table.py                       # G(n) table with formula checks
./gamesparse 20 v                      # per-move states and average legal moves
SHOWDEAD=1 ./gamesparse 18             # print the dead-end positions
python3 reach.py 14; python3 reachrule.py 16   # reachable sets; test of the reachability rule
g++ -O2 -std=c++17 -o sim sim.cpp
./sim 20 100000 3 U; ./sim 40 100000 4; ./sim 80 50000 5   # random play vs other random-tree models
./sim 40 1000000 11; ./sim 80 300000 12                    # dead-end frequency
python3 hubpos.py 80 3000                                  # where the hubs sit in random play
g++ -O2 -o shapecount shapecount.cpp   # copy of src/growcount.cpp
for n in 7 8 9 10 11 12; do ./shapecount $n 7 | python3 describe.py; done
```
`gamecount` and `gamesparse` agree for every n ≤ 20. Both reproduce the README list of growth-placement counts for n = 4..13.

### 0. The rule is just |x − y| = k (Argument)
Say k cells are unused before a move.
- Used cells strictly between x and y: |x−y| − 1 − (unused cells between).
- Unused cells outside: k − 1 − (unused cells between).
- They are equal iff |x−y| = k. ∎

The number of legal moves from unused set U (|U| = k) is #{x∈U : x+k ≤ m, x+k ∉ U} + #{x∈U : x−k ≥ 0, x−k ∉ U}.

### 1. G(n), the number of complete games (= growth placements over all trees)
Here "tree placements" means all graceful labellings of all trees on n vertices (README §4).

| n | G(n) | G(n)/G(n−1) | change in ratio | reachable states | dead-end states | P(random play hits dead end), exact | G/tree placements |
|---|---|---|---|---|---|---|---|
| 3 | 2 | | | 2 | 0 | 0 | |
| 4 | 4 | 2.000 | | 4 | 0 | 0 | |
| 5 | 12 | 3.000 | +1.000 | 7 | 0 | 0 | |
| 6 | 32 | 2.667 | −0.333 | 13 | 0 | 0 | |
| 7 | 116 | 3.625 | +0.958 | 23 | 0 | 0 | 0.707 |
| 8 | 412 | 3.552 | −0.073 | 43 | 0 | 0 | 0.548 |
| 9 | 1,764 | 4.282 | +0.730 | 78 | 0 | 0 | 0.439 |
| 10 | 7,888 | 4.472 | +0.190 | 148 | 2 | 1.94e−2 | 0.335 |
| 11 | 40,220 | 5.099 | +0.627 | 274 | 1 | 1.02e−2 | 0.258 |
| 12 | 214,600 | 5.336 | +0.237 | 526 | 0 | 0 | 0.193 |
| 13 | 1,275,368 | 5.943 | +0.607 | 988 | 0 | 0 | 0.146 |
| 14 | 7,926,160 | 6.215 | +0.272 | 1,912 | 2 | 6.75e−4 | 0.108 |
| 15 | 53,623,768 | 6.765 | +0.551 | 3,628 | 0 | 0 | |
| 16 | 380,045,060 | 7.087 | +0.322 | 7,060 | 2 | 1.24e−3 | |
| 17 | 2,895,168,460 | 7.618 | +0.531 | 13,495 | 3 | 1.62e−3 | |
| 18 | 23,022,670,188 | 7.952 | +0.334 | 26,365 | 12 | 1.30e−3 | |
| 19 | 195,042,652,308 | 8.472 | +0.520 | 50,675 | 13 | 6.54e−4 | |
| 20 | 1,719,803,145,736 | 8.818 | +0.346 | 99,295 | 6 | 2.59e−4 | |
| 21 | 16,033,234,540,256 | 9.323 | +0.505 | 191,673 | 3 | 7.92e−5 | |
| 22 | 155,262,934,064,540 | 9.684 | +0.361 | 376,429 | 27 | 3.81e−5 | |
| 23 | 1,580,130,238,613,412 | 10.177 | +0.493 | 729,145 | 21 | 2.54e−5 | |
| 24 | 16,662,191,670,949,564 | 10.545 | +0.368 | 1,434,577 | 6 | 5.44e−5 | |
| 25 | 183,867,335,749,204,732 | 11.035 | +0.490 | 2,786,655 | 9 | 7.48e−5 | |
| 26 | 2,097,380,235,536,014,824 | 11.407 | +0.372 | 5,490,811 | 96 | 1.01e−4 | |
| 27 | 24,938,665,298,030,577,440 | 11.890 | +0.483 | 10,691,111 | 103 | 6.36e−5 | |
| 28 | 305,997,973,759,312,461,024 | 12.270 | +0.380 | 21,091,711 | 84 | 3.47e−5 | |

**Growth (Observation, n ≤ 28).** The ratio rises by about 0.43 per step, alternating larger for odd n and smaller for even n, so G grows roughly like n!·0.43^n. Growth placements are a shrinking share of all graceful tree labellings: about ×0.75 per step for n = 7..14. No recurrence found; the sequence was not checked against the literature or OEIS.

### 2a. Reachable positions
Depth of a cell c = min(c, m−c). Rule: a used set S with j interior cells is reachable iff for every t ≤ j, S holds at least t cells of depth ≤ t.

- **Necessity (Argument).** Move t has length m−t, so its new cell is within t of an end. Moves 1..t therefore put t distinct cells into depth ≤ t.
- **Sufficiency for j ≤ m/2 (Argument).** Induct on j.
  - S ⊆ (depth ≤ j). Let t* be the last t < j where the rule is tight (0 if none). Deleting any used cell of depth > t* keeps the rule.
  - We need such an x whose partner at distance L = m−j is used. A used cell of depth j works, because its partner is an end.
  - Otherwise let X be the a = j−t* used cells of depth in (t*, j). Suppose none works. φ(x) = x+L (for x ≤ m/2) or x−L (for x > m/2) is then an unused interior cell of depth ≤ j−depth(x) ≤ a−1.
  - If φ is injective, the cells of depth ≤ a−1 (at most 2(a−1) of them) contain at most a−2 used cells, against the rule's a−1. Contradiction.
  - Collisions need x2 − x1 = 2L ≤ m−2, which is impossible for j ≤ m/2. ∎
- **Sufficiency for j > m/2: Observation**, set by set for n ≤ 16. The proof gap is collisions along step-L progressions.
- **Layer sizes (Observation):** Catalan(j+1) for j ≤ k, and C(n−1,k) − C(n−1,k−1) for j ≥ k. Checked per layer for n ≤ 16 and in total for n ≤ 28. For j < m/2 this follows from the argument via Motzkin paths with two-coloured level steps, counted by Catalan numbers (classical; Stanley, *Catalan Numbers*).

### 2b. Dead ends
- **Characterization (Argument):** no move iff every unused x has x±k unused or outside [0,m]. Equivalently, the unused set is a union of whole residue classes mod k, avoiding the classes of 0 and m.
- **Where they occur (Observation, n ≤ 28):** n = 10, 11, 14, then every n from 16 to 28. None for n ≤ 9 or at n = 12, 13, 15. Examples: `##.##.##.#` (n = 10, k = 3), `##.###.###.###.#` (n = 16, k = 4). Class sizes seen for n ≤ 24: (3), (3,2), (4), (3,3), (3,2,2), (3,3,2), (3,2,2,2), (5).
- **No traps (Observation, n ≤ 28):** live states = reachable states − dead ends. So every non-dead reachable position can be completed, and one-step lookahead random play always finishes.

### 2c. Branching
Exact average number of legal moves per move, n = 28, moves 1..26: 2, 3, 3.33, 4, 4.5, 5.18, 5.74, 6.39, 6.99, 7.62, 8.24, 8.87, 9.48, 9.90, 9.88, 9.80, 9.68, 9.52, 9.27, 8.89, 8.34, 7.57, 6.56, 5.30, 3.79, 2.

- The early values are identical at n = 20 (Observation).
- Geometric-mean branching: 4.78 at n = 20, 6.14 at n = 28.
- Largest number of legal moves in any position at n = 20: 13.

### 3. Random play (uniform over legal (x,y))

| n | model | completes | leaves/n | mean max degree | mean diameter | deg 1/2/3/4/5 |
|---|---|---|---|---|---|---|
| 20 | random play | 0.99975 | .516 | 5.33 | 7.53 | .516/.255/.121/.059/.030 |
| 20 | uniform over games | 1 | .499 | 5.10 | 7.88 | .499/.268/.131/.061/.027 |
| 20 | Prüfer | – | .397 | 4.03 | 10.44 | .397/.376/.168/.047/.009 |
| 20 | recursive tree | – | .503 | 4.99 | 7.91 | .503/.258/.134/.065/.028 |
| 40 | random play | 1−1e−6 (1 in 10^6) | .513 | 6.68 | 10.00 | .513/.254/.118/.056/.029 |
| 40 | Prüfer | – | .382 | 4.56 | 16.40 | |
| 40 | recursive tree | – | .501 | 6.05 | 10.64 | |
| 80 | random play | 1 (0 in 3·10^5) | .510 | 8.09 | 12.61 | .510/.255/.118/.055/.028 |
| 80 | Prüfer | – | .375 | 5.04 | 24.90 | |
| 80 | recursive tree | – | .500 | 7.09 | 13.58 | |

Hubs are at the row ends: label 0 and label m have mean degree about 6.1, labels 0..7 average 3.37, and middle labels about 1.47. Random-play trees resemble random recursive trees, with a heavier degree tail (Observation, sampled). Long, thin trees are rare under random play. This says nothing about whether every shape can be reached.

### 4. Fewest games per shape, n ≤ 12
This repeats `src/growcount.cpp`. Median games per shape for n = 7..12: 8, 18, 30, 56, 110, 258.

| n | scarcest (games: shape) |
|---|---|
| 7 | 2: star, path P7; 6: caterpillar 3,3,2; 6: spider S(2,2,2) |
| 8 | 2: star; 4: path forked at both ends (spine degrees 3,3,2,2); 6: P8; 6: double star 4,4 |
| 9 | 2: star; 6: P9; 6: S(3,3,1,1); 6: caterpillar 4,4,2 |
| 10 | 2: star; 8: P10; 8: S(3,3,1,1,1); 8: spider S(3,3,3) |
| 11 | 2: star; 6: caterpillar 5,5,2; 8: caterpillar 3,3,2,2,2,2,2; 10: P11 |
| 12 | 2: star; 4: path forked at both ends (3,3,2,2,2,2,2,2); 8: caterpillar 6,5,2 |

- The star always has exactly 2 games (Argument): the centre carries all lengths, so it is label 0 or label m.
- The scarcest shapes are almost all the path or caterpillars (safe by README Theorem 2). The exception is S(3,3,3), with 8 games at n = 10.
- Not run: whether the forked-path family stays at 4 games beyond n = 12.

### Dead ends of the run
- No closed form or recurrence for G(n).
- No proof of the reachability rule for j > m/2.
- No link from the all-trees statistics to the per-shape question.

### Files in /home/user/graceful/src/attack2/explore/game/
- gamecount.cpp, gamesparse.cpp: the exact DPs (dense and sparse).
- sim.cpp, hubpos.py: random play and the comparison models.
- reach.py, reachrule.py: reachable sets and the reachability-rule test.
- table.py: builds the G(n) table from counts.txt.
- shapecount.cpp, describe.py: games per shape (shapecount.cpp is a copy of src/growcount.cpp).
- counts.txt, big.txt, shapes.txt: run outputs.
- Compiled binaries sit in the same directory; they should not be committed.
