# Referee A on the finish with plain leaves (31 Dec 2026)

Page: [`SWITCHES.md`](../../../src/blurred/SWITCHES.md). [Brief](../../../notes/briefs/2026-12-31_switches_referee_A.md). I wrote none of it. Programs: [`pattern.py`](work_switches/pattern.py), [`counts.py`](work_switches/counts.py) (own code; a few seconds each).

## Verdict

**Theorems 1 and 2 stand after repairs.** The repairs are small and are written out below: two wrong constants in (F-c), and one sentence in §0 that claims too much about m. No step of the argument changes, and no counterexample or gap was found. (S0) follows from (S4) and can be dropped.

## Repairs

**R1. (F-c), the number of candidate triples.** The page says at most 8h². The right bound is **12h²**. Let the kind of an element be slot, number or length.

* u a slot or number: a link f of the other of these two kinds gives p a length, 1 value; f a length gives p of the other kind, at most 2 values. So at most h lengths p and at most 2h others.
* u a length: at most 2h slots p and at most 2h numbers p.
* p and q must be of different kinds, and then e has 1 value if {p, q} = {slot, number}, otherwise at most 2.
* u, u′ both slots (or both numbers): 2·(2h·h·2) = 8h². Both lengths: 2·(2h·2h) = 8h². One slot and one number: 2h·2h + 2·(2h·h·2) = 12h². One slot (or number) and one length: 2h·2h + h·2h·2 + 2h·h·2 = 12h².

12h² is reached in the program for both mixed cases. The mean loss in one choice becomes 12h²·3·P³/n; the total is still O(h³P³/n) ≪ h²/P, because κ > 4c.

**R2. (F-c), the largest loss in one choice.** An added odd element may be p or q, not only p. Given p there are at most 8h triples (at most 4h values q in all; the count with e never exceeds 8h). Given q the same. Given e, at most 4h values p and then at most 2 values q, so 8h.
So an element spoils at most 16h, and B = 82·16h = 1312h. With λ = h²/(16P) the exponent is h/(20992P), not "at least h/(20000P)". It is still far more than log n.

**R3. "m may be n^(1−c) or any larger amount" (§0, item 1).** Not as stated.

* (S0) alone gives m ≥ 2n^(1−c).
* For random sets, Theorem 2 needs density τ ≥ n^(−c/200), so m of order at least n^(1−c/200).

Write: "m may be n^(1−c′) for a small fixed c′ > 0 (for random sets c′ = c/200), or more". Statement F asks only for some c > 0, so it is not hurt.

**R4. Wording, for reader B.**

* Lemma 2, Step 1: say that a₁, a₂, y₁, y₂ are representatives while a runs over leaves, and that there are m = |Y| ≤ n leaves in all. This is why several leaves at one number do not cost a factor P in "2n²".
* §3: the bound "added with probability at most P³/n" uses 82·2n/(n²/(4P²)) = 656P²/n, so it needs P ≥ 656. Fine for large n.
* §5: H″ depends on a random thinning; fix one outcome that has the degree property and all the ω-counts, then apply Theorem EGJ.
* §2, (S3): u and u′ may be two leaves at the same number. Theorem 1 needs that case. In Theorem 2 it does not occur.

## What was attacked, in the order of the brief

**1. (F-c) and "enough choices".**

* *Powers.* (F-a): mean h²/(nP) = n^(1−2κ−c) up to a constant, against a deviation n^(0.6). (F-b): mean h²/P against n^(1.6). (F-c): loss/main term is of order hP⁴/n = n^(4c−κ). All right.
* *Dependence on F¹.* F¹ is fixed first. After that every choice is uniform on a set whose size has a lower bound that holds for every past, because (S0), (S2), (S4) are properties of the given sets and the spoiled part is bounded by counting. So "probability at most P³/n given the past" is right, and the exponential inequality needs only this (e−1 < 1.72). No independence is used beyond that.
* *Room.* Spoiled pairs O(hn) against n²/P; spoiled values t O(h) against n/P. The reserve has at most 730h elements in each part (10h, and 2 for each of at most 360h switches); the page's 2200h is safe. (B1)–(B3) are right, also with P leaves at one number.
* *Coincidences.* For different list elements all a₁ differ and all y₂ differ. The remaining ones, a₁ = a and y₂ = y, are excluded in "switchable". If a₁ or y₂ hits another member of the list, that member is already in the reserve, so the pair counts as spoiled. |t| = |g+t| only for t = −g/2.

**2. Lemma 2 and Lemma 1.**

* *Step 1.* The five roles each leave at most 2n² pairs (g, t). Counted by program with 0 to 3 leaves per number: at most 0.48n². The constants 100Pn and 100P²n²Q are right.
* *Step 2.* Right (I get 800P⁴Q, the page allows 1600). Two leaves at the same number are covered by (S4) with k = 1.
* *Step 3.* The four forms have rank 4 on six constants, and the common kernel is exactly the trivial functions. O(P⁶Q/n) is right.
* *Lemma 1.* β has equal sums on the three parts because the parts of V′ have equal size. The solution f is orthogonal to the kernel, so ‖f‖ ≤ ‖f−k‖. *Mean to maximum:* (2P²/n)·3n·CP⁶·max|β| = 6CP⁸·max|β| ≤ 12C·P^(−2), so |s(e)| ≤ ½. The 2P triples of (B1) already include equal numbers. |β| ≤ 2P^(−10) needs 12c < κ: 0.000012 < 0.00025.
* *Program.* After deleting elements from random sets the corrected totals are 1 to 10^(−15); third eigenvalue 0.42 and 0.51.

**3. Section 5.**

* *Theorem EGJ* is quoted as printed ([arXiv:1907.09946](https://arxiv.org/abs/1907.09946), Theorem 1.2, p. 3): r-uniform, Δ(H) ≤ Δ, codegree ≤ Δ^(1−δ), e(H) ≤ exp(Δ^(ε²)), at most exp(Δ^(ε²)) weight functions, conclusion for those with ω(E(H)) ≥ max ω·Δ^(1+δ). It says explicitly that H need not be almost regular. For r = 3, δ = ½: ε = 1/900. All hypotheses hold; Δ^(−1/900) is n^(−0.00111…) up to a constant, below n^(−1/1000).
* *Lemma M* is Kwan's Lemma 5.3 as printed ([arXiv:1611.02246](https://arxiv.org/abs/1611.02246), p. 16), and is [Montgomery, arXiv:1405.6559](https://arxiv.org/abs/1405.6559), Lemma 2.8, p. 4 (|X| = n with 3 | n, |Y| = |Z| = 2n/3; put n = 3h). Degree at most 40 holds on **both** sides, by its construction from 20 matchings. The page uses it on the X side (lists of at most 40) and for the number of edges (at most 120h). I also read Montgomery's proof; it is half a page.
* *Breaking triples of M.* A used f spoils at most 2 triples as f and 2 as f′, since an element is in at most one triple of M; a used triple spoils itself. About n^(1−2κ−3c) = n^(0.999497) choices against O(n^(0.999)) used. p and q lie outside U, so they differ from u, u′.
* *Exactly h.* Outside the reserve the parts are equal, and every triple used takes one element of each part, so F¹ loses the same number c₀ in each part. h−c₀ whole triples of F² then give exactly h. Right.
* *Parity.* Right: a switch "without" is two triples, everything else in the reserve is even.
* *Program.* The whole reserve (three pieces, own small patterns) built from the definition in random sets: for h = 1, 2, 3 all 8, 216 and 8000 ways to take h elements of F away in each part finish exactly.

**4. Can (S0)–(S4) hold together; Theorem 2.**

* *They can:* Theorem 2 is an example on the whole interval of numbers, with lengths up to N/2 and 2/n ≤ w ≤ 9n^(c/100)/n.
* *Long lengths.* (S1) with w ≤ P/n forces every element into at least about n/P triples. A length l has at most 2(n−l)P of them. So **every free length must satisfy n−l ≥ n/(3P²)**: the longest lengths must be used up before this finish starts. This belongs in §7 beside the warning for gap 2.
* *Ranges.* All cases of (S3) and (S4) were redone by hand; they are right, including |g+t| ≤ N/2. By program on full sets: (S3) for all pairs of odd elements, N = 40, at least 0.12N² triples; (S4), N = 80, for the list of *all* elements of a part and parity, at least 0.06N² pairs (degenerate cases a₁ = a, y₂ = y left out of this count; they cost O(n) pairs per list element).
* *Concentration.* At most 90 factors, each at least τ/3, so at least n^(−0.45c)·3^(−90). Dependence between terms does no harm: the mean needs none, and McDiarmid is over the independent choices of elements.

**5. The smallest honest version.**

* **(S0) is implied by (S4)** with k = 1. Take any v in Y and either parity for A: at least n²/P pairs (a, z) in one class of A times one class of D, each class with at most n values, so each has at least n/P. All classes of A and D occur; starting from v in A gives those of Y.
* (S4) is used for lists of up to 40 only when all elements are *even*. For the other parity patterns lists of 1 and 2 are enough.
* (S2) and (S3) are both used, for even and odd left-overs. I did not see either follow from the rest. (S1) is used only through max|β|.

## Machine or hand

Every step is by hand, apart from the quoted theorems. The programs above are checks only. I did not check the proof of Theorem EGJ.

## Not covered

That the placing of a whole tree delivers (S1)–(S4): gaps 2 and 3 of [`NO_STARS.md` §6](../../../src/blurred/NO_STARS.md) stay open, as the page says.
