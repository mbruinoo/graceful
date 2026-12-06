<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Rule 33 and the stems-ending-in-hubs trees: report

**What was found.**
1. **All six undecided S(K,2,M) trees on the Conjecture F33 list now have rule-33 builds.** A seventh tree from the list, with stems of length 1, has one too. Each build is stored as a certificate, and each was re-checked by the folds checker (`lib.replay` + `verify_rule.obeys(...,33)`) twice: once on f33sat's tree and once on a separately generated tree. So **7 of the 20 undecided trees are settled for F33**, and 13 remain undecided.
2. **Almost none of the §20 builds obey rule 33.** Only the J = 3 builds do: Theorem 20.3's J = 3 formula, Rule U and Rule E, for every M checked (M ≤ 200). Their Lemma 20.4 versions for J = 4 also obey it. Every other §20 family breaks at the first mid–hub bracket.
3. **The failure covers the whole §20-style class, not just the formulas.** The class is: centre at 0, every mid among the top 2K labels, every hub in 1..2K. Inside it, rule-33 builds stop existing at small M: K = 4 has none for M ≥ 5, and K = 5, 6, 7 have none for M ≥ 3 (as far as checked; table below). The builds that work leave this class.
4. **No obstruction was found (task 3).** Every S(K,2,M) attempted has a rule-33 build, so there is no candidate for "Fails".

### Task 2: the new certificates (`src/attack2/f33sat/found/`)
Same format as the `sph_*` files (`FOUND stems K A M n=.. labels ..`, 0-based labels, vertex order of `f33sat.py stems K A M`).

| file | tree | n | found by | opening (mirrored so the centre is low) | max runs / max holes |
|---|---|---|---|---|---|
| stems_5_2_11.txt | S(5,2,11) | 66 | tidy, 128M nodes, 466 s | centre 2, hubs {0,3,4,6,7} | 5 / 4 |
| stems_5_2_12.txt | S(5,2,12) | 71 | tidy, 298M nodes, 1015 s | centre 2, hubs {0,3,4,6,7} | 5 / 4 |
| stems_7_2_11.txt | S(7,2,11) | 92 | guided SAT | centre 2, hubs {0,3,4,6,7,9,10} | 7 / 6 |
| stems_7_2_12.txt | S(7,2,12) | 99 | guided SAT | centre 2, hubs {0,3,4,6,7,9,10} | 7 / 6 |
| stems_6_2_14.txt | S(6,2,14) | 97 | guided SAT | centre 2, hubs {0,3,4,6,8,9} | 7 / 6 |
| stems_8_2_10.txt | S(8,2,10) | 97 | tidy, 11M nodes, 19 s | centre 2, hubs {0,3,4,5,7,46,48,49} | 7 / 6 |
| stems_8_1_11.txt | 8 stems of length 1, hubs of 11 | 97 | tidy, 512M nodes, 745 s | – | 10 / 9 |

- **Why these were undecided before.** Plain `FREE=1 RULE=33 ./tidy 2000000000 1500` found four of them. So the old "undecided" status mostly reflected the old cap of 3M nodes and 60 s.
- **The common shape.** Every S(K,2,M) build that was mirrored has the same opening. The centre is at 2 and a hub at 0 takes the top leaves first, as in Rule E. Hubs sit at 3, 4 and nearby low cells, with sometimes a few hubs near m/2, and the mids are high.
- **The guided SAT search** fixes the centre and the set of hub labels on top of `f33sat.py` (`guided2.py`). It is fast inside the right class: S(5,2,M) with hubs {0,3,4,6,7} was found for every M = 6..11 and for M = 14 (39 s at M = 11). With hubs {0,3,4,6,7,9,10} it found S(7,2,M) for M = 4, 6, 11, 12.
- **No general formula yet.** The K = 7 builds at M = 11 and M = 12 look alike (same hubs; mids at m−8, m−10, m−12, m−13 against m−9, m−11, m−13, m−14; similar alternating deals), so a formula for all M may exist. I did not extract one. So there is still no "Rule E for more stems".

**Dead ends and runs that did not finish:**
- tidy ran about 28 min each with no answer on S(6,2,14), S(7,2,11) (two seeds) and S(7,2,12), and on stems 7×1/9, 6×1/14 and 7×1/12.
- Guided SAT answered NONE for these classes (centre 2 in all cases):

  | tree | hubs |
  |---|---|
  | S(6,2,6) | {0,3,4,6,7,9} |
  | S(6,2,14) | {0,3,4,6,7,10} |
  | S(6,2,4) and S(6,2,6) | {0,3,4,5,6,7} |
  | S(7,2,4) and S(7,2,6) | {0,3,4,5,6,7,8} |

- Guided SAT also answered NONE for S(5,2,4) and S(5,2,6) with the centre at 0, mids among the top 11 labels and hubs ≤ 12.
- Each NONE is exhaustive for its class according to the SAT encoding.

**Still undecided (13):** stems 7×1/9, 5×4/14, 6×1/14, 6×3/12, 7×1/12, 7×3/10, 7×4/9, 6×1/15, 6×3/13, 8×3/9, 7×1/13; spherically symmetric (4,4,4) and (9,9). Only 7×1/9, 6×1/14 and 7×1/12 were attempted here.

### Task 1: which §20 builds obey rule 33 (J ≤ 40, M ≤ 30, folds checker; `sweep.py`)
"Step s" means the s-th bracket after the first, which has length m − s.

| family | (J, M) tested | obeys | first break | max runs | max hole size |
|---|---|---|---|---|---|
| Thm 20.1, all 141 oriented Skolem sequences (J = 4, 5, 9, 12, 13) | 4,350 | only J = 4, M = 1 | step J (sometimes J+1): split into two long runs | 4, 6, 9, 13, 13 | 2, 2, 7, 11, 12 |
| Thm 20.6 layered hub-set (`coord_allj.fam`), J ≡ 0,1 (mod 4), 4..40 | 570 | none | step J = the first mid–hub bracket | 4 (J ≡ 0); (J+3)/2 (J ≡ 1) | J/2; J−2 |
| Thm 20.7 hooked hub-set, J ≡ 3 (7..39) and J ≡ 2 (10..38), M ≥ 2 | 493 | none | step J−1 | 4 (J ≡ 3); 7 (J ≡ 2) | (J−1)/2; J/2 |
| Thm 20.3, J = 3 | M ≤ 200 | **all** | – | 3 | 1 |
| Thm 20.3, J = 6 / J = 7 | 30 each | none | step 5 / step 8 | 5 / 6 | 4 / 4 |
| Rule U (J = 3) | M = 2..200 | **all** | – | 3 | 1 |
| Rule E (J = 3, even M) | M ≤ 200 | **all** | – | 1 | 0 |
| Lemma 20.4 version of each | 5,382 pairs | exactly when its base obeys | base break + exactly M+2 | same as base | same as base |

- **Where the hub-set and Skolem builds break.** The J mids are laid down from the top by staircase steps. The first hub then lands inside [1, 2J], at a cell that is neither an end of the run [1, JM+J] nor one cell in from an end. That splits the run into two long runs.
- **Lemma 20.4 keeps rule 33 (argument written, not refereed).** The added stem uses M+2 staircase steps (top leaves, then the mid, then the centre at 1). Then the old first bracket (1, m′+1) is an S step. The unused set is then exactly the old starting set shifted by 1, and rule 33 depends only on the unused set and the hole order. All 5,382 pairs agree.
- **Rule U obeys rule 33 for every M (argument written, not refereed; Observation for M ≤ 200).** With m = 3M+6, the bracket lengths go in this order:
  - lengths m−1..m−7: S, K1 (hole 1), K1 (hole m−2), S, fill m−2, S, S;
  - lengths m−8..2M+1: hub 3 takes 3M+1 down to 2M+4 by S steps from the right end, partner b − t = 3 throughout;
  - lengths 2M..3, in pairs: hub 2 takes the cell one in from the right end (K1, which opens a hole), then hub 4 fills that hole, the rightmost one;
  - finally, length 2 fills the hole at 1 (now the only hole) and length 1 is an S step.

  So at most 2 holes and 3 runs at any time. Theorem 20.3's J = 3 build traces the same way (`trace.py h 3 M`).

### Task 3: the §20 class (Observation, exhaustive within the class)
Class: centre at 0, mids among the top 2K labels, hubs in 1..2K. Searched with `dfs33.py`, an independent exhaustive search whose finds are re-verified by the folds checker; each case was capped at 300 s.

| | M=1 | M=2 | M=3 | M=4 | M=5 | M=6 | M=7 | M=8 |
|---|---|---|---|---|---|---|---|---|
| K=3 | yes | yes | yes | yes | yes | yes | yes | yes |
| K=4 | yes | yes | yes | yes | none | none | none | none |
| K=5 | yes | yes | none | none | none | none | none | none |
| K=6 | yes | yes | none | none | none | timeout | timeout | timeout |
| K=7 | yes | yes | none | none | timeout | timeout | timeout | timeout |

- The SAT encoding agrees on all four cross-checked cases: none for (4,5), (5,3), (5,4) and (5,6); found for (4,4).
- **There is no proof of this pattern.** The heuristic reason: once the hubs are low, every leaf step at the right end reaches the hub at a − 1 − H (S) or a − 2 − H (K1), where H is the number of open holes. Visiting K hubs therefore needs about K open holes. Rule 33 fills right-hand holes oldest first, which forces (number of right holes) ≤ (number of left holes). I did not turn this into an argument.
- This is a statement about one class, not about the trees. It is not a "Fails".

### Code (`src/attack2/explore/rule33/`; nothing committed, no binaries left)
- **Task 1:** `families.py` (all §20 builds plus Lemma 20.4), `stats.py`, `sweep.py 40 30 out.pkl` (about 70 s), `summarize.py`, `trace.py`.
- **Searches:** `gen_stems.py` writes tree lines for tidy; `guided_sat.py`, `guided2.py` and `guided3.py` are the domain-restricted `f33sat` searches; `dfs33.py` is the independent search; `classscan.sh` runs the §20-class scan.
- **Saving and checking:** `save_found.py`, `recheck.py` (re-checks every `found/` file with the folds checker on an independently built tree), `fromlab.py`.

Reproduce a certificate with `python3 guided2.py 7 11 2 "0 3 4 6 7 9 10"` (S(7,2,11)). For tidy, use `FREE=1 RULE=33 ./tidy 2000000000 1500 < tree` with the tree from `gen_stems.py 5 2 11`.

The README §19 Folds bullet still says these trees are undecided; that bullet and its count of 20 need updating by whoever edits the README.
