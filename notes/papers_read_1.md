<!-- Helper hand-back, saved verbatim by the coordinator. -->

One of these papers has a move that can serve as the third move. In Hrnčiar–Haviar's Lemma 3 ("transfer"), every label stays put, the vertex count stays the same, and a whole branch is re-hung somewhere else. Applied once to a graceful path, it gives a three-leg spider. Van Bussel's open closed-configuration question is close to our run-based growth, and his Conjecture 6, if true, would prove the Graceful Tree Conjecture.

One title is not what we believed: the Van Bussel PDF is a different paper (see A1). I read all three PDFs in full and wrote no files.

## A. The three papers

**A1. F. Van Bussel, "0-Centred and 0-ubiquitously graceful trees", Discrete Math. 277 (2004) 193–218.** It is not "Relaxed graceful labellings of trees".

Definitions:
- **Def 1:** a labelling f is *k-centred* if f(centre)=k (for odd diameter, if one end of the centre edge gets k).
- **Def 2:** G is *k-ubiquitously graceful* if for every vertex v some graceful f has f(v)=k.

Theorems:
- **Thm 3:** "T of diameter 4 having 2 branches A and B, |A|≥|B|. T has a 0-centred graceful labelling iff there exist integers x, r such that |A|=(|B|+2−x)(r−1)−x, where 2≤r≤|E(T)|/2, 0≤x≤min(r−1,|B|), x even if r odd." Consequences: no 0-centred labelling if m is prime; always one if m≡0 (mod 4); always one if both branches have even size.
- **Thm 5:** "T diameter ≤4, T∉𝒟 ⇒ 0-centred graceful." Here 𝒟 is the set of diameter-4, centre-degree-2 trees that fail Thm 3.
- **Thm 7:** for diameter ≤4, (1) T∉𝒟′ ⇒ 0-ubiquitously graceful; (2) T∈𝒟′ ⇒ 0 can go on any vertex but one, up to automorphism. 𝒟′ is a 𝒟-tree with a path attached at its centre.
- Also Claim 8, Lemmas 11–12 and Corollaries 13–14 (below).

Technique: build the labelling as a sequence of partial labellings with a "closed configuration" (Def 10).
- The unused vertex labels X form one interval {x1..xr}, and the unused edge labels Y form one interval {y1..yr}.
- The parameters are (x;y) = (x1−y1; x1+yr).
- An unlabelled neighbour of a vertex labelled x or y can take the lowest or highest free label, and the configuration stays closed (Lemma 11 parts 1–3).
- Increment lemma: k odd shifts one parameter by an odd amount ≤k. Maintenance lemma: k even keeps the parameters. Finishing lemma: if everything left hangs off x or y, the labelling completes.

Worked example (Fig. 5): spider S(2,2,2,2,2) with centre 0, middle vertices 1,2,8,9,10, leaves 7,6,5,4,3.

**A2. P. Hrnčiar, A. Haviar, "All trees of diameter five are graceful", Discrete Math. 233 (2001) 133–150.** Confirmed.
- **Thm 1:** every diameter-4 tree is graceful (new proof).
- **Thm 2:** every diameter-5 tree is graceful or "nearly graceful" (at most two edges share a label).
- **Thm 3:** every diameter-5 tree is graceful.

Technique: start from a star or a near-star and apply a sequence of transfers u→v. A case analysis on the parities of branch counts (p,r,i;q,s,j) picks the sequence. It also uses a "backwards double 8-transfer" (1→n→2→n−1→1→n→2→n−1→3).

**A3. D.-J. Jin, S.-Z. Liu, S.-H. Lee, H.-L. Liu, X.-G. Lu, D. Zhang, "The joint sum of graceful trees", Comput. Math. Appl. 26(10) (1993) 83–87.**
- ⟨T+R⟩ is T and R joined by a new edge.
- **Thm 2.1:** T, R graceful ⇒ ⟨T+2R⟩ graceful, joining the 0-labelled vertices.
- **Cor 2.1:** ⟨λT⟩ is graceful.
- **Thm 2.2:** ⟨λT+2μR⟩ is graceful.
- **Def 3.1:** a *glue tree* has a graceful labelling with max_X f < min_Y f. This is exactly an α-labelling.
- **Prop 3.1:** ⟨2μR⟩ is a glue tree.
- **Thm 3.1:** T graceful, R* glue ⇒ ⟨T+R*⟩ graceful, joining T's 0-vertex to the "joint" (the vertex with label min_Y). The labelling is θ = f + min_Y f* on T, f* on X, f*+p on Y.
- **Cor 3.1:** ⟨λT+μR*⟩ is graceful.
- **Prop 3.2:** glue + glue is glue (stated without proof).

## B. Moves that turn one graceful tree into another

1. **Complement f ↦ m−f** (HH Lemma 1; Van Bussel §1.1).
   - Vertex count: unchanged.
   - Line picture: mirror the line.
   - Inference: if our L/D search does not allow reflection between steps, adding it costs nothing.

2. **Sprouting** (HH, before Lemma 2; Van Bussel §1.1).
   - Valid when f(v)=0: attach a leaf labelled m+1 at v. With the complement, repeating this builds every caterpillar.
   - It is reversible: if T has 0 on v and m on the leaf u, then T−u has 0 on v.
   - Vertex count: +1.
   - Line picture: our L move with the new point at the top end, attached to the vertex at label 0.
   - HH Lemma 2 extends this: glue a caterpillar, at a vertex of maximal eccentricity, onto the vertex labelled 0 or n.
   - Van Bussel §5 facts (1)–(2): glue a k-star at a 0-vertex by its centre or by a leaf, and 0 can then go to the star's leaves or centre.

3. **HH Lemma 3, the transfer.** Labels are unchanged, the vertex count is unchanged, and the move is reversible.
   - **(a)** Condition: u is adjacent to u1≠u2, and f(u1)+f(u2)=f(u)+f(v). Move: re-hang both branches T_{u,u1} and T_{u,u2} from u to v.
   - **(b)** Condition: 2f(u1)=f(u)+f(v). Move: re-hang T_{u,u1} at v.
   - **First-type transfer:** move a block of leaves k..k+m when u+v = k+(k+m).
   - **Second-type transfer:** move two blocks k..k+m and l..l+m when u+v = k+l+m.
   - Line picture (inference):
     - (b) reflects the bracket [u,u1] about its endpoint u1, so the length is kept and the whole far branch comes along.
     - (a) re-pivots two brackets from u to v so that their lengths swap.
   - Worked example (paper): star with centre n=19, then 0→18, 18→1 (first type), then 1→17, 17→2 (second type). The result (Fig. 8) has 19 adjacent to 0,18,1,17,2,16,3, and 0–15, 18–{4,5,14}, 1–{9,13}, 17–{6,10}, 2–{7,8,11,12}.
   - Spider check (my own, inference): take the zigzag path 0,5,1,4,2,3 and do (b) with u=2, u1=3, v=4. Leaf 3 moves to vertex 4 and the edge length is still 1. The result is S(1,1,3) centred at 4.
     - In general, one (b)-transfer on a graceful path, with v off the moved tail, gives a three-leg spider centred at v.
     - Several transfers in a row, mixed with L/D, are a natural third move. They are worth testing on S(5,20,26).

4. **Jin et al. Thm 3.1, block insertion** (inference on the line picture).
   - Take a glue (α-labelled) tree, shift its Y side up by p, and drop all of a graceful T (p vertices) into the gap.
   - With T a single vertex this is exactly our L move: insert one point at the α-gap, edge of length 1 to the joint.
   - Vertex count: +p.
   - Limit: the host tree must be α-labelled, so this is not a route to general spiders.

5. **Jin et al. Thm 2.1, doubling.** Copy R twice and interleave the copies by bipartition (formula 2). Vertex count: doubles plus |T|. It builds repeated structure, not long legs.

## C. Stronger-than-graceful properties
- **Van Bussel, 0-centred:** all trees of diameter ≤4 outside 𝒟 (Thm 5). Claim 8: diameter 4 with centre degree ≥3 is always 0-centred. Corollary 14: k odd is enough.
- **Van Bussel, 0-ubiquitous:** all trees of diameter ≤3, and all of diameter 4 outside 𝒟′ (Thm 7).
- **Van Bussel, limits:**
  - The smallest non-0-centred tree has order 6: centre with branches of sizes 2 and 1 (Fig. 1).
  - Table 1, non-0-centred counts for n=6..18: 1,0,2,0,1,1,4,0,5,2,3,0,7.
  - Table 2, non-0-ubiquitous counts for n=6..14: 1,1,3,3,4,5,9,9,14 (cumulative sums of Table 1).
  - In most failures, the only vertex that cannot take 0 is the far end of the pendant path.
- **HH:** every diameter-4 tree with odd central degree has a graceful labelling with the central vertex labelled n (so also 0).
- **Jin et al.:** being a glue tree (α-labelled) survives joint sums.
- Inference: Van Bussel's Conjecture 6 together with sprouting would prove the Graceful Tree Conjecture. Pick a leaf u whose neighbour v is not the bad vertex of T−u, then sprout. Our S(5,20,26) is not in 𝒟′ (its base would have |A|=|B|=1, m=4). So the conjecture predicts a labelling of S(5,20,25) with 0 at the tip of the 25-leg, followed by an end-L.

## D. Open questions stated in the papers
- **Van Bussel:**
  - Conjecture 4: the non-0-centred trees are exactly 𝒟.
  - Conjecture 6: the non-0-ubiquitously graceful trees are exactly 𝒟′.
  - Characterise trees that are not m-edge-centred or not m-edge-ubiquitous.
  - Constructions for (non-)ubiquitously graceful trees.
  - Characterise the non-0-centred bipartite (α) graceful trees; constructions for 0-ubiquitously bipartite graceful subclasses.
  - "Does every tree have some graceful labelling which can be obtained by way of a series of partial labellings with closed configurations? If not, what characterizes those that do (or those that do not)?" This is a one-interval free-label frontier, close to our run-based growth placements (inference).
  - Lobsters.
- **HH:** "It is not known whether every lobster is graceful."
- **Jin et al.:** no explicit open problems.
