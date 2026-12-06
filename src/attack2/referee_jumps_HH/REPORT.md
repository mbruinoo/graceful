Referee report: REPORT.md (jumps) sections 2, 3, 5 (Lemma R), 6. Scripts in this directory.

VERDICTS
1. Lemma S (section 2 proof): no gap found. Path-step numbering, the two bijections, and the use of b_i<=c_i for the row jumps are all correct. (Statement allows beta >= max c; extra rows just give zero jumps.)
2. Special cases. Ferrers (b=0, c = sorted conjugate), rotations (rectangle gives {u^v,(-v)^u}, u = column height, v = number of columns): no gap found.
   Unimodal-cycle / ribbon criterion "zero-free X, D=|X|, sum 0: realised by a ribbon / unimodal cycle iff sum X+ = D-1 and | #{x>=2} - #{x<=-2} | <= 1": no gap found (checked by brute force; also a short argument: ascending chain 1->D has gaps summing to D-1, gaps >=2 of one chain = runs of the other chain, runs alternate). Only the claim is stated without proof in the text.
3. Theorem A (section 3): no gap found. Every step checked line by line:
   - connectivity: path 0-1-..-K present because every odd value <= M is in P; K=floor((M+1)/2) is right for M odd and even.
   - parity: each non-loop edge has exactly one even and one odd endpoint, loops add 2, so |O cap even| = |O cap odd| = sigma mod 2; with T = {0,1} iff r=1 each parity class of F has even size. Correct.
   - toggles: pair (u,v) same parity, k = u+1,u+3,..,v-1 gives 1<=k<=K-1, so 2<=2k<=2K-2<=M-1, loop of value 2k exists. A loop at k is used at most once: pairs within a parity class are consecutive hence disjoint intervals, and even-class pairs use odd k while odd-class pairs use even k. (The text asserts "each k used at most once" without this reason; wording only.) Telescoping leaves exactly T. Path edges untouched so still connected.
   - Euler trail: connected, odd set T: circuit at 0 if r=0, trail 0 -> 1 if r=1. Labels = sum of endpoints. Correct.
   - o_i: sum o_i = (sigma - r)/2 (since sigma = 2 sum o + v_0 + v_alpha). n1 = r mod 2 so n1>=r, hence n2 <= sum o. Correct.
   - shape: b_{i+1}-b_i = h_i-o'_i >= 0, c_{i+1}-c_i = h_{i+1}-o'_i >= o_{i+1} (or r when i+1=alpha) >= 0; overlap of columns i,i+1 is exactly c_i-b_{i+1} = o'_i; b_{i+2}-c_i = h_{i+1}-o'_i-o'_{i+1} >= 0; rows covered, widths 1 or 2, n2 rows of width 2, beta = sigma-n2 = n1+n2 rows. Correct; beta is implicitly c_alpha.
   - Edge cases: M=1 (K=1, only edge {0,1}, no loops), M=2 (K=1, F empty, no toggles needed), n2=0 (o'=0), n1=0, alpha=1 (forces P={1}, X={1,-1}; only cosmetic issue: "h_1 = o_1" in step 4 holds for alpha>=2, for alpha=1 h_1 = r), r=1 with few edges: all fine and all exercised by the exhaustive run.
   - The statement of Theorem A is not written in section 3 (only in the summary); mirror case (signs exchanged) is by inverse permutation, true but not spelled out in section 3. Wording only.
   Sharpness check: 47 is the count of zero-free non-jump zero-sum multisets with negatives in {-1,-2}, D<=12, all with a missing positive value: confirmed (I get 47 zero-free; 52 if zeros are allowed in the size D, still all with a missing value; none with the hypothesis satisfied). Suggest saying "zero-free".
4. Lemma R (section 5): no gap found (permutation block-swap; Y+b from first block, Y'-a from second).
5. Lemma "Q(a,b) has no split into two interval-support halves" (section 6): no gap found. Proof correct including "Y_2 takes at least one copy of each of -1..-b" (it may take two; the bound is only improved) and a<b strictly needed in |Y_1| >= 2b > a+b and in sum >= b(b+1)/2 - a(a+1)/2 > 0.

CODE (own implementation from the text: lemmaS.py, brute1.py, brute2.py, randlarge.py, edgecases.py, sharp.cpp; helper files not used)
- Theorem A construction (Hierholzer trail, text's toggles/pairing, o' greedy and random, random trail tie-breaking): all 3,334 qualifying zero-free multisets with |X|<=24 (positives contain 1..M, negatives in {-1,-2}, sum 0), each with 2 greedy+random variants, each also mirrored via inverse permutation, plus with 2 extra zeros: 20,004 outputs all valid permutations with exactly the right jumps. (Helper's 14,582 = same multisets counted with zero padding up to D=24: I reproduce 14,582 that way.) Internal asserts checked: odd set after toggles = T, each loop used at most once, trail ends at r, sum o = (sigma-r)/2, n2 <= sum o. 369 of the 728 multisets with |X|<=18 genuinely needed toggles.
- 6,000 random large cases (M up to 40, up to several hundred edges, n2 in {0, max, random}, zeros, shuffled): all valid.
- Lemma S: exhaustive over all nondecreasing b<=c with alpha<=5, beta<=5 (26,089 shapes): all permutations with predicted jumps. Ferrers (44 partitions n<=7) and rotations (25) ok.
- Lemma R: all pairs of jump multisets (sizes a,b<=3), 64 combos, result always a jump multiset of size a+b.
- Unimodal criterion: all zero-free sum-zero multisets of size D=2..8; set of unimodal-cycle jump multisets = set of ribbon jump multisets (all single cycles) = criterion set (sizes 1,2,3,6,10,18,29 for D=3..8 shifted as in output).
- Q(a,b): all sub-multiset splits for 0<=a<b<=8 (36 pairs): none with both halves interval support; control a=b=1..4 has splits.
- Independent backtracking decider (sharp.cpp) over all zero-sum multisets with negatives in {-1,-2}, D<=12 (3,072 multisets): every one with positives containing 1..M is a jump multiset; the 47 zero-free (52 with zeros) failures all miss a positive value.
