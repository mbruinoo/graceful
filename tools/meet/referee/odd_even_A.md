# Referee A: the odd-even law (`src/zeronode/WRITEUP.md`), 30 Dec 2026

**Verdict: stands.** No gap found, no counterexample. The remarks below are optional improvements; none is a repair. (Referee: an AI model, Sonnet.)

## The argument, step by step
1. Graceful: numbers 0..n-1, lengths exactly 1..n-1, so the lengths and the numbers both add up to n(n-1)/2.
2. |x - y| = x + y mod 2, so the lengths add up to the sum of deg(v) f(v) mod 2.
3. Subtracting, the sum of (deg(v) - 1) f(v) is even, that is, the numbers on the even-degree nodes add up to an even number. Correct.
4. If those nodes are exactly u and w and the edge uw is the longest, {f(u), f(w)} = {0, n-1}, so the sum is n - 1. This is odd because n is even. Correct.

## Hypotheses
* **"n is even" is used but follows from the other hypothesis.** The number of odd-degree nodes is even, so the number of even-degree nodes has the parity of n. Exactly two forces n even.
* **"They are neighbours"** is needed only so that there is an edge uw. The count does not use it: for any two such nodes, f(u) and f(w) have the same parity, so they never carry 0 and n - 1.
* **The conclusion can be stronger:** in every graceful labelling the edge uw has even length (not 1, not any odd length).
* **n = 2:** no node has even degree, so the hypothesis fails and nothing is claimed. The law is true for every n; the smallest tree it applies to is the path of 4 nodes (middle edge).
* **"Exactly two" is needed:** with more than two even-degree nodes, an edge between two of them can be the longest (found from 5 nodes on).

## Print (from this repository only; no web)
`notes/literature_inner_25dec.md` section 11 quotes Anick 2016, Lemma 2: the number of even-degree nodes with odd numbers is even. The law is an immediate consequence of that lemma;
the credit in the write-up is consistent with it. Theorem 3 there is the case of one even-degree node. I did not open the paper.

## What I ran
Own program (`/tmp/claude-0/s/074123118019/scratchpad/oe.py`, plain Python, not kept in the repository): one starting number for each length 1..n-1, keep those that form a tree.
This lists every graceful labelling of every tree, shares no code with `src/zeronode`, and does not assume the law.

| n | graceful labellings | trees with exactly two even-degree nodes | of these, the two are neighbours | law broken |
|---|---|---|---|---|
| 4 | 4 | 1 | 1 | 0 |
| 6 | 40 | 3 | 2 | 0 |
| 8 | 752 | 12 | 7 | 0 |
| 10 | 23,576 | 38 | 18 | 0 |
| 12 | 1,112,032 | 134 | 55 | 0 |

All n from 2 to 11 were run (all trees seen up to 10 nodes: 1, 1, 2, 3, 6, 11, 23, 47, 106); odd n have no such tree. At n = 12 only the trees meeting the hypothesis were counted. The step-3 identity held in every labelling,
and in none did the two even-degree nodes (neighbours or not) get numbers of different parity. The counts 7, 18, 55 agree with the "forbidden by the law" column at 8, 10, 12.

## One thing to fix outside the statement
`src/zeronode/all.cpp` and `big.cpp` answer "no" from the law **without searching** (function `can`; the comment in `all.cpp` says "proved"). So the "forbidden by the law" counts there are
not independent evidence for the law, and a "parity law contradicted" count from `edges.py` or `nonleaf.py` cannot be other than 0 on those files. The write-up does not claim otherwise, but a second program should not copy the shortcut without saying so.
(My run covers the law itself to 12 nodes, not the 158 cases at 14.)
