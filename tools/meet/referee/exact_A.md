# Referee A on src/blurred/EXACT.md (31 Dec 2026)

**Verdict: stands, with small repairs to the statement and the prior-work section.** I found no gap in Theorem A or Theorem B.
One reader; reader B has not passed it, so it is not yet Proved.

## The theorem, exactly

Tree on n nodes, at most Δ ≥ 2 edges at a node. Root it, take a depth-first order (largest subtree last), let w be at least Δ and at
least every cut (w ≤ (Δ−1)log₂n + Δ will do). Take any integer C ≥ 10⁶Δ⁶w. Then there is a one-to-one numbering by 0..n−1 (depending on C) such that:

* cut the lengths 1..n−1 into (0,C], (C,2C], ..., and let r be what is left at the top;
* if r ≥ C/2 it is its own block: r lengths, r edges (**not C**);
* if r < C/2 it joins the block below: C+r lengths, C+r edges;
* every other block has exactly C edges.

Weaker than a hasty reading in these ways:

* The blocks are **fixed, aligned** blocks, not every window of C consecutive lengths. "Every block of C consecutive edge lengths" must not be read as sliding.
* It says nothing on whether lengths are distinct (inside a block they may all be equal as far as the theorem goes).
* It is empty when n−1 < 3C/2. At Δ = 3, C ≥ 7.3·10⁸·w: with the general bound on w, n must be around 10¹¹.
  Asymptotically it is not vacuous (C = O(ln n) for fixed Δ).
* "Constant C for lobsters and k-distant trees" needs bounded Δ, and a constant depending on Δ and k.

## Checks by reading

* **Theorem A.** One-to-one; (F); the cut bound (a non-last child has at most half the subtree); prefix edges are longer than t, outside
  edges are not. So e(t) ∈ [−1, c(K)−1]. Correct.
* **Facts 1, 2, 3.** Correct. Fact 3: windows of different boundaries are at least C−2W apart, so their nodes are never adjacent, and every
  altered length stays within 2W ≤ C/4 of t. K−W ≥ 0 and K+W ≤ n−1 both hold.
* **Drop, lift.** All four strict or non-strict inequalities hold with b = 2Δ(R+λ)+λ.
* **Unit move.** Changes −1, +deg w′, 0 as stated. y′ exists as a number of colour 1; 2λ ≤ k′−K ≤ 20Δ²λ+2Δλ ≤ R.
* **Cases.** Case 2's counts hold (at most about 109Δ²w nodes are not local of degree 2, under the stated 160Δ²w). Each low node serves at most Δ
  values of v, so w′ has enough candidates. Moves at one boundary use one colour and distinct nodes, so their changes add. Every value
  e ∈ [−1, w−1] is reached in all three cases. Constants: b+λ ≤ W ≤ C/8 holds for Δ ≥ 2.
* **Ends.** Only boundaries t ≤ n−1−C/2 are repaired; e(0) = e(n−1) = 0. n−1 < 3C/2 is one block.
* **§4.** The lobster order (spine child last) has cut at most (Δ−1)(k+1)+1, and the proof uses only "depth-first with cuts ≤ w".

## Own program

[`work_exact/exact.cpp`](work_exact/exact.cpp), written from the text before looking at the writer's programs (which I did not read or run).
It builds the order and numbering, checks e(t) ∈ [−1, c−1] at **every** t, chooses moves by the text's cases, recounts each move from the edges,
and recounts one-to-one and every block at the end.

**Scaled:** the true constants do not fit a computer. Only λ is scaled down from 1000Δ³w (given on the command line); R, b, the windows and the
thresholds 2w are the text's formulas; C = 480Δ³λ (= 8W). So this tests the lemmas and the case logic, not the constant 10⁶.

Usage: `exact shape Δ n λ seed [norepair|shortb]`. "wrong" = a move whose counted change differs from the lemma's.

| n | Δ, λ | shapes | wrong moves | boundaries failed |
|---|---|---|---|---|
| 20,000,000 | 3, 60 | random, deep random, binary, binary with long paths, spider (3 legs), lobster, comb, mixed, path from the middle | 0 | 0 |
| 20,000,000 | 3, 40 and 4, 30 (3 seeds) | subdivided binary, paths up to 80λ (all Case 2, with the unit move) | 0 | 0 |
| 30,000,000 | 4, 80 | random, binary | 0 | 0 |
| 100,000 | 3, 4 and 7 (5 seeds, 10 shapes, 100 runs) | as above plus path | 0 | 13 runs, all at λ = 4 |

The 13 failures are all "no partner left in P⁺": a region of 5 positions is far below the λ/(2Δ) − 4w the proof requires. Smallest form:
`exact binary 3 100000 4 1`. Theorem A held in every run.

Controls: with no repair, 23 of 26 blocks are wrong (`binary 3 20000000 60 1 norepair`). With b cut to R/2, 132 of 132 moves miscount
(`... shortb`), and 778 of 796 on the subdivided tree. So the checks can fail.

## Small repairs

1. State "aligned blocks" and the two top-block cases in Theorem B and its title sentence.
2. §8 misses the nearest results. [Adamaszek, Allen, Grosu, Hladký](https://arxiv.org/abs/1608.01577) (abstract and snippets): distinct lengths
   with labels up to (1+γ)n, degree o(n/ln n). [Letzter, Pokrovskiy, Williams, *On the gracesize of trees*](https://arxiv.org/abs/2511.11331)
   (theorem statements and a fetch-tool summary of most of the text): **every** large tree has a bijective numbering with (1−ε)n distinct lengths.
   On distinct lengths A and B give only order n/w and n/C, far weaker. Their property (exact block counts) is a different one; I did not see it
   in that summary.
3. For caterpillars the §1 numbering is, as far as I can see, the classical Rosa α-labelling; say so. Theorem A is its extension with error ±w.
4. §5: "cannot be repaired by moving few numbers" is a heuristic, not a theorem; with the merged top block the bound (2C+1)n² needs an O(C²n) term.
5. §6 (the writer's runs) was not checked here.

## Prior-work search (short)

Four web searches, one paper fetched; LITERATURE.md and notes/public_work_survey_26dec.md searched by keyword. Exact aligned-block counts, or the
±w interval count for a depth-first numbering: not found. Also near: [Rosa, Širáň](https://doi.org/10.1002/jgt.3190190207) on α-size (in our
LITERATURE.md as read in full; I did not reread it).

## On "major"

The argument is short and elementary and looks right. It is a coarse form of gracefulness: it controls how many edges fall in each long block, not
whether two edges share a length. It does not bound the number of repeated lengths usefully, and I see no route in the text from it to graceful.
