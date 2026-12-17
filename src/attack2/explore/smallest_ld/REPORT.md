# Smallest tree with no L + D build: partial search (17 Dec 2026, stopped on request)

**Result.** No tree with fewer than 52 vertices was found without an L + D build. S(5,20,26) (n = 52) is still the
smallest known failure. That proves nothing about smaller trees: the run stopped with 1,165 targeted trees on 30–50
vertices still undecided. None of them came back "exhausted". They are undecided because the fast mode timed out
on them.

* **All trees on n ≤ 20 have an L + D build.** This is an Observation, exhaustive over all non-isomorphic trees:
  123,867 at n = 18, 317,955 at n = 19 and 823,065 at n = 20. The fast mode built every one of them, so there are
  no leftovers. The D-only bound n ≤ 17 is in README §15.
* **All 4-leg spiders with 18 ≤ n ≤ 50 have an L + D build** (11,067 trees, exhaustive over the family; Observation).
  The fast mode built 10,610 of them. The other 457, which start at S(5,5,9,18) with n = 38, were built by
  `EXACT=1` with ordering 0. Each took at most about 45 s.
* Every build written here was replayed from the definitions by `../search2/verify_chain.py`. That is 488 chain
  files in `chains/`, and all of them pass.
* No search finished as `exhausted`, so the independent program (`ldsearch_ref`, built from
  `../referee_ld_spiders/ldsearch.cpp`) had nothing to confirm and was not used.

## Per family

Each row was first searched in fast mode: `./ldsearch 1 1000 4`, which is HEUR 4 with a 1 s cap, D moves at every
gap pair and randomised restarts. The leftovers were then searched in EXACT mode: `EXACT=1 ./ldsearch 600 1000 0 7
chains`. "Undecided" means the fast mode timed out and the EXACT queue never reached the tree.

| Family (generator `fam.py`) | Range | Coverage | Built | Exhausted | Undecided (smallest n) |
|---|---|---|---|---|---|
| all trees | n = 18, 19, 20 | exhaustive | 1,264,887 | 0 | 0 |
| 3-leg spiders | 5 ≤ n ≤ 55 | exhaustive (earlier run, `../search2/exact138.out` plus the D-only verdicts) | all but 5 | 5, smallest S(5,20,26), n = 52 | 0 |
| 4-leg spiders `sp4` | 18–50 | exhaustive | 11,067 | 0 | 0 |
| H-trees `H` (two centres joined by a path, two legs each) | 18–35, plus the first 1,815 of the 6,564 at n = 36 | exhaustive to 35 | 41,789 | 0 | 0 |
| H-trees, 1-in-20 sample `Hc` | 18–50 | 13,232 sampled | 12,899 | 0 | 333 (n = 42) |
| double spiders `dsp`, 2–4 legs per centre | 18–50 | 300 random per n | 9,611 | 0 | 289 (n = 39) |
| lobsters with one leaf per inner vertex `lob1` | 18–50 | about 200 random per n | 6,068 | 0 | 543 (n = 37) |
| bare path ending in two legs of length 2 `bare22` | 18–50 | 200 random per n | 6,600 | 0 | 0 |
| caterpillar plus one long leg `catleg` | 18–50 | 200 random per n | 6,478 | 0 | 122 (n = 30) |
| thin random trees `thin` (≤ 6 branch points, subdivided) | 18–50 | 300 random per n | 9,869 | 0 | 31 (n = 42) |
| 5-leg spiders, 1-in-5 sample `sp5` | 18–43 | 2,268 sampled | 2,189 | 0 | 79 (n = 35) |
| 6-leg spiders, subdivided stars, `twolong`, `tscale` | — | files generated, not run | — | — | — |

**Tourney failures** (`../tourney/TOURNEY.md`). The listed counterexamples all have n ≤ 15, so the D-only
Observation for n ≤ 17 already covers them. The `tscale` family, which stretches their skeletons to 18–50 vertices,
was generated but not run.

**Undecided trees.** The full lists are the `fam/*.left` files, minus the trees already built in
`exact/q1_exact.out`:

* catleg: 122, starting at n = 30
* sp5: 79, starting at n = 35
* lob1: 543, starting at n = 37
* dsp: 289, starting at n = 39
* Hc: 333, starting at n = 42
* thin: 31, starting at n = 42

The EXACT queue `exact/q1.txt` holds the dsp, Hc and lob1 leftovers sorted by n. The run stopped after 31 of its
1,196 trees, all of them built (lobsters on 33–37 vertices).

**Expectations against outcome** (from `EXPECTED.txt`):

* X1 was right: no failure at n ≤ 20, and in fact no leftovers at all.
* X2 was right: every 4-leg spider up to n = 50 is built. However, 457 of them needed EXACT, from n = 38.
* X3 is still open.
* X4 was wrong in part. Lobsters and caterpillar-plus-leg are hard for the fast mode at 1 s. Every EXACT run on
  them so far built quickly, so the hardness looks like a weakness of the heuristic, not a failure of the moves.

## How to continue

1. Run EXACT on the undecided trees in increasing n, starting with catleg at n = 30. Build its queue with the
   `awk` filter of `fam/catleg.left` against `fam_catleg.txt`, as was done for `exact/q1.txt`.
2. Run the rest of `fam_H36_43.txt`, which is all H-trees on 36–43 vertices.
3. Run `sp6`, `twolong` and `tscale`.
4. Run all trees at n = 21: `./run2.sh 21 all`, which takes about 25 min on 2 cores.
5. Confirm any `exhausted` verdict with `ldsearch_ref` (the referee program handles n ≤ 60).

## Commands

```sh
g++ -O2 -o ldsearch ldsearch.cpp                       # identical to ../search2/ldsearch.cpp
./run2.sh 20 all                                        # all trees on n vertices, 2 parts, HEUR 4 at 1 s
python3 fam.py sp4 18 50 > fam_sp4.txt; ./runfam.sh sp4  # one family, fast mode -> fam/sp4.sum, fam/sp4.left
EXACT=1 ./ldsearch 600 1000 0 7 chains < exact/sp4_left.txt > exact/sp4_exact.out
python3 ../search2/verify_chain.py chains/*.chain       # 488 chains verified from the definition
```

Family files used:

* `fam_sp4.txt`, `fam_H.txt` (n 18–50), `fam_subst.txt` and `fam_sp6.txt` (n 18–30): `python3 fam.py FAM 18 50`.
* `fam_dsp.txt`: `dsp 18 50 300`.
* `fam_lob1.txt`, `fam_bare22.txt`, `fam_catleg.txt`: each with `18 50 200`.
* `fam_thin.txt`: `thin 18 50 6300`.
* `fam_twolong_full.txt`: `twolong 18 51 7`.
* `fam_tscale.txt`: `tscale 18 50 20`.
* Samples: `fam_Hc.txt` takes lines with `NR%20==1` of `fam_H.txt`, `fam_sp5.txt` takes `NR%5==1` of
  `fam_sp5_full.txt`, and `fam_twolong.txt` takes `NR%3==1`.

The random families use seed 1.

## Files

These are in `src/attack2/explore/smallest_ld/`:

* Notes: `EXPECTED.txt` (two dated sections) and `REPORT.md`.
* Scripts: `fam.py` (generators, with `twolong` and `tscale` added), `gen_part.py`, `run2.sh`, `runfam.sh`,
  `run_all.sh` (from the first attempt, superseded by `run2.sh`) and `chk.py`.
* Results: `all/*.sum`, `all/*.left` (empty), `fam/*.sum`, `fam/*.left`, `exact/*` and `chains/*.chain`.

**Do not commit** the binaries `ldsearch` and `ldsearch_ref`, or these files over 1 MB, which can be regenerated
with `fam.py`:

* `fam_H.txt` (64 MB)
* `fam_H36_43.txt` (18 MB)
* `fam_sp5_full.txt`, `fam_twolong_full.txt`, `fam_Hc.txt`, `fam_sp4.txt`, `fam_dsp.txt`, `fam_thin.txt`
* `fam_twolong.txt`, `fam_tscale.txt`, `fam_bare22.txt`, `fam_catleg.txt`, `fam_sp5.txt`, `fam_lob1.txt`
