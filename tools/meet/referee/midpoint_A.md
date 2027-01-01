# Referee A: the midpoint rule ([`notes/path_outside_in.md`](../../../notes/path_outside_in.md))

## Verdict

**A, B, C and the sentence on even convex f hold. No gap found in any of the arguments.** Reader B has not read them.

**Two statements about the literature need repair before the page is used:**
1. **B is not the best bound in public.** [B. Correll's repository](https://github.com/bcorrell/Graceful-Permutations) (AI-written code; I read its README only and found no copy of the paper) claims the number of graceful paths G(n) ≤ 2·∏_{j<n−1}(1+⌊√j⌋) ≤ e^√n·√(n!), about (0.61√n)^n against U's (1.46√n)^n. At 73 nodes: 6.6·10⁵⁴ against U = 1.3·10⁸³; truth 2.4·10³⁹. Not verified by me as a theorem. The first inequality holds for every n from 2 to 73 in the OEIS table, and my search to 15 nodes never finds more than 1+⌊√j⌋ ways to place the next arc after the j longest. *Repair:* name it next to B and drop "Nothing found on upper bounds". C is unaffected (a smaller bound would only lower its thresholds).
2. **"The lower bounds in print are 2.37ⁿ" is out of date.** [A006967](https://oeis.org/A006967) (comment read) gives 3.461ⁿ, from McGill and Ollis, [Discrete Math. 342 (2019)](https://doi.org/10.1016/j.disc.2018.10.046) (abstract not read; search summary). *Repair:* replace the number and the credit.

## The steps

| step | finding | by |
|---|---|---|
| identity x′²+y′² = 2s²+ℓ²/2, the two sums, result n(n−1)/4 | right | hand; machine: every graceful tree labelling, 4 to 11 nodes, no failure |
| path: Σs² = n(n−1)/8 − ½(a²+b²), mean below n/8 | right | hand |
| even convex f | right: (f(x′)+f(−y′))/2 ≥ f(ℓ/2). One wording slip: the left sum Σ deg(v)·f(x′_v) is fixed by *which number has which degree*, not by the degrees alone | hand; machine for max(\|x\|−t, 0) |
| "2 ways" for the direction | right (n ≥ 2; at n = 1 U = 2 is still a bound) | hand |
| σ has the parity of n−1−ℓ, Σσ² ≤ n(n−1)/2, the λ step | right: extending to all choices of σ only enlarges the sum | hand |
| inner sum ≤ 1+½√(π/λ), **both parities** | right. Even σ: term at 0, each other term below the mean of the function over the 2-step on its inner side. Odd σ: σ = 1 is the largest term (≤ 1), σ = −1 is below half the integral over [−1, 1], the rest as before; the intervals do not overlap | hand; machine to n = 2000, and 10⁴, 10⁶ (largest ratio 0.9989) |
| U(n) ≥ N(path) | right | hand; table to 73 nodes; own path counts to 15 equal it |
| general tree: N/\|Aut\| ≤ (√e(1+½√(π(L−1)n)))^(n−1) | right. N/\|Aut\| is the number of arc sets. Σ over nodes of degree ≥ 3 of (degree−2) = L−2 and x′² ≤ (n−1)²/4, so the excess is at most (L−2)(n−1)²/8 and the spread at most (L−1)n(n−1)/8 | hand; machine 4 to 11 |
| C: "all different" | right: labels are distinct, so each permutation of the leaves at each node is a different bijection; the groups at different nodes are disjoint. At n = 2 the product is 1 and the condition never applies. §59 counts copies separately, so symmetric labellings do count | hand |
| C: 81, 697, 592,878 | right, each the smallest k with k! > U(n) (ln margins +1.3, +5.3, +10.8; one less fails by 3.1, 1.2, 2.5) | machine (floating point, margins ample) |
| C: share tends to ½ | right, slowly: 0.59 at 10⁶, 0.56 at 10⁹, 0.53 at 10²⁰. Say "the share *this argument* needs" | hand |
| (λ/(eq))^λ and the (½+ε)n sentence | right: k! ≥ (k/e)^k and convexity of k ln k; leading coefficient ½+3ε/4−ε²/2 > ½ | hand |
| §57 route ("a pile of 10⁴⁰ per other node") | right given §57, Lemma 1, as the README states it; that proof not re-read | hand |

Small: "about (1.46√n)^n" is true of the n-th root only (at 73 nodes it is 10⁸⁰ against U's 10⁸³); U(n) is weaker than the easy 2(n−1)! below n = 22.

## D to F: wording only

The counts I re-ran are right: **D** (own program, 7 to 11 nodes: the path alone has the smallest average and the smallest largest spread); **E** and the 16-node list (author's `onebranch.cpp`, re-run at 10, 14, 16, 18, 22, 26; 26 nodes took 6 minutes); 12,028 states and the path count at 26. Figure's 8 and 16 agree. The 12 % figure and the forecast rates were not checked.

Repairs:
1. "**So N(tree)/N(path) does not tend to a fixed number.**" is not shown. Write: "Observation: within one class of n mod 4 it keeps growing up to 26 nodes."
2. "The branch node goes to the ends of the line, as the rule says": the rule says no such thing. "as the forecast expects".
3. "trees with few leaves are only ahead by a factor cⁿ" (*What is missing*) is the forecast stated as fact. Add "on the forecast".
4. **F**: "the counts to 26 nodes grow" rests, on this page, on averages (all three-legged trees to 26; leaf further in to 22). No counts for equal legs or for a leaf near the middle are shown. Say which.
5. Rank correlation "0.87 to 0.96": with tied values given their mean rank it is 0.857 to 0.961 (the low one at 8 nodes). Say 0.86.
6. In [README §59](../../../README.md), "The path has the least room" is not true labelling by labelling as a theorem; it is D, an Observation about the average and the largest spread. The note's title states the conjecture as fact; "may have" would do.

## Literature (half an hour)

* The identity Σ deg(v)·f(v)² in graceful labellings; sums of squares in Rosa or Kotzig; perfect systems of difference sets: **nothing found** in search summaries. Rosa 1967 not read. It is elementary, so it may well be known.
* Upper bounds for graceful paths: the Correll repository above (README read). No arXiv paper of that title found.
* Harmonious or zigzag analogues: nothing found.
* Read: [Adamaszek](https://arxiv.org/abs/math/0608513) (abstract), [Li, 2610.34877](https://arxiv.org/abs/2610.34877) (abstract; the page reports it rightly), [A006967](https://oeis.org/A006967) and [A338988](https://oeis.org/A338988) (entries; the page is right about 4^(n−3)). McGill and Ollis: not read (publisher's site not reachable).

## Programs

[`midpoint_check/run.sh`](midpoint_check/run.sh), about 15 seconds: `alltrees.py` (A, convex f, the tree bound, D, on every graceful labelling of every tree, 4 to 11 nodes) and `nums.py` (U(n), the inner sum, C's thresholds, own path counts, the ⌊√j⌋ count; with the OEIS b-file as argument, the comparisons to 73). Written before the author's programs were opened.
