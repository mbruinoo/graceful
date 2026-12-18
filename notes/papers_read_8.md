<!-- Helper hand-back: reading of two author-supplied PDFs (Younso 2026 preprint, rev 1.5; Letzter–Pokrovskiy–Williams, arXiv:2511.11331v2). Unrefereed reading. -->

# Papers read, batch 8

## What was found

1. **Younso claims the conjecture for all large trees.** "There is an integer n0 such that every tree on n ≥ n0 vertices has a graceful labeling" (p. 1). The paper says n0 cannot be computed from the proof, and that a finite number of exceptions below n0 remain possible. If the claim is true, the conjecture reduces to trees below an unknown bound. That is not a finite check we could run, and the paper says so (p. 3).
2. **No human has checked it.** The paper says: "AI agents developed the arguments, prepared this draft and ran the numerical checks. No human verification or end-to-end formal proof is claimed" (p. 79). Four Lean files check finite arithmetic pieces only. They are named but not supplied, and no repository is given.
3. **The proof is a compactness argument in four cases** (Proposition 1, p. 2). Each case takes a sequence of failures of growing size:
   - bounded skeleton (Appendix F);
   - positive leaf density (Appendices H–P);
   - long chains with spread-out degrees (Appendix A.2);
   - long chains with a few huge hubs (Appendix A.1).

   It reuses Dumas's fractional matching, rounding and reserve of switches ([papers_read_7](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/notes/papers_read_7.md)). New parts include a single "exceptional attachment" that supplies one missing length (Lemma 2), exact completion of 7-edge paths between endpoint pairs that an adversary chooses (D.3), and single-leaf completion (Lemma 7).
4. **Three side results matter more to us than the headline.** Each is stated with hypotheses and has a proof of a few pages:
   - **Lemma 5 (p. 49):** "Only finitely many nongraceful trees have a given skeleton." If true, then for each k all but finitely many trees with at most k leaves are graceful. That covers spiders with a fixed number of legs and the 5-leaf open problem, up to an unknown finite list.
   - **Theorem 11 (p. 61):** every tree on s vertices with a chosen vertex u has a "consistent labelling" with u at 0 and span at most 2^312·s. So T, plus enough leaves hung at u, is graceful with 0 on u. This is my one-line inference; the paper's own Lemma 10 is the signed version.
   - **Lemma 7 (p. 53):** adds about qn leaves at once, at prescribed distinct parent labels, using rows (a, y, |a−y|) drawn from random-like pools. This is the simultaneous L move that batch 7 judged unlikely to work by Dumas's method. The leaf parents must be linearly many.
5. **Some explicit gadgets check out.** I tested three by script (scratch only, not committed). All passed:
   - the worked join of Lemma 2 (p. 6), a graceful path on 53 vertices;
   - the alternating endpoint orders of B.3 (p. 36), for all b < 60;
   - the O-start and H-start lists of E.1 §4 (p. 46) and the five-strand table of F (p. 51).

   I also re-derived the tip congruence algebra of Lemma 2 (pp. 4–5). The probabilistic core (Lemma 4, A.1, D.3, I, O, P) I could only read, not check.
6. **The text shows signs of being cut down from a longer document.** Appendix sections start at §3 (A.3) or §2 (A.4). C.4 has only §§2 and 4. D.2 collapses "Local Sections 1–3" into two sentences, although A.1 §3 cites "Appendix D.2, §3" for a classification that is not there. One sentence on p. 12 is garbled. See A3.
7. **Nothing in Younso helps our key sentence directly.** In the leaf-rich case the vertex at 0 is the largest leaf pile, and every leftover label is filled by a leaf at 0. That is the easy case for us (an L move at the 0-vertex). Elsewhere the paper says "We allow the vertex at zero to vary" (p. 2).
8. **Letzter–Pokrovskiy–Williams prove an approximate version.** Every large tree has a labelling with at least (1−ε)n distinct differences ([arXiv:2511.11331](https://arxiv.org/abs/2511.11331), Thm 1.3, p. 2). The paper went through refereeing: its acknowledgements thank two anonymous referees. Younso cites it only as background and does not use it. Its Lemma 5.6 (p. 13) puts a vertex v at label 0 when every component of T − v is bounded, using (1+ε)n labels.

**Most serious concern.** Lemma 4 and the ~12 pages of A.1 carry the low-leaf, long-chain cases (3 and 4). Both are compressed sketches built on dozens of "sufficiently small after …" choices and cross-references to "local Sections". At least one of those references points to text that is not in the PDF (the D.2 §3 classification). No person has checked the argument.

Conventions:
- Younso labels 0..n−1, our convention.
- Letzter–Pokrovskiy–Williams label 1..n, so their 1 is our 0.
- Younso's "skeleton" is the tree with degree-2 vertices suppressed. It has m edges, and each edge records the length of the chain it replaced.

---

## A. Younso, "Every sufficiently large tree is graceful" (preprint rev 1.5, 13 Dec 2026, 79 pp.)

**Identification.**
- The PDF prints "hexagon:2612.01789v4" (p. 1). It cites Dumas as "aiXiv 2612.03218", not arXiv.
- I cannot confirm either server.
- The author is Akram Younso, "Project director and contact person".
- The PDF was created 13 Dec 2026. [papers_read_6_liu](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/notes/papers_read_6_liu.md) already flagged this paper as cited by Liu, unverified.
- I read all 79 pages. The probabilistic estimates in A.1 §§4–9, I, O and P I read for structure, not line by line.

### A1. Main theorem and stated limitations

- **Main theorem (p. 1).** "There is an integer n0 such that every tree on n ≥ n0 vertices has a graceful labeling." There are no further hypotheses and no conditional inputs.
- **Not effective (abstract; "Effectivity", p. 3).**
  > "The argument rules out an unbounded sequence of failures but gives no order at which a finite search could stop. The degree cutoff depends on when the tails stabilize along a selected subsequence. Even after choosing the cells, rounding needs a sufficiently small maximum pair load, for which the argument supplies convergence without a uniform rate."

  It adds: "A cutoff would reduce the remaining conjecture to a finite test, without guaranteeing that the test is practical."
- **Finite exceptions (abstract).** The proof "leaves the possible finite exceptions open".
- **Per-case versions are also non-effective:**
  - Lemma 5: only finitely many exceptions per skeleton.
  - Theorems 8, 14 and 16: "sufficiently large", with fixed ε, κ or η.
- **Verification status (p. 79).** "No human verification or end-to-end formal proof is claimed." See A4.

### A2. Proof architecture in plain language

**Reduction to four cases (Proposition 1, p. 2).** Suppose there are non-graceful trees of every large order. Pass to subsequences. Unless (1) the skeleton stays bounded or (2) leaves make up a fixed fraction, the skeleton size m → ∞ and the leaf count is o(n). Since 2m ≥ f + 3(m+1−f), we get m = o(n), so the mean chain length A = (n−1)/m → ∞. Then diagonalise the degree tails t_j(B) = (1/m_j)·Σ_{d_v > B} d_v. Their limit τ gives:
- **(3)** τ = 0: skeleton degrees are uniformly integrable;
- **(4)** τ > 0: o(m) hubs carry degree mass τm, and the rest is uniformly integrable.

I checked the inequality and the diagonalisation step. They are fine as written.

**Vocabulary (pp. 1, 3).**
- *Skeleton.* Suppress degree-2 vertices. Each skeleton edge records its chain length.
- *Packets.* Subpaths of chains, contracted to single quotient vertices, including singletons. *Ordinary packets* expand to D = 2W+1 actual vertices, with W ≈ A/(2L). *Short packets* have order 2w+1 and are kept apart from each other.
- *Groups.* Runs of consecutive ordinary packets whose total order is fixed. How the run is divided into packets can vary, and that freedom absorbs size errors (Lemma 3, E.1).
- *Quotient.* The tree on Q ≈ n/D packet vertices. The plan is a graceful-like labelling of the quotient, expanded by the factor D: every link between packets gets actual length D × (quotient length), and packet interiors use the short lengths.
- *Starting tree.* An actual connected subtree of bounded size × D, labelled as a folded alpha order at the two ends of the label interval. In the quotient it is replaced by an alternating path 0, Q−1, 1, Q−2, … on the outer 2N ranks. It is built in Appendix B, by seeds with temporary tails, merging alpha labellings, and prescribing residues mod D.
- *Exceptional attachment (Lemma 2, p. 4).*
  - The exterior bands and the inner interval of S = HD + 2e labels together realise every length except one: quotient length H would need actual length HD, which is already used inside.
  - So the single cut edge from the start's tip to an inner singleton is given actual length S = HD + 2e. All other links keep length D × quotient length.
  - The price is shifting the tip's residue by 2e mod D. A "tip identity", Σ(deg v − 2)z_v = 1 − ½(a + (l₁−l₂)²), lets the shift be compensated at a free vertex, since its coefficient is a unit mod D.
  - The worked example on p. 6 has n = 53.

**Cases 1 and 2 (no quotient).**
- **Case 1, bounded skeleton (Lemma 5, App. F, pp. 49–51).** This part is deterministic.
  - Shorten all long chains and build a graceful seed of order O(n+1) with Appendix B.3.
  - Lengthen chain by chain with "returning paths" in layers of strides D, D−2, …, 1.
  - A five-strand switch moves one unit of length between chains, and six reserved groups per boundary fix the prefix totals.
- **Case 2, leaf density ≥ η (Theorem 16, App. P).** It goes through a chain of exclusions:
  - Theorem 8 (I): linearly many distinct leaf parents ⇒ graceful. Uses Lemma 6 (G) for rounding and Lemma 7 (H) for exact leaf completion.
  - Theorem 13 (J–N): a pile of αN leaves at one vertex ⇒ graceful. Uses packing of leaf pairs and "filling unused ranks at zero".
  - Theorem 14 and Corollary 15 (O): a linear mass of leaves on sites with at most n^{1−κ} leaves each ⇒ graceful. Uses reflection paths of length 2⌊2/κ⌋+2.
  - Theorem 16 (P): what remains is n^{o(1)} sites carrying almost all leaves. These are placed near the two ends, corrections are paid at distributed sites, and the rest goes to the largest pile at 0. Here every loss must be N^{o(1)}, not just o(N), because the pile has size a = N^{1−o(1)}.

**Cases 3 and 4 (quotient).** These need enough long differences without using up the labels near the two ends.
- **Case 4 (A.1, A.5).** The o(m) hubs are placed at low labels ("low sites"). A single fixed low label at a hub supplies many long differences, one leaf root at each high label.
- **Case 3 (A.2).** There are no hubs. The construction places 128 copies of a three-arm tree (arms 32, 32, 1) with "variable slopes", which saves a 7·10⁻⁶ fraction of the label supply (p. 27). A boundary path of 10⁶ packets is used as well.
- **Both cases then:**
  - Lemma 3 inserts m reserved singletons between groups.
  - Random placement laws: uniform latent labels, tilts G_{±a} at paired vertices, noise.
  - Simultaneous rounding (Lemma 4).
  - Repairs for the missing long lengths.
  - Exact completion of 7-edge "holes" (D.3).
  - A greedy pass with a parity leaf.
  - Integer flow between groups (C.4: a graph made from 24 random permutations; E.1: packet transfers).
  - Finally Lemma 2.

**What each appendix does (guide, p. 14):**

| Appendix | Role |
|---|---|
| A.1 | Placement forest, colour budgets, group balance (case 4) |
| A.2 | Three-arm trees replace hub contacts (case 3) |
| A.3 | Common shift b at all contacts |
| A.4 | Start along a chain, forward or backward |
| A.5 | Losses at fixed sites; repair of the longest differences |
| B.1–B.3 | Choosing the start; residues mod D for the tip and contacts; merging alpha labellings with temporary tails |
| C.1 | Bias that keeps label marginals uniform |
| C.2 | 8-position windows for 7-edge holes |
| C.3 | Shielding groups at the ends |
| C.4 | Expander made from 24 permutations |
| D.1 | Two-sided rounding |
| D.2 | Joint reservation of labels and lengths |
| D.3 | Completing 7-edge paths for every pairing |
| E.1–E.2 | Realising integer flow by packet orders |
| F | Bounded skeleton |
| G | Lemma 6, rounding with many objectives |
| H | Lemma 7, leaf completion |
| I | Theorem 8 |
| J | Lemma 10, two attachment sites |
| K | Theorem 11, linear span at a prescribed vertex |
| L | Compressing long chains |
| M | Lemma 12, distributing corrections |
| N | Theorem 13 |
| O | Theorem 14 and Corollary 15 |
| P | Theorem 16 |

**Imported versus new.**
- *From Dumas, Section 7:* fractional matching, rounding, a reserve of switches, and the robust bipartite reserve graph of Montgomery ([arXiv:1405.6559](https://arxiv.org/abs/1405.6559)) (p. 2; D.3 §5 p. 44; H p. 52).
- *From Cattell (2007):* graceful labellings of paths with prescribed labels. The endpoint construction is rederived in B.3.
- *From Letzter–Pokrovskiy–Williams:* nothing. They are cited only to say a fixed-ε theorem cannot give exactness (p. 1).
- *Claimed new:*
  - 7-edge internal paths between two placed endpoints, with an adversarial pairing and endpoint-sum parity (D.3);
  - Lemma 4, rounding with dependent injections when the maximum pair weight → 0 "arbitrarily slowly";
  - the packet/quotient scheme with Lemma 2;
  - single-leaf completion with distinct parents (Lemma 7);
  - repeated parents via reflection paths (O);
  - Lemma 5;
  - Theorem 11.

### A3. Referee-style sanity read (mine, unrefereed)

**Which lemmas are stated and proved.**
- *Stated with hypotheses and given a full-looking proof:*
  - Proposition 1; Lemma 2 (with a worked example); Lemma 3;
  - Lemma 5 (about 2.5 pp.); Lemma 6 (G, about 1.5 pp.); Lemma 7 (H);
  - Lemma 9; Lemma 10; Theorem 11; Lemma 12;
  - Theorems 8, 13, 14 and 16.
- *Stated with hypotheses, proof very compressed:* Lemma 4, pp. 7–9. The proof is a page and a half of bounded-difference and density-ratio arguments.
- *No numbered statement at all.* The constructions for cases 3 and 4 (A.1, A.2) are running text, mostly imperative ("Choose…", "Reserve…", "Use…"). The overall proof of the main theorem is the paragraph "Conclusion of the proof" (p. 13), which points to those appendices.

**What I checked (scratch scripts, not committed):**
- The worked join (p. 6). With W=4, D=9, e=2, n=53, the exterior path, the singleton at 31 and groups 1 and 2 together form a path on 0..52 with every length 1..52 exactly once. Link lengths are 31, 18 and 9, as printed.
- The B.3 endpoint orders (p. 36), for every b < 60, δ ∈ {0,1} and every allowed e. Every case gives an alternating path with the right classes, edge sums 0..2b+δ−2, and the right start and end.
- E.1 §4 (p. 46). The O-start (sums 1..2s+2) and H-start (sums 1..2s+3) lists are correct for s = 14, 18, …, 78.
- The F five-strand table (p. 51). Every index 0..14 is used once on each side, with sums {even 0..28} ∪ {odd 5..23}.
- The tip congruence algebra (pp. 4–5). The expansion to E − e + k + 2k² + 4kb + kD is correct, and so are the choice of y, t, e and the bound kb < D.

**What I could not check.** Lemma 4 and its use in §4.1; the constant cascades in A.1 §§3–9 and A.2 §§4–5; D.3 §§2–5; I.1–I.4; O; P.

**Where a gap would most likely hide:**

1. **Order of constants in A.1.** A.1 §3 (pp. 16–17) fixes about fifteen constants in sequence: "Choose a much smaller fraction b > 0 … Take b sufficiently small relative to δ, θ/K … Choose a shrinkage σ > 0 much smaller than b. Choose l very large and then ξ > 0 very small so that 1/l and Z = 2^l ξ are sufficiently small compared with σ." Later steps need, for example, "b, rZ ≪ θ/K" (§9) and "β follows q" (p. 12). Proposition 1's "Order of limits" paragraph (p. 3) asks the reader to accept that "All eventual estimates then hold on a common tail." A circular dependency would show up here. Nothing in the text organises the choices in a single table.
2. **Lemma 4, vanishing pair weight.** "rounding needs a sufficiently small maximum pair load, for which the argument supplies convergence without a uniform rate" (p. 3). The proof (pp. 7–9) compares the actual cell injections with independent sampling through a density with falling factorials, then applies Lemma 6 after "freez[ing] all the trials, marks and scores". Read carefully, it must show that conditioning on the frozen outcome does not break Lemma 6's hypotheses. The text says "The scores are fixed before the new Poisson counts are drawn, so conditioning on our earlier choices is legitimate." That is asserted, not argued.
3. **Uniformity over adversarial pairings and exact counts.** D.3 needs the completion "for every pairing … after any edits", meaning estimates simultaneous over polynomially many choices (p. 41). Section 5 needs exact parity bookkeeping (p. 12). The parity paragraph on p. 12 contains a garbled sentence:
   > "Let T denote the quotient and U the assigned vertices after filling every Q(Q − 1)/2 modulo two. For the calculation let T denote the quotient and U the assigned vertices after filling every cancelled hole, …"

   The displayed congruence that follows looks right in form. The sentence before it is a leftover from an edit.
4. **Positive leaf density, Appendix P.** The final inequality is f·P − D′ ≥ a − N^{o(1)} against ordered packing's need of 10000K⁵(B + S + L) (pp. 66, 78). Every loss must be N^{o(1)}, not o(N). The paper flags this itself: "In P, small means N^{o(1)}, much stronger than o(N)" (p. 14). Many steps in P say "only a small number" or "small losses" without a separate count.
5. **Dangling cross-references and missing sections.**
   - A.1 §3 (p. 18): "Classify the remaining hub contacts as in Appendix D.2, §3 by ranked degree limits." D.2 (p. 40) has only "Local Sections 1–3. Apply Lemma 4 …" and nothing about ranked degree limits.
   - A.3 (p. 30) begins at "3. Shifting every contact" and ends "The cut capacity is checked in Section 5." No §5 of A.3 exists. E.1 §5 is a likely target, but it is about donation, not capacity.
   - A.4 begins at "2."; C.4 has only "2." and "4."; A.5 has "7–8. Final joins".

   The likeliest reading is that the appendices were cut from a longer document. That matters because many steps say "as in local Section k".
6. **Case reduction in I and O.** Theorem 8's proof splits into a "forest case" and a "copy case" (p. 54) by pigeonholing rooted shapes along subsequences. O's reflection-path counting needs a Fourier estimate with error O(n^{−κ/2} log n) (p. 69). I did not check either.

**Other internal points:**
- Symbols are heavily overloaded, which the paper acknowledges ("Appendices use local notation", p. 3):
  - K is 10²² in §3 but ⌊W/100⌋ in E.1;
  - N is exterior ranks, matching scale, or edge count, by section;
  - b is the common shift, a free-receiver fraction, or a band size.
- Lemma 2's proof (p. 5) uses R₁, U, K, which are defined only in A.1 §§1 and 7.
- "Contents and guide to the proof … p. 14" appears on p. 1, but there is no table of contents. The guide itself is on p. 14.
- Some numbers are fixed concretely, for example K = 10²², L > 10⁹K³, r = 10⁸, B = 10¹², k ≥ 10⁹ (pp. 5–6, 15). They are irrelevant to small trees.

**Overall.** I do not declare the paper correct or incorrect. The explicit finite gadgets I tested are right. The asymptotic core is not written at a level a referee could check line by line in this form.

### A4. Formalisation, code, AI statement, hosting

- **Lean (p. 79; also p. 28).** The paper names Join.lean, Rounding.lean, Fork.lean and Returns.lean. They check:
  - the multiplicity count of Lemma 2, given the inventories, plus the rank calculations for 0 ≤ j < min(N, H) and the shifted polynomial identity;
  - the integer adjustment in Lemma 3;
  - a finite rational form of the excess estimate in Lemma 4, given the second-moment bound;
  - the label and length margins of §4;
  - in Fork.lean, the A.2 density margins ("The exact finite sums and these margins are checked in Fork.lean", p. 28);
  - in Returns.lean, the five-strand switch, prefix accounting and the reserve-graph threshold.

  The paper adds: "These checks do not construct the components. Formalizing Lemma 4 would also require the probability estimates … Neither that argument nor the full theorem has a formal certificate." No files and no URL are given.
- **Code.** "AI agents … ran the numerical checks" (p. 79). No code is supplied or linked.
- **AI statement (p. 79), verbatim:** "Akram Younso directed the project and serves as contact. AI agents developed the arguments, prepared this draft and ran the numerical checks. No human verification or end-to-end formal proof is claimed. We welcome research support from AI laboratories through model access and computing time…"
- **Acknowledgements.** None beyond the above.
- **Hosting.** The paper prints "hexagon:2612.01789v4" (p. 1). It is v4 of something; the PDF calls itself revision 1.5.

### A5. Relevance to us

**Local steps that add a leaf or a pendant path to an existing labelling:**
- **Lemma 7 (H, p. 53).** The setting:
  - Labels are coloured A0 (parents), P0 and ordinary, with probabilities q, q and 1−2q.
  - Lengths d ≤ m − J are marked D0 with a slightly biased density π_d = q(1 + τ(1 − 2d/n) + E_d).
  - The three sets may be edited by up to ρs at depth s.

  The claim: with high probability, any edited sets A, P, D of equal size, with disjoint positive label sets and even combined sum, can be partitioned into rows (a, y, |a−y|). This is p simultaneous L moves at distinct parents, in final coordinates (no shifting). The parity condition is (p. 53): ΣA + ΣP + ΣD ≡ Σ_{v placed} (1 + deg_T v)·g(v) (mod 2). The bias toward long lengths is essential. 0 is never a parent here.
- **Section O (pp. 68–74).** Extends Lemma 7 to repeated parents, with at most n^{1−κ} leaves per parent. Repeated parents are handled by reflection paths y_i = 2a_i − y_{i−1}, a chain of pivots about parent labels. In our picture this is a sequence of reflections of brackets about parent points.
- **D.3 (pp. 41–45).** Completes 7-edge paths whose two endpoints are already placed. That is a longer cousin of our P move with both ends fixed.
- **Lemma 10, Theorem 11 (pp. 60–62)**, "consistent labelling": the root is at 0, labels are distinct and nonnegative, and the set of lengths equals the set of positive labels used. "Every unused rank through N may then be filled by a leaf at zero" (p. 60). Theorem 11 says every tree on s vertices, with any prescribed vertex u, has such a labelling with u at 0 and span at most 2^312·s.

  *My inference:* for every tree T, every vertex u and every N ≥ 2^312·|T|, T plus (N − |T| + 1) leaves at u is graceful with u at 0. I believe results of the form "every tree embeds in a graceful tree" are classical. The linear span may be new, but I have not checked the literature (no web access in this task). For our key sentence this is the opposite direction: it pads at the 0-vertex.
- **Section J corrections (p. 61).** "Place a leaf at P with label P + d to supply d". Leaves are added at a second site P to fix single mismatched classes.

**Which vertex gets 0.**
- Not controlled in general: "We allow the vertex at zero to vary" (p. 2).
- Leaf-dense case (N–P): the largest leaf pile u is at 0, and all leftover ranks become leaves at u.
- Quotient cases: 0 is the low tip of the exterior alternating path, which is part of the starting tree near a long edge.
- There is nothing on 0-rotatability, Van Bussel or exceptional families.

**Use for small and medium trees.** Essentially none:
- every case is asymptotic with non-explicit thresholds;
- concrete constants such as K = 10²² and L > 10⁹K³ put the scale far beyond computation.

**Possibly usable at all sizes** (my reading; I have not tried them on the bench):
- the B.3 merge of two alpha labellings with temporary tails (any sizes, order at most 2048 × the sum);
- the B.2 prescription of residues mod D;
- the E.1 and E.2 explicit path orders;
- Lemma 10, Theorem 11 and the Section L triples (y, p − y, p − 2y) and connections.

**Effect on the conjecture, if true.**
- The conjecture would reduce to trees below an unknown n0, with no algorithm to find it.
- Lemma 5 alone, if true, settles each fixed skeleton up to finitely many exceptions. Examples are k-leaf trees for fixed k, including spiders with k legs. Compare our spider work in [README §12–13](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/README.md).
- None of it touches our induction hypothesis about prescribing 0. Dumas (almost all trees 0-rotatable) remains the only asymptotic statement on that, per [batch 7](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/notes/papers_read_7.md).

**For our key sentence.**
- Lemma 7 revises one point of batch 7. Batch 7 said the leaf version of Dumas's Lemma 6.1 "does not transfer" because rows (a; x; |a−x|) are too rigid. Younso claims it does work asymptotically, with a biased length profile and linearly many distinct parents. Unrefereed.
- It is still a mass statement about about qn leaves placed together, not a statement that one particular leaf can be added last.
- The parity identity above is the necessary condition any multi-leaf "add last" step must meet. For a single leaf it is automatic.

### A6. Open problems

- There is no section of open problems.
- Implicit ones:
  - an effective n0 (p. 3);
  - the finite exceptions;
  - per Lemma 5, which trees with a given skeleton fail.

---

## B. Letzter, Pokrovskiy, Williams, "On the gracesize of trees" ([arXiv:2511.11331v2](https://arxiv.org/abs/2511.11331), 31 Jul 2026, 23 pp.)

**Definition (p. 2).** The gracesize gs(T) of an n-vertex tree is the maximum number of distinct edge differences over bijections V(T) → {1..n}. The term is due to Erdős, Hell and Winkler. The conjecture says gs(T) = n − 1.

**Main results:**
- **Theorem 1.3 (p. 2).** For every ε > 0 there is n0 such that every tree on n > n0 vertices has gs(T) ≥ (1−ε)n.
- **Lemma 1.4 (p. 3).** Equivalently, with Lemma 1.7 (p. 4) as the rainbow form: there is an injection into {1..(1+ε)n} with at least (1−ε)n distinct differences. The reduction removes εn/2 leaves, applies the lemma, and then gives the removed vertices the leftover labels.
- **Lemma 5.6 (p. 13).** If T has a vertex v such that every component of T − v has at most 1/ζ vertices, then T embeds rainbow in K over {0} ∪ [(1+ε)n] with **v at label 0** and colour 1 unused.
- **Lemma 5.9 (p. 17).** A forest that is a small set S plus ζm copies of a rooted forest F, with each root having at most one neighbour in S, embeds rainbow in K[(1+ε)m].
- **Context they cite:**
  - Rosa–Širáň: gs ≥ 5(n−1)/7.
  - Adamaszek–Allen–Grosu–Hladký: range-relaxed into (1+ε)n labels when Δ ≤ ηn/log n.
  - The paper suggests (p. 3) proving range-relaxed labellings into (1+o(1))n for every tree as a next step.

**Method:**
1. Choose a degree window [Δ_i, Δ_{i+1}) carrying at most εn/2 edges, by pigeonhole over 4/ε windows. Let S_high be the vertices of degree ≥ Δ_{i+1} (§6).
2. Lemma 4.1 (p. 7) deletes a waste set W of size at most δn so that T − (W ∪ S_high) is ζn copies of one rooted forest F. Each root has at most one neighbour in S. The proof is elementary: Steiner-tree neighbours, repeated centroid splits, and pigeonhole on shapes via Cayley's formula.
3. Contract S_high to one vertex v and blocks of copies to single vertices. This gives T_aux, where v has bounded components.
4. Embed T_aux with v at 0 (Lemma 5.6). F̂ × d is a union of e(F̂) rainbow matchings. Each matching is a near-perfect matching in a linear 3-partite 3-uniform hypergraph {a, b, |a−b|}, built from an explicit near-regular graph (Lemma 5.2) and Molloy–Reed chromatic-index bounds (Theorem 5.3, Lemma 5.4).
5. Blow T_aux back up with rainbow matchings between intervals (Lemma 5.9, Fig. 5).
6. Place W arbitrarily. Repeated colours are at most εn, because W avoids high degrees and the window carries few edges.

**Relevance to us:**
- Lemma 5.6 is the only 0-placement statement: v at 0 when all branches at v are bounded, for example a spider with bounded legs. But it uses extra labels, so it does not give a graceful labelling.
- There is no leaf or path insertion keeping 0 fixed. The leaves are removed first and placed arbitrarily at the end.
- The paper went through refereeing: its acknowledgements thank "two anonymous referees" (p. 22). The venue is not printed.

---

## Where I inferred or skimmed

- **Mine, not the papers':**
  - the consequence of Lemma 5 for k-leaf trees and spiders;
  - the padding corollary of Theorem 11;
  - the comparison of Lemma 7 with batch 7;
  - the reading that the appendices were cut from a longer document.
- **Computed by me** (scripts in the session scratchpad, not in the repo; no number here enters README or the page):
  - the worked join;
  - the B.3 orders for b < 60;
  - the E.1 §4 lists for s ≤ 78;
  - the F table.
- **Read for structure only:**
  - A.1 §§4–9; A.2 §§4–5;
  - D.3 §§2–5; I.1–I.4; O; P;
  - the proof of Lemma 4.
- **In B, skimmed:** the proofs in §5.1 and §5.3 (Claim 5.5, the interval matchings).
