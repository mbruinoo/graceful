<!-- Helper hand-back: reusable small statements from three unverified preprints (Dumas; Younso; Liu), re-checked here by exhaustive computation. Scripts in src/attack2/explore/reuse/. Nothing committed. -->

# Reusable lemmas from the three preprints, checked by us

1. **We found eight small, self-contained statements across the three preprints. All eight pass our exhaustive checks.** The checks found no mismatch. Each statement uses only elementary arithmetic, so we can cite it with one line of credit and drop the large probabilistic machinery around it.
2. **The new constraint is a parity rule (from Younso, p. 53).** In every graceful labelling of every tree, the labels on even-degree vertices have an even sum. **Observation:** 0 failures on all 10,029,864 graceful labelled trees with m ≤ 12. It has a two-line proof. One corollary: if a tree has exactly one even-degree vertex, that vertex only ever carries even labels.
3. **The most useful statement for the 0-vertex question is "consistent labelling + fill at zero".** It is Younso's notion on p. 60 and Liu's "positive seed" on p. 4. Our test turned it into a sharp count:
   - *T plus k leaves at u is graceful with 0 at u* ⇔ *T has a consistent labelling at u with span ≤ m + k*. **Observation:** 600 of 600 agree (n ≤ 8, k ≤ 2).
   - The least such k is 0 or 1 for every rooted tree with n ≤ 12. So span m + 1 always suffices. Younso's Theorem 11 allows span 2^312·s and Liu's Theorem 1.4 allows 10^106·m.
4. **Dumas's reduction (proof of Lemma 3.1) is our leaf-peel lemma plus the classical "new leaf on the 0-vertex takes label m".** Its one-way implication holds in every case, n ≤ 13. Its converse fails exactly at the degree-2 case over Van Bussel's D-centres: 1, 1, 3, 3, 4, 5 failures at n = 8..13. The smallest is D′(2,1,2) on 8 vertices.
5. **Dumas's Lemma 6.1 (pendant 2-paths finished last) is more general than our move P / Lemma IC2 (c′), not the same.** Its iff checks out on 117,710 cases (n ≤ 8, p ≤ 2). But in 92.4% of pendant-2-path completions at m = 10, deleting the path and closing the gaps leaves a core that is not graceful. Our insertion rule never sees those completions. The same holds for single leaves (79.5%). So the real content of our "L move last" question is that the core must close up to a graceful labelling. Liu's matching frame (Prop. 2.1) does not ask for that.
6. **Five finite pieces are verified on grids and are cheap Lean targets:**
   - Dumas's four-longest table (3.1), m ≤ 10⁴, and his switch identity;
   - Younso's tip identity for α-labellings, on all 129,875 α-labellings with m ≤ 12;
   - Liu's seven-edge word, direct pairs (Lemma 2.5) and reflected columns (Lemma 2.3), on 1.5 million small cases.
7. **Dumas's (3.1) start is not universal at small sizes.** Among roots that satisfy his condition (∗) and carry 0, some have no graceful labelling that begins with his table: 172 of 5,877 orbits at n = 13. The smallest is the 8-vertex path rooted at its fourth vertex. This is harmless for Dumas, who uses the table only at huge n. It is a warning if we borrow the table.
8. **We should not lean on anything else in these papers** (list in §3). In particular, Younso's Lemma 5 (finitely many non-graceful trees per skeleton) and Lemma 7, and Liu's thresholds, rest on probabilistic or huge-constant arguments that we cannot check.

Status words below follow [CLAUDE.md](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/CLAUDE.md). The two-line arguments written here are **not refereed**, so nothing below is marked **Proved**.

---

## 1. Summary table

| # | Statement (source) | Relation to ours | Check | Lean |
|---|---|---|---|---|
| C1 | Reduction at a root failing (∗) (Dumas p. 4) | Composite of [leaf peel 2.1](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md) + top-end leaf | ⇒: 0 failures, n ≤ 13; converse fails (D′) | small |
| C2 | Pendant 2-paths last ⇔ row partition (Dumas Lemma 6.1, p. 11) | More general than [IC2 (c′)](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/legmove/PROOF_IC2.txt) | 117,710 / 117,710 agree | moderate |
| C3 | Four-longest start (3.1) and switch (Dumas pp. 4, 17) | New to us | arithmetic, m ≤ 10⁴; start missing for 2.9% of (∗)-orbits at n = 13 | tiny |
| C4 | Parity identity (Younso p. 53) ⇒ even-degree label sum is even | New to us | 0 failures, all 10,029,864 graceful labelled trees, m ≤ 12 | small |
| C5 | Consistent labelling / positive seed, fill at zero (Younso p. 60; Liu pp. 4–5) | Generalises "leaf on the 0-vertex takes m" | iff: 600/600; least span ≤ m+1 for all rooted trees n ≤ 12 | small–moderate |
| C6 | Tip identity for α-labellings (Younso p. 4) | New to us | 0 failures on 129,875 α-labellings, m ≤ 12 | small |
| C7 | Matching frame + parity of triples (Liu Prop 2.1, Lemma 2.2(i), pp. 9–10) | Same as our Addendum 2 when the core is graceful; more general otherwise | via C2 and identities | moderate |
| C8 | Local self-paying gadgets: direct pairs, reflected columns, §3.1 moves, seven-edge word (Liu pp. 10–12, 20) | Need gaps; no graceful analogue | 0 failures on grids | small each |

---

## 2. Details

### C1. Dumas's reduction at a root failing (∗)

**Quote (Dumas, p. 4).** Condition (∗): "Say that the root o satisfies condition (∗) if it has either at least two non-leaf children or a non-leaf child and at least two leaf children." From the proof of Lemma 3.1:

> "If all children of o were leaves, putting zero at o and distributing 1, …, |T| − 1 among them would be graceful. Thus o has exactly one non-leaf child and at most one leaf child. Denote the branch at the non-leaf child by U, and put s = |U|. If U had a graceful labelling with zero at its root, we could give o the label s, creating length s. Complementing these s + 1 labels by i ↦ s − i puts zero at o. The optional leaf child then receives s + 1, creating length s + 1. Hence U ∈ ℬ."

(Lemma 3.1 itself is a generating-function inequality. The reusable content is this reduction inside its proof. [Batch 7](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/notes/papers_read_7.md) called the reduction "Lemma 3.1".)

**In our language.** Take a placement of U with u at 0. Add one new point at the right end, joined by the longest bracket s to u, and flip the line. Now o is at 0. Then add a leaf on o with the new longest bracket s + 1, an end insertion.

**Relation to ours: the same, as a composite.**
- With no leaf child, it is the (⇐) half of our [leaf-peel lemma 2.1](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md).
- With the leaf child, it is the leaf peel applied to T − ℓ, followed by the classical step "a leaf on the 0-vertex takes label m".
- It adds no new case. It does organise the failing vertices: every rooted exception reduces to a root satisfying (∗).

**Checked** with [`c1_dumas_reduction.py`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c1_dumas_reduction.py), over all vertex orbits of all trees, n ≤ 13 ([output](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c1_dumas_reduction.out)).
- **Implication.** Implication cases are the roots failing (∗), not star centres, whose u carries 0 in U: 1, 3, 6, 13, 28, 66, 159, 395, 998, 2552, 6594 at n = 3..13. The implication held every time, with 0 failures. Each case also rebuilt Dumas's labelling from a witness and checked it graceful.
- **Converse** ("o carries 0 in T ⇒ u carries 0 in U"):
  - **Holds** in the leaf case. This agrees with the leaf peel, which is an iff.
  - **Fails** in the degree-2-with-leaf case, exactly 1, 1, 3, 3, 4, 5 times at n = 8..13. Each failure is the vertex next to the tip of a D′(a,b,L) pendant path, two steps from a failing vertex of size n − 2.
  - Smallest: D′(2,1,2) on 8 vertices, edges `0-1 1-2 1-3 0-6 6-7 0-4 4-5`, o = 4, u = 0 (u is the centre of D(2,1)).
  - **Observation (n ≤ 13):** a degree-2 vertex with a leaf neighbour always carries 0. This is consistent with [the D′ table](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md).
- **Two counts agree with the independent search** in [zero/REPORT.md](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md) §1.1:
  - The roots satisfying (∗) that cannot carry 0 are exactly the D-centres with L = 0: 1, 0, 2, 0, 1, 1, 4, 0 at n = 6..13.
  - The orbit counts reached at label 0 are 19, 47, 112, 283, 715, 1837, 4757, 12477, which is the rooted-tree count minus the failures.

**Lean.** Easy in the existing edge-list model of [`lean/LeafInsert.lean`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/lean/LeafInsert.lean): complement map plus `end_gaps`. About a day. The leaf-peel iff is the better target, since it contains this.

**Attribution line.** *Reduction at a root failing (∗): A. J. Dumas, "Almost all trees are graceful" (preprint, 2026), proof of Lemma 3.1; it is our leaf peel plus the top-end leaf.*

### C2. Dumas Lemma 6.1: pendant 2-paths finished last

**Quote (p. 10).** "A partial labelling is valid if it uses distinct labels from {0, …, m} and the edges with both ends labelled have distinct lengths. Given a valid labelling of C, let A be the set of labels of the p attachment vertices. Let P be the unused labels and D the unused lengths in {1, …, m}." The rows are (a; x, y; |a − x|, |x − y|) (6.2).

**Quote (p. 11).** "**Lemma 6.1.** Let o be a vertex of C, and let f be a valid labelling of C with f(o) = 0. If (A, P, D) has a partition into paths, then T has a graceful labelling that agrees with f on V(C)."

**In our language.** The core's brackets stay where they are on the final line [0, m]. The core may leave holes, and its brackets need only have distinct lengths. Each pendant path takes two empty points x, y and two missing lengths.

**Relation to ours: more general than our [Lemma IC2 addendum (c′)](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/legmove/PROOF_IC2.txt).**
- (c′) is the special case where the core, with its holes closed up, is itself graceful. Then the "valid" core is our placement stretched by the inserted points.
- [Batch 7](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/notes/papers_read_7.md) called the two the same. That is right only for those cores.
- The condition f(o) = 0 plays no role in the lemma.

**Checked** with [`c2_pathrows.py`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c2_pathrows.py) ([output](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c2_pathrows.out)).
- **(i) The iff.** "Rows exist ⇔ some extension is graceful" was tested by two independent searches. The cases were all trees with n ≤ 8, all sets of p = 1 or 2 vertex-disjoint pendant 2-paths, and every valid f of C. 117,710 cases, 0 mismatches.
- **(ii) How often the core does not close up to a graceful labelling.** We took every graceful labelling with m ≤ 10 and every pendant 2-path, deleted x and y, and closed the gaps.

  | m | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
  |---|---|---|---|---|---|---|---|
  | pendant 2-paths, core not graceful | 14.3% | 50.0% | 65.2% | 77.7% | 84.5% | 89.3% | **92.4%** |
  | single leaves, core not graceful | 23.5% | 33.9% | 49.5% | 59.2% | 68.2% | 74.2% | 79.5% |

  So most completions in the papers' frame are invisible to insertion moves.
- **Consequence for our key sentence.** In the papers' frame, "some leaf can be finished last with 0 on v" is equivalent to "v carries 0": restrict any graceful labelling. The entire difficulty of our L-move version is the requirement that the core closes up to a graceful labelling.

**Lean.** The iff over lists is a moderate target, about 2–3 days in the edge-list model. Liu claims a Lean proof of the general leaf version (`completion_iff`); we have not seen it.

**Attribution line.** *Completion of pendant 2-paths by a row partition: Dumas (preprint, 2026), Lemma 6.1; the general completion-as-matching frame is Liu, arXiv:2612.24069, Prop. 2.1.*

### C3. Dumas's four-longest start (3.1) and the switch

**Quote (p. 4).** "In each row the five labels are distinct. The edges ob, oc have lengths m, m − 1 in some order. The length of bd is m − 3, and the fourth edge has length m − 2." The rows are:
- o, b, c, d, e = 0, m, m−1, 3, 1, with ce an edge;
- o, b, c, d, e = 0, m−1, m, 2, m−2, with oe an edge.

**Quote (p. 17).** "In general, if a + c = x + y, then |a − x| = |c − y|. Thus interchanging x, y permits the replacement of a by c whenever the two rows are admissible."

**In our language.**
- The start puts the four longest brackets at the root.
- The switch reflects a two-bracket pair about the midpoint (a + c)/2.

**Relation to ours.** New to us. The switch is the pendant-path analogue of the [Hrnčiar–Haviar transfer](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/transfer/REPORT.md) (Classical).

**Checked** ([`c7_identities.py`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c7_identities.py), [output](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c7_identities.out)).
- The table is correct for every m = 7..10,000.
- The switch holds on [−12, 12]³.
- **Coarse probe** (`c1_dumas_reduction.py`; the search for the start is in [`enum_checks.py`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/enum_checks.py)). We took the roots that satisfy (∗) and carry 0, and asked whether some graceful labelling with 0 there begins with either row. It does not for 15, 31, 29, 71, 54, 172 orbits at n = 8..13, out of 46, 122, 317, 836, 2204, 5877. The share is not shrinking (2.9% at n = 13).
- Smallest: the path on 8 vertices, rooted at its fourth vertex.

**Lean.** Trivial (`decide`/`omega`), but not worth doing alone.

**Attribution line.** *Four-longest start and switch rows: Dumas (preprint, 2026), (3.1) and §7.2.*

### C4. Parity identity, and the even-degree rule

**Quote (Younso, p. 53).**

> "Let g label the already placed tree, and let A list the parent ranks of pending leaves with repetition. Subtract the used labels and lengths from the two equal complete sums. Since |x − y| ≡ x + y (mod 2), we get ΣA + ΣP + ΣD ≡ Σ_{v placed} (1 + deg_T v) g(v) (mod 2). Here T is the final tree … Thus it suffices to make the sum on even-degree vertices even."

**Whole-tree form (our restatement; two-line argument, not refereed).** In every graceful labelling g of a tree,

**Σ_{v : deg v even} g(v) ≡ 0 (mod 2).**

*Argument.*
- Σ_v g(v) = m(m+1)/2 = Σ_e |g(a) − g(b)| ≡ Σ_e (g(a) + g(b)) = Σ_v deg(v)·g(v).
- So Σ_v (1 + deg v)·g(v) ≡ 0. The coefficient 1 + deg v is odd exactly when deg v is even.

Younso's partial form is this identity split into placed vertices and pending leaves. Liu's Lemma 2.2(i) supplies the other half: every leaf triple has an even sum.

**In our language.** Count the odd labels sitting on even-degree vertices. That count is always even.

**Corollary.** If v is the only even-degree vertex, then v sits on an even label in every graceful labelling. (Such trees need n odd.)
- Example: the fork on 5 vertices (a degree-3 vertex with two leaves and a 2-path). Its degree-2 vertex takes exactly the labels {0, 2, 4}.

**Relation to ours.** New to us; grep finds nothing like it in the [README](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/README.md). It is a Rosa-style parity count. We have not searched the literature, so make no novelty claim.

**What it is good for.**
- It is a free filter on which labels a vertex can carry. For example, it rules out label 1 for such a v. That bears on the "carry label 1" route in [zero/REPORT.md](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md) §3.
- It gives a necessary condition before a leaf-batch completion: the placed sum Σ (1 + deg_T v)·g(v) must be even.
- It gives nothing for one last leaf; there it is automatic.

**Checked.**
- Whole-tree form: every graceful labelled tree with m ≤ 12, 10,029,864 labellings, 0 failures ([`enum_checks_12.out`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/enum_checks_12.out)).
- Partial form: every labelling with m ≤ 8 and every set of pending leaves whose parents are placed, 113,680 cases, 0 failures (`c7_identities.out`).
- Corollary: m ≤ 10, 0 odd hits on 1, 2, 5, 12, 33 trees at m = 2, 4, 6, 8, 10 ([`c4_parity_corollary.out`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c4_parity_corollary.out)).

**Lean.** A good first target. It fits the `Graceful E m` structure of [`LeafInsert.lean`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/lean/LeafInsert.lean) with deg x = `num (fun e => e.1 = x ∨ e.2 = x) E`. No tree structure is needed: it uses only that the labels are 0..m and the lengths are 1..m once each. About 100–150 lines; 1–2 days in core Lean, less with Mathlib `Finset.sum`.

**Attribution line.** *Parity identity for pending leaves: A. Younso, "Every sufficiently large tree is graceful" (preprint rev. 1.5, 2026), App. H, p. 53; the whole-tree form is our restatement.*

### C5. Consistent labellings (positive seeds), filled at zero

**Quotes.**
- Younso, p. 60: "A partial tree rooted at zero is *consistent* if its vertex labels are distinct nonnegative integers and its lengths are precisely the positive labels, each once. Every unused rank through N may then be filled by a leaf at zero."
- Younso, Thm 11, p. 61: "Every tree of order s with a specified vertex u has a consistent labeling rooted at u of span at most 2^312 s."
- Liu, p. 4: "A *positive consistent labeling*, also called a positive seed below, assigns zero to the root of a rooted tree and distinct positive integers to all other vertices. The multiset of the positive labels must equal the multiset of the edge differences. One can leave gaps in the label interval."
- Liu, Thm 1.4: "Every rooted tree with m edges has a positive consistent labeling of span at most 10^106 m."
- Liu, proof of Cor 1.5, p. 5: "Each of the N − m = a_u remaining labels, when given to a leaf at u, produces itself as a difference."

**In our language.** A seed is a set of brackets on [0, M] with holes. Every hole sits at the same position as a missing length, so a bracket from 0 to each hole fills both.

**Exact statement.** T + k leaves at u is graceful with 0 at u ⇔ T has a consistent labelling at u of span ≤ m + k. (⇐ fills holes at 0; ⇒ deletes the k new leaves.)

**Relation to ours.**
- It generalises our classical step "a leaf on the 0-vertex takes label m" from one hole at the top to holes anywhere.
- It is not our [Conjecture S1 "one spare label"](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/README.md) (README §19): S1 is about growth placements with lengths decreasing from the root.
- It is the cleanest form of "add vertices at the 0-vertex while 0 stays put": only leaves, any number, at any labels the core leaves free.

**Checked** with [`c5_consistent.py`](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c5_consistent.py) ([output](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/reuse/c5_consistent.out)).
- **(a) The iff.** Two independent searches compared it on all rooted trees with n ≤ 8 and k ≤ 2: brute-force seeds against the global graceful table. 600 agree, 0 disagree.
- **(b) Least span minus m.** This is the least number of leaves at u that lets u carry 0. Over all rooted trees with n ≤ 12 it is 0 or 1, never more. The value 1 occurs exactly at the failing orbits: 1, 1, 3, 3, 4, 5, 9 at n = 6..12.
  - **Observation (n ≤ 12):** every rooted tree has a positive seed of span ≤ m + 1. Younso's and Liu's bounds are 2^312·s and 10^106·m.
  - The existing [D′ data](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md) (n ≤ 15) implies the same for n ≤ 14. A vertex with a leaf neighbour and degree ≥ 2 never fails there.
  - **Conditional.** Van Bussel's Conjecture 6 (Z) implies span ≤ m + 1 for all rooted trees. After one leaf is hung at u, u is neither a D-centre nor a D′ end.

**Lean.** The iff in the edge-list model is small to moderate: lists of edges with root label 0, gaps, and `E ++ (gaps.map (0, ·))` is `Graceful`. About 2 days. Liu claims Lean for Thm 1.4 and Cor 1.5 (`exact_linear_seed`, `prescribed_zero`); unseen by us.

**Attribution line.** *Consistent labelling / positive seed and filling unused labels with leaves at 0: Younso (preprint, 2026), App. J, p. 60; B. Liu, arXiv:2612.24069, §1.1 and proof of Cor. 1.5.*

### C6. Younso's tip identity for α-labellings

**Quote (p. 4).** "Its folded alpha order has every edge between bands. In the compressed order an edge uv has length 1 + z_u + z_v. … Σ_v (deg v − 2) z_v = Σ_{d=1}^{a−1}(d − 1) − Σ_{i=1}^{2} l_i(l_i − 1) = 1 − ½(a + (l₁ − l₂)²)."

Here:
- a is the order;
- l₁, l₂ are the band sizes;
- z is the depth of a label from the cut: λ − g on the low side, g − λ − 1 on the high side.

**In our language.** In an α-placement every bracket straddles the cut, and its length is 1 + the two end depths. The identity is a weighted degree count of the depths that depends only on the two band sizes.

**Relation to ours.** New to us. It could give obstructions to α-cuts (our "α-cut", [zero/REPORT.md](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md) §4) with a prescribed vertex at 0. For example, for a path the two end depths must sum to a fixed number. We did not pursue this.

**Checked** in `enum_checks.py`. All α-labellings with m ≤ 12, 129,875 of them: 0 failures. The script also asserts length = 1 + z_u + z_v on every edge.

**Lean.** Small: one sum manipulation. 1 day.

**Attribution line.** *Tip identity for α-labellings: Younso (preprint, 2026), §2, p. 4.*

### C7. The completion-as-matching frame (Liu Prop. 2.1, Lemma 2.2)

**Quote (p. 9).** "A perfect matching is equivalent to a graceful completion with the fixed core labels." And: "**Proposition 2.1.** The equivalence with perfect matching holds for *any* map f: V(S) → ℕ, dropping the initial validity assumptions."

**Quote (p. 10).** "(i) The three cardinalities are equal. The sum of all entries in D, X, Y is even."

**Relation to ours.**
- For leaves on a graceful core it is our [Addendum 2 k-point rule](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/legmove/PROOF_IC2.txt), read in final coordinates.
- In general it is more general, for the reason measured in C2(ii).
- The leaf version is checked as part of C2(i), and the parity of triples in C7(3) of `c7_identities.out`.

**Attribution line.** *Liu, arXiv:2612.24069, Prop. 2.1 and Lemma 2.2.*

### C8. Liu's local self-paying gadgets

**Quotes.**
- Lemma 2.5 (p. 11): "Let B be a set of b forbidden slots. Suppose J pairs are requested at sites with labels at least 2(b + 2J) + 1 and at most N. All pairs can be matched on identical sets of labels and differences in [1, N] \ B."
- Lemma 2.3 (p. 10): "Suppose K ≥ k₁ ≥ ⋯ ≥ k_t ≥ 1, |B| + K < d, p_i ≥ d, 2(d + Σ p_i) ≤ H∗. The requests at z, v₁, …, v_t admit a matching using the same set of labels and differences in [1, H∗ − 1] \ B."
- §3.1 table (p. 12): two children y, P − y; a path y, P − y, P − 2y; one child P/2.
- (6.2) (p. 20): "U, x, V − y, V − y − x, U − x − y, U − x, y, V … Thus it retains the old length and adds the six inserted labels as lengths."

**In our language.** Each gadget adds brackets whose new points sit exactly at their own lengths. They live on seeds with holes. A graceful placement has no holes, so they have no direct graceful analogue. They are the natural tools after C5.

**Checked** in `c7_identities.out`, 0 failures throughout:
- Lemma 2.5: by its greedy proof, 101,389 cases (N ≤ 22, |B| ≤ 2, J ≤ 3).
- Lemma 2.3: by its cycle construction (2.2), 1,375,190 cases (d ≤ 7, t ≤ 2, p_i ≤ d + 2, k_i ≤ 3).
- §3.1 table: small P, y.
- Seven-edge word: 27,594 admissible (U, V, x, y) in [1, 29]⁴.

**Lean.** Each is small. Liu claims Lean (`carrier_columns`, `Covers.realize`); unseen.

**Attribution line.** *Direct pairs, reflected columns, local seed moves and the seven-edge word: Liu, arXiv:2612.24069, Lemmas 2.3, 2.5, §3.1, (6.2); Liu credits the local moves to Wu and to Younso's Lemma 10.*

The transfer identity on Liu's p. 16 is already in our notebook as **Classical** (Hrnčiar–Haviar 2001; Superdock), so it is not repeated here.

---

## 3. Useful-looking but not independently checkable: do not lean on these

The reasons are the probabilistic core, non-explicit constants, or constants too large to test.

- **Dumas.**
  - Thm 1.1 (almost all trees are 0-rotatable).
  - Props 3.2 and 6.2; Thm 8.1 (single-tree degree criterion); Thm 8.2.
  - Lemmas 7.2 and 7.4 (absorbers, random colour classes).
  - Lemma 8.3 is elementary but concerns edge-replacement distance, not labellings; not tested.
- **Younso.**
  - Main theorem.
  - Lemma 2 beyond its worked join (already checked in [batch 8](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/notes/papers_read_8.md)).
  - Lemma 4.
  - **Lemma 5** (finitely many non-graceful trees per skeleton; it would cover spiders with a fixed number of legs). Its proof uses B.3 seeds and limits with no rate.
  - **Lemma 7** (simultaneous single-leaf completion at linearly many distinct parents).
  - Theorems 8, 13, 14, 16.
  - Lemma 10 and Theorem 11 are deterministic, but their constants (512s, 2^312·s) are far above what we observe. We use only the definition (C5), not the bounds.
- **Liu.**
  - Thms 1.1, 1.3, 1.6, 1.7 and 1.8, and Cor 1.9 (all need N ≥ 10^1500·n, 1680n + 2549 per site, or similar).
  - Thm 1.4 as a bound. Cor 1.5's reduction is elementary and is C5.
  - The dispersed-supply machinery (§§8–22).
  - The Lean claims in all three papers are unseen by us.

---

## 4. Commands (in `src/attack2/explore/reuse/`)

```sh
python3 enum_checks.py 12 $SCRATCH/ztab12.pkl > enum_checks_12.out     # C4, C6, table for C1/C3/C5; ~5 min
python3 c1_dumas_reduction.py $SCRATCH/ztab12.pkl 13 > c1_dumas_reduction.out
python3 c2_pathrows.py 8 10 > c2_pathrows.out                          # ~12 s
python3 c5_consistent.py $SCRATCH/ztab12.pkl 8 2 12 > c5_consistent.out
python3 c4_parity_corollary.py 10 > c4_parity_corollary.out
python3 c7_identities.py 10000 8 > c7_identities.out                   # ~30 s
```

- `$SCRATCH` is any scratch directory; the pickle (2 MB) is not committed.
- The expected results were stated in the working notes before each run but not saved to a file. Two examples: "the converse of C1 fails exactly at D′" and "parity has 0 failures". Both held.
- The cross-checks of the global table against [zero/REPORT.md](https://github.com/mbruinoo/graceful/blob/claude/gallant-cray-edbmih/src/attack2/explore/zero/REPORT.md) §1.1 are in C1.
