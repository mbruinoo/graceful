# Expectations, written before each run

1. Exact openings, n = 12 (`op CLASS --opening 8`), live fraction by s.
   Expected: start edges (s = 2) live in most trees for N/B/A (above 80 %), lower for T2-only; the fraction falls with
   s to about 50 % at s = 8 in N, higher in A.
   Actual T2-only (written after): s = 2 96 %, s = 8 45 %. N: 100 % / 54 %; B: 100 % / 71 %; A: 100 % / 73 % (s = 2 / 8).
   Right in shape; start edges are even more often live than expected.
2. Features (mine.py). Expected: the demand-at-an-end features (largest remaining demand on an end dot; an end dot
   with demand) raise P(live) by 15 to 30 points but none is necessary; containing the centre / centroid matters
   little at s = 2 but helps at s = 8; no feature is exactly necessary except "extendable" (live implies extendable).
   Actual: largest demand on an end dot raises P(live) by 30 to 35 points at 8 dots (A, n = 12: 0.93 against 0.59), more
   than expected; nothing but extendability is necessary (right); centroid/centre matter little (right).
3. Sampled openings (`sample.sh`), random class walks (single insert or two-leaf move with probability 1/2 each when
   both exist), liveness by restarted search from the opening (cap per decision 2 s at 30 dots, 4 s at 50).
   Expected: at 50 dots, class N, live fraction about 85 % at s = 2, 70 % at s = 4, 50 % at s = 6, 30 % at s = 10, with
   many undecided at s >= 6; class A clearly higher (about 70 % at s = 10). At 30 dots higher in both.
   Actual: N at 50, s = 10: 12 live, 128 dead, 109 undecided (far worse than expected); A at 50: 54 % of decided at
   s = 10 (worse); 30 dots not higher than 50 (A 51 %, N 17 % at s = 10 of decided).
4. Chain rule M ("every line keeps a vertex of largest remaining demand on an end dot", `--rule opening=n:maxend`),
   exhaustive over all trees. No expectation was written before this run (recorded here afterwards, honestly: I would
   have guessed a failure near n = 10 in N and 12 in A). Actual (written after): N holds n <= 13, fails at 14 on one tree (the endgame's X tree);
   B and A hold n <= 17 (48,629 trees). Stronger variants (monotone, valley, two ends) fail at 9 or 10.
5. Leaf-adding form (`leaflast.py A n opening=n:maxend`): no expectation written before the run. Actual: A holds n <= 13 (star excluded as an artefact); N fails at 9 (and holds n <= 13 without M).
6. Benchmark with M (`bench.sh`, the bigbuild sets, caps 20 s at 50 and 30 s at 100, 4 at a time).
   Expected: whole-chain M in class A at 100 dots: 43 -> 45 +- 4 (M cuts more than half of the moves at each level
   and keeps most live lines); N at 50 with jump: 58 -> 55 to 58; prefix-only M (first 20 dots): within 3 of baseline.
   Actual (written after): A at 100 with M 32 (wrong), first-20-dots M 25 (wrong); N at 50 with M 41, first-20 46
   (wrong). Soft preference (`--qw`, added after the rule failed; no expectation written): A at 100 49 and 46 with
   seed 1, 45 and 47 with seed 2, baseline 40 and 46; lobsters 10/10 in all four Q runs against 4 and 7.
