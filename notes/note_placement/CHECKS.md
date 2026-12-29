# Run of every check, 27 December 2026

**Quick mode: 14 passed, 0 failed, 7 min 42 s. Full mode: every check but one passed; `t1-readerB` was not run (time).**

`tools/check_all.sh quick|full [ID...]` (`list` shows the names). Set `SCRATCH_DIR` to a folder holding the files of
[DEPOSIT.md](DEPOSIT.md), or `SCRATCH_URL` for the store. Machine: 4 cores, 15 GB. This run used a local copy of
the files (`SCRATCH_DIR`), their SHA-256 verified. A pass means the command ended well and printed the counts that
`check_all.sh` expects. Theorem numbers are those of the [note](note.md); check names (`t1-…` and so on) are names only.

## Quick mode

| Check | What | Result | Time |
|---|---|---|---|
| `luiz` | Corollaries 1.1 and 1.2 (Luiz 7.2, 7.3, perfect matchings) | passed | 7s |
| `t5` | Theorem 1: subcubic lobsters with an alpha-labelling | passed | 1s |
| `t6` | Theorem 6 and §6 (tests of the hand proof) | passed | 44s |
| `t3a` | Theorem 4, letters 012 | passed | 74s |
| `t3b` | Theorem 4, letters 0123: step and base 41 to 42 (reduced) | passed | 207s |
| `tails` | Long tails (§5.2) | passed | 41s |
| `t4` | Theorem 5 (23 and 17 places) | passed | 24s |
| `t4-early` | Theorem 5, earlier form (1,000 places) | passed | 14s |
| `t1-follow` | Theorem 2: the hand text followed, 65 to 97 vertices; 1,000 built (reduced) | passed | 10s |
| `t1-search` | Theorem 2: every place by search alone, 16 to 18 (reduced) | passed | 2s |
| `tA` | Theorem A: end pieces, exclusions, hand text on a few words (reduced) | passed | 22s |
| `tB` | Theorem B and A′: search alone at 18 to 21, hand text read on a sample (reduced) | passed | 3s |
| `t2` | Theorem 3: size bounds and one range of certificates (reduced) | passed | 13s |
| `s42-small` | §42: overlap of the first two classes; perfect-matching lifts | passed | 0s |

## Full mode

Run in batches, some of them side by side, so times are only a guide. Some checks passed before the last edits to
`check_all.sh`, which did not change what they run.

| Check | What | Result | Time |
|---|---|---|---|
| `t5` | Theorem 1 | passed | 1 s |
| `t1-search` | Theorem 2, search alone, 16 to 31 | passed | 7 min |
| `t1-follow` | Theorem 2, hand text followed and built | passed | 1 min |
| `t1-refA` | Theorem 2, base 16 to 97, referee A | passed, see note 1 | 132 min |
| `t1-readerB` | Theorem 2, reader B's third set | **not run** (time; many hours) | |
| `t2` | Theorem 3 | passed | 26 min |
| `t3a` | Theorem 4, letters 012 | passed | 2 min |
| `t3a-make` | the same, its two lists made anew | passed | 25 min |
| `t3b` | Theorem 4, letters 0123 | passed | 7 min |
| `t3b-onB` | Theorem 4, referee on reader B's text | passed | 42 min |
| `t4`, `t4-early` | Theorem 5 | passed | under 1 min |
| `t4-make`, `t4-early-make` | Theorem 5, files made anew | passed | 1 min, 5 min |
| `t6` | Theorem 6 and §6 | passed | 1 min |
| `tails`, `tails-make` | long tails | passed | 1 min, 16 min |
| `tA` | Theorem A, base to 57 | passed | 110 min |
| `tB`, `tB-second` | Theorem B | passed | 5 min, 1 min |
| `luiz` | Corollaries 1.1 and 1.2 | passed | 8 s |
| `s31-allcat` | every caterpillar, 16 to 31 | passed | 28 min |
| `s42-small`, `s42-even` | README §42 | passed | 6 min |
| `s42-sameside` | §42, bare spine nodes on one side | passed | 77 min |
| `s42-wide` | §42, one side at most one ahead | passed (run 28 December) | 180 min |

Note 1. Referee A's `dir.cpp` leaves **8** demands of the word `001010101010101010101` open at 31 nodes, not the 3 in [their
report](../../tools/meet/referee/surplus2_A.md). The check first failed on the expected "3"; the expectation was changed and
applied to the saved log. A rerun of 31 nodes alone (28 December) gave the same 8; `perm.cpp` met all 8, and the labellings pass
[`check_settled31.py`](../../tools/meet/referee/surplus2_A/check_settled31.py). The report's counts are from an earlier version
of the program; the committed one is deterministic here. Nothing is left open.

## Faults found and fixed

* `check_new_trees/run.sh` failed when given a folder that did not exist.
* The second base of Theorem B (`nbase.cpp`) needs tables built by `tab.cpp` first; the command in `RESULTS.md` and the note now runs both.
* The programs that read the scratch store now accept `SCRATCH_DIR` (a local folder) in its place.
* Errors in the first version of `check_all.sh` itself (the `tB` sum, the `t3b` expectations, the `tA` command).

## Numbers quoted in the text that no command here reproduces

No theorem rests on any of them, as far as read; they were not changed.

* Note: "18,811 whole labellings at 54 to 120" (letters 0123). The referee's `run.sh` prints 15,212 and 9,460 for its two steps.
* Note: whole labellings "to 39,842 vertices" (large caterpillars). `check_inner/run.sh` builds none from 38,687 to 39,842.
* [inner proof file](../proofs/inner_25dec.md) §8: test counts from larger runs than `run.sh` makes.

## Not covered

* Referee's lobster degree-3 base, 22 to 40 nodes, is not repeated by reader B's command (the note says so).
* Four of the nine stored files cannot be remade by a check ([DEPOSIT.md](DEPOSIT.md)). They are in the repository since 29 Dec 2026 ([`data/`](data/README.md)); check `t3b` (quick) passed from
  that folder, without the store.
