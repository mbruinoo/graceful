<!-- Helper hand-back, saved verbatim by the coordinator. -->

Paper 3 gives a centre-0 graceful labelling of every three-leg spider, our five included

Panpa–Imnang–Wasuanankul's Theorem 3.2 covers every three-leg spider with arbitrary leg lengths, with the centre labelled 0. My script rebuilt it and it works on S(5,20,26), S(6,14,33), S(6,15,32), S(5,16,33) and S(6,15,33). So centre-at-0 is not what breaks our (44,2,1) deal. The obstruction is the decreasing-length order that a deal requires. These labellings put the long leg's lengths in the order n, then 1..n−1 in some order, which is not decreasing.

One premise was wrong: the 27-page PDF is **not** Hrnčiar–Monoszová, so there is no generalised-transfer lemma to report (C).

### A. The three papers

1. **K. Kotuľová, M. Haviar, "Recent developments on gracefulness of graphs. A survey complemented with chessboard representations", Acta Univ. M. Belii ser. Math. 28 (2020) 39–65.**
   - A survey with no new theorems. It adds Sheppard labelling sequences (j_i = smaller end of the edge of length i, 0 ≤ j_i ≤ m−i) and "chessboards".
   - On spiders it only cites: Huang–Kotzig–Rosa 1982 (all spiders with 3 or 4 legs), Bahls–Lake–Wertheim, Jampachon et al. 2014, and Panpa–Poomsa-ard 2016 (at most four legs longer than 1).

2. **S. Shan, Y. Zhong, "Graceful Labeling of Two Families of Spiders", [arXiv:2605.14295v2](https://arxiv.org/abs/2605.14295) (15 May 2026).** Confirmed. It is a preprint; no journal is named in the PDF.
   - **Thm 2:** let G be graceful with f(u)+⌊n/2⌋+1 ≤ n, and n ≢ 1 (mod 4). Joining u to an end of P_n gives a graceful h with h = f+⌊n/2⌋ on G.
   - **Thm 3:** a spider with ℓ_{i+1} ≥ 2ℓ_i+2 for i ∈ [2,s−1], and ℓ_2 ≥ 2ℓ_1+2 (or 2ℓ_1+4 if ℓ_2 ≡ 1 mod 4), is graceful. Inference: with the legs in ascending order this covers S(6,14,33), S(6,15,32) and S(6,15,33), but not S(5,20,26) or S(5,16,33).
   - **Thm 4:** one leg of any length and all others of length ≤ 2 gives an explicit labelling with the centre at 0.
   - **Thm 5:** all but three legs of length ≤ 2 is graceful.

3. **A. Panpa, S. Imnang, T. Wasuanankul, "Graceful Labeling of Spider Graphs With at Most Five Legs", J. Appl. Math. 2025, Article ID 5826777, 5 pp., [doi:10.1155/jama/5826777](https://doi.org/10.1155/jama/5826777).** Confirmed.
   - **Thm 3.2:** every three-leg spider has a graceful labelling with the centre at 0.
   - **Thm 3.3:** in a four-leg spider, for any chosen leaf there is a labelling with that leaf at 0.
   - **Thm 3.4:** every five-leg spider is graceful.
   - Tools: Rosa (any path vertex can be 0 in an α-labelling, except the centre of P5), Cattell (a path end can take any label, graceful; α with the exceptions 4s+1, {s,3s}), and Huang–Kotzig–Rosa amalgamation (Thm 2.5).

### B. The constructions in the line picture

**Panpa Lemma 3.5 (a block in the α-gap).**
- Setup: G is α-labelled with index α and g(v)=0, and n > α.
- The upper labels of G slide up by n.
- A graceful copy of P_n is dropped into [α+1, α+n], with its end at label n.
- The connector bracket from 0 to n has length n. The block brackets are 1..n−1, and the old brackets become n+1..n+q.

**Implementable rule for S(a,b,c), a ≤ b ≤ c** (not a=b=c, which is Stanton–Zarnke; not a=b=2, which is Lemma 3.6):
1. Take the path A_a…A_1 x B_1…B_b and give it an α-labelling f with f(x)=0. Then α = (number of path vertices at even distance from x) − 1.
2. Label the leg C_1…C_c with a graceful g on [0,c−1] that has g(C_1) = c−α−1.
3. Final labels: f(v) if f(v) ≤ α, otherwise f(v)+c; C_i gets g(C_i)+α+1. **The centre is at 0.**

Steps 1–2 are existence theorems (Rosa, Cattell). The paper gives no closed formula; I found f and g by search.

**Shan–Zhong Thm 2 is the mirror image.** G sits in the middle at f+⌊n/2⌋, and the new leg zigzags around the outside, taking the *longest* lengths m+1..m+n. The centre ends at f(u)+⌊n/2⌋, not at 0.

**Centre at 0 with Cattell:** Panpa 3.2 does this for all three-leg spiders. Shan–Zhong Thm 4 does it explicitly for one long leg plus legs ≤ 2, which includes (44,2,1) via a sprouted leaf.

### C. Generalised transfers
Not available: the PDF is the survey. If we want the Hrnčiar–Monoszová transfer lemma, that paper still has to be obtained.

### D. What remains open according to these papers
- Shan–Zhong: "whether all spiders are graceful is still open."
- Panpa: future work on five-leaf trees built from two spiders. Their method stops at five legs because the amalgamation leaves the centre at α, not 0.
- Survey: lobsters are open.
- None of the three states a conjecture beyond the Graceful Tree Conjecture.

### E. Errors, gaps and test results
- **Panpa:** the proofs do cover the title.
  - Theorem 3.4's sentence about "identifying a leaf of leg q with a leaf of leg k" is garbled. It means joining legs q and k into a path through u. The mathematics is fine.
  - Lemma 3.6 (S(2,2,n), n ≥ 12) rests on Figure 6 and the remark "8 is not the exception since m ≠ 13", which I could not verify from the figure. The claim is true anyway by Shan–Zhong Thm 4.
  - Novelty is light: this is Huang–Kotzig–Rosa plus Rosa/Cattell plus one block lemma.
- **Shan–Zhong:** in Thm 3, Case 2 uses ℓ_1 ≤ (ℓ_2−4)/2, which the hypothesis guarantees only when ℓ_2 ≡ 1 (mod 4). There is enough slack (i−p ≥ 2) that the proof still holds. Inference: Thm 2's condition n ≢ 1 (mod 4) only needs to exclude f(u) = s when n = 4s+1.
- **Tests** (throwaway script in /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/pp/):
  - Panpa Thm 3.2 rebuilt: graceful, centre 0, on all five target spiders.
  - The same on all 678 three-leg spiders with at most 30 vertices (the excluded cases left out).
  - Shan–Zhong Thm 4 formula: correct for every ℓ < 200 and 2 ≤ s < 40.
  - Shan–Zhong Thm 4 with s=1 plus a sprouted leaf gives S(L,2,1) with centre 0 for L = 44, 59, 89. Along the long leg the lengths run 44, 41, 42, 43, 40, …, so it is not a deal.

### F. Suggestions (both inference)
1. **Third move: block insertion at a cut that every edge crosses** (an α-gap).
   - Open a gap of b labels, drop in a graceful block, and connect it by a bracket of length b.
   - This is the many-label version of the clean-cut insertion in [README §9](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/README.md#9-clean-cuts-an-induction-step-that-works-almost-always), and L is the case b=1.
   - It needs every edge to cross the cut: otherwise the freed lengths are too long for the block's internal brackets.
   - Test: build the two shorter legs as an α-path with centre 0 using L+D, then make one block insertion. That gives all five failing spiders in one step.
2. **Tournament candidate, from Shan–Zhong Thm 2 plus complementing.**
   - Since min(f(u), m−f(u)) ≤ m/2, *any* graceful tree with m edges plus a pendant path of n ≥ m+1 vertices at *any* vertex is graceful, apart from the 4s+1 exception (this is my inference from their theorem).
   - Candidate property: "for every vertex u there is a graceful labelling with min(f(u), m−f(u)) ≤ D(T)", with D small (say ≤ diameter/2). It survives the step of hanging a long tail.
   - Run it against the five spiders and against Van Bussel's 𝒟′ trees.
