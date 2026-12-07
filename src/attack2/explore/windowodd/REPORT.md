<!-- Helper hand-back, saved verbatim by the coordinator. -->

Odd window 4m+3 ≤ k ≤ 6m+1: top blocks of length-2 legs at offset m

## What was found

I found two explicit families. Together they cover every odd k from 4m+3 to 6m−3 for every m ≥ 3, and also k = 6m−1 for every even m. That leaves one or two values of k per offset m ≥ 3 without a construction: always k = 6m+1, plus k = 6m−1 when m is odd.

- **Family G.** For m ≥ 3 and 0 ≤ v ≤ m−3, G(m, v) is a top block with k = 4m+3+2v legs. So it covers k = 4m+3, 4m+5, …, 6m−3 for every m ≥ 3. **Proved** (complete written argument below, not yet refereed). It uses the Proved explicit solution of CP(h,s) (`../cpsum`, README §"the whole band").
  - Checked from the definition with my own checker (`check.py`) for every 3 ≤ m ≤ 300 and every v: 44,551 blocks, 0 failures.
  - Cross-checked with the independent `../window/core.check` for m ≤ 200: 0 failures (`log_G300.txt`).
- **Family T1.** For even m ≥ 2, T1(m) is a top block with k = 6m−1 legs. **Proved** (argument below, not yet refereed). Checked with `check.py` for every even m with 2 ≤ m ≤ 300: 150 blocks, 0 failures.
- **The cells still open have solver blocks.** k = 6m+1 for all m, and k = 6m−1 for odd m, exist for every 3 ≤ m ≤ 24: 33 blocks found by CP-SAT, all in the same 3-cycle frame W3 and each checked from the definition. **Observation (m ≤ 24).** I found no explicit pattern for them (dead ends 1–3).

Both families live in one new frame: the mirror frame of family E with a 3-cycle gadget (W3). Before this run there was no explicit odd-k family inside 4m+3 ≤ k ≤ 6m+1.

## The W3 frame and the frame lemma

**Parameters.** k = 2t+3, B = m+t, R = 3t+6. The labels are X = [m+1, B] together with a region B+r for r ∈ [1, R]. The top label is B+R = m+2k. The mirror is μ(r) = R+1−r.

**Data.**
- P ⊂ [1, R], μ-symmetric, with |P| = t.
- β: P → X, a bijection.
- D = {p − β(p)}.
- Gadget outers a, b, c (relative to B) with a+b+c = 2t+7−m. Their relative label set is Γ = {a, b, c, a+b+B, b+c+B, c+a+B}.

**Legs.**
- For each p ∈ P, a difference leg: outer B+p, d = β(p), inner B+(p−β(p)).
- For each p ∈ P, a sum leg: outer β(p), d = B+μ(p), inner β(p)+B+μ(p) = B+μ(p−β(p)).
- Three gadget sum legs: a→b (outer B+a, d = B+b, inner = outer + d), then b→c, then c→a.

**Frame lemma.** If Γ, P, D and μ(D) tile [1, R], then these legs form a top block at offset m with k legs.

Proof:
- The labels are X (from the sum-leg outers) plus B + (P ∪ D ∪ μD ∪ Γ). These are all distinct, and the count is t + 3t + 6 = m+2k − m.
- The inners and d's together are X (the β's) plus B + (μP = P) plus B + {a, b, c} plus B + (D ∪ μD ∪ the gadget inners). That is the same tiled set, so each number appears once.
- For a difference leg, d = β(p) ≤ B < B + D(p).
- For a sum leg, inner = outer + d > d.
- The sum a+b+c = 2t+7−m gives b+c+B = μ(a) and so on. So Γ is μ-symmetric, and b+c+B = R is the top label.

## Family G(m, v): m ≥ 3, 0 ≤ v ≤ m−3, k = 4m+3+2v

**Parameters.** t = 2m+v, B = 3m+v, R = 6m+3v+6, n = 2m−v−4.

**Gadget.** a = 1, b = m+1, c = 2m+2v+5. Then Γ = {1, m+1, 2m+2v+5, 4m+v+2, 5m+3v+6, R}.

**β** has three parts:
- Bottom wing: m+3+2i → m+1+i for i = 0..v+1. This gives D = [2, v+3] and X-image [m+1, m+v+2]. Its P is the teeth G = {m+3, …, m+2v+5}.
- Top wing: 5m+3v+4−2i → 3m+v−i. Its P is μ(G). This gives D = [2m+v+3, 2m+2v+4] and X-image [3m−1, 3m+v].
- Core: 2m+2v+5+i → 3m−1−σ(i) for i = 1..n, where σ solves CP(m−1, v+3). Its P is [2m+2v+6, 4m+v+1], which is μ-symmetric, and its X-image is [m+v+3, 3m−2].
  - CP gives {i+σ(i)} = [c−h, c+h] minus the comb {c−s+1, …, c+s−1}, with c = n+1.
  - Hence D = (2v+6−m) + (i+σ(i)) = [v+4, 2m+v+2] minus {m+1, m+3, …, m+2v+5}. Those removed values are exactly Γ's m+1 together with the teeth G.

**Tiling.**
- X is covered: [m+1, m+v+2] ∪ [m+v+3, 3m−2] ∪ [3m−1, 3m+v] = [m+1, B].
- L = [1, 2m+2v+5] is tiled by, in order: 1 (Γ), then [2, v+3] (bottom-wing D), then [v+4, 2m+v+2] (core D interleaved with the comb {m+1 from Γ, the teeth G}), then [2m+v+3, 2m+2v+4] (top-wing D), then 2m+2v+5 (Γ).
- The middle [2m+2v+6, 4m+v+1] is the core P.
- μ(L) = [4m+v+2, R] is tiled by the mirror images.
- Edge conditions: the comb lies inside the core D-interval exactly when m+1 ≥ v+4 and m+2v+5 ≤ 2m+v+2. Both say v ≤ m−3. This is also the CP range s = v+3 ≤ h+1 = m, and n ≥ m−1 ≥ 2.
- The frame lemma finishes the proof.

Code: `famg.py` (`G_beta`, `G_legs`).

## Family T1(m): m even, k = 6m−1

**Parameters.** t = 3m−2, B = 4m−2, R = 9m. Gadget (1, m+2, 4m), so Γ = {1, m+2, 4m, 5m+1, 8m−1, 9m}.

**β** has three parts:
- Bottom wing: m+3+2i → m+1+i for i = 0..m−1. This gives D = [2, m+1], X-image [m+1, 2m], and P = the odd numbers m+3, …, 3m+1 (odd because m is even).
- Core (identity CP): 4m+1+i → 3m−1−i for i = 1..m−2. This gives D = {m+4, m+6, …, 3m−2}, X-image [2m+1, 3m−2], and P = [4m+2, 5m−1], which is μ-symmetric.
- Top wing, for j = 0..m/2−1:
  - 8m−2−4j → 4m−3−2j, with D = 4m+1−2j (the odd numbers 3m+3..4m+1);
  - 8m−4−4j → 4m−2−2j, with D = 4m−2−2j (the even numbers 3m..4m−2).
  - Its X-image is [3m−1, 4m−2] and its P is the even numbers in [6m, 8m−2], which is μ of the bottom teeth.

**Tiling of L = [1, 4m+1].**
- 1 (Γ), [2, m+1] (D), m+2 (Γ).
- On [m+3, 3m+1], the odd numbers are teeth and the even numbers m+4..3m−2 are core D, with 3m from the top-wing D.
- On [3m+2, 4m+1], the even numbers up to 4m−2 and the odd numbers 3m+3..4m+1 are top-wing D, and 4m is Γ.
- Then the core P [4m+2, 5m−1], then μ(L) = [5m, 9m].
- Every case uses m even, through the parities of the teeth and the paired top wing.
- The frame lemma finishes the proof.

For odd m, the paired top wing cannot be completed (DFS returns none for m = 3, 5, 7, 9).

Code: `famt.py` (`T1_beta`, `T1_legs`).

## Coverage map of the odd window, m ≤ 60

Output of `python3 coverage.py 60`. Each row lists k = 4m+3, 4m+5, …, 6m+1. Every lettered cell is built and checked with `check.py`:
- G = family G
- T = family T1
- b = topblock4 recursion for m = 1 and 2, re-checked here
- . = no explicit construction

```
  1 b
  2 bb
  3 G..
  4 GGT.
  5 GGG..
  6 GGGGT.
  7 GGGGG..
  8 GGGGGGT.
  ...      (same pattern: G for v <= m-3, then T. for even m, .. for odd m)
 59 GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGG..
 60 GGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGGT.
cells 1830: G 1711, T 29, b 3, open 87; check failures []
```

All 87 open cells are k = 6m+1 for m ≥ 3, or k = 6m−1 for odd m ≥ 3. For m ≤ 24 each of them has a checked solver block in `open_blocks.json`, made by `solver_open.py` from the W3 frame (`wg.py`).

## Dead ends

1. **k = 6m+1, structured attempts.**
   - w3top (gadget at ar = 1, slack 2) at m = 4, 5, 6, and with every ar at m = 4: nothing.
   - symloop structured search (symtop), m = 3..8: nothing.
   - A T1-like layout (gadget (1, m+2, 4m+2), m teeth, shifted identity core, DFS on the top wing; `t2try.py`), m = 3..9: nothing.
   - Fewest-piece W3 solutions at m = 5, 6, 7 (`wgt_*.txt`) have 9–12 irregular pieces, with no pattern.
2. **k = 6m−1, odd m.** Irregular W3 solutions exist; for example m = 5 with ar = 4 or 5. Structured searches found none: ar = 1 at m = 5, and slack 1 at m = 7.
3. **W2 frame** (a loop z, 2z inside the region). It needs k ≡ 4m+1 (mod 6). The solver finds blocks in every eligible case for m ≤ 9, but no explicit structure turned up.
4. **Pure-interval weighted skeletons** (`skel.cpp`, up to 5 classes) give only fixed ratios k/m, none of them strictly between 2 and 3.
5. **A mirror frame with a loop** forces the loop to be central (sum argument).
6. **symloop frame with a CP core and exact comb wings**: no solutions for odd k, m ≤ 9. The symloop frame is solver-feasible only near the top of the window, and its solutions there are unstructured.
7. **E's CP core reused in W2** (`w2e.py`): no wing matching exists.
8. **Parity blocks** (all outers of one parity) are infeasible for every m ≤ 7.
9. **3-cycle rotation core plus comb 2-cycle** (`tri.py`, `tricomb*`): no tilings.
10. **Surgery from E.**
    - With the same t: 7–9 legs change, and the core problem C(m) is feasible only at m = 6.
    - S1 bottom surgery from E(m+1, ·): 4–6 legs change, with no stable pattern, and E lacks the leg S1 needs.
11. **Q(m) subproblem for k = 4m+3** (`q4m3*.py`): solver-feasible for m ≥ 4, but superseded by G.
12. **The fattening lemma** ((m0, k0) → (m0·w+h, k0·w) with w = 2h+1) gives only a sparse set of cells.

## Files

All in /home/user/graceful/src/attack2/explore/windowodd/. Nothing was committed or pushed.

**Main files.**
- check.py: my independent checker.
- famg.py: family G, with its check; `python3 famg.py 300`.
- famt.py: family T1, with its check.
- coverage.py: the map above.
- solver_open.py: solver blocks for the open cells.
- open_blocks.json: those 33 blocks.
- so.txt: the solver log.
- log_G300.txt: the G check to m = 300 and the window/core cross-check to m ≤ 200.

**Solvers and frames.** wg.py (generic W3/WG solver), wgp.py, w3cp.py, w3cp2.py, w3pat.py, w3top.py, w3top_run*.py, genframe.py, symloop.py, symtop.py, sympieces.py, look1.py, look2.py.

**Dead-end files.** skel.cpp, skelpost.py, wings*.py, w2*.py, tri.py, tricomb.py, tricomb2.cpp, surg.py, recon.py, core1.py, parity.py, s1surg.py, q4m3*.py, zone.py, t1.py, t2try.py.

**Logs.** *.txt.

**Cleanup.** I deleted the compiled binaries skel and tricomb2, and the __pycache__ folders in windowodd/, ../window/ and ../cpsum/ (my imports created them). No background jobs of mine are still running.
