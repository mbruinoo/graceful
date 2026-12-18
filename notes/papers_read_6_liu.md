<!-- Helper hand-back: reading of B. Liu, arXiv:2612.24069v1 (77 pp.), supplied by the author. -->

# Papers read, batch 6: Liu, "A linear threshold for graceful leaf extensions of trees"

[B. Liu, arXiv:2612.24069v1](https://arxiv.org/abs/2612.24069) (Hunan University, 15 Dec 2026, 77 pp.). The title, author and number match what we expected.

**What was found.**

- **Main result (Classical, per the paper and its Lean code).** Take any tree H on n vertices and hang a_v new leaves at each vertex v. If the total edge count N is at least 10^1500 · n, the result is graceful. The vector a is fixed in advance and may contain zeros.
- **Nothing for small trees.** Every theorem needs enormous slack: N ≥ 10^106 · (…) or more, or a ≥ 1680n per site. None of them says anything about one leaf, a few leaves, or trees of our size. Van Bussel, 0-rotatable or 0-ubiquitous trees, Chung–Hwang and Koh–Rogers–Tan are never mentioned. I grepped the full text for each name.
- **Most usable for us.**
  - The size-free completion frame (Prop. 2.1, Lemma 2.2): with the old labels fixed, attaching leaves is a perfect matching of triples (request, unused label, unused length).
  - The *positive seed* notion (§1.1): 0 at the root, and the positive labels form the same multiset as the edge lengths, with gaps allowed. A tree with 0 at v and k leaves at v is graceful exactly when the tree without those leaves has a positive seed with exactly k gaps.
  - Our key sentence is the case where v has **no** leaf neighbour. That is exactly the case where this sink trick is unavailable.
- **No shifting.** No step in the paper inserts labels into the line and shifts the others. Old labels are always fixed absolute numbers in [0, N]. The one exception is a "movable pair" (§5.2), which rewrites two old labels.

---

## 1. Statements in Section 1 (pp. 4–6)

**Notation.**

- H(a) is H plus a_v new pendant vertices at each v.
- N = n − 1 + Σ_v a_v.
- L_u = Σ_{v≠u} a_v is the supply off u.

**Definitions.**

- **Positive consistent labelling, or positive seed (p. 4).** Rooted tree, root labelled 0, every other vertex a distinct positive integer. The **multiset of positive labels equals the multiset of edge differences**. Gaps in the label interval are allowed.
- **Span.** The largest label.
- **Signed seed (§3, p. 12).** Integer labels, root 0, distinct nonzero absolute values, and {|g(x)|} = {|g(x) − g(p(x))|} as multisets.
- **Prescribed gap (Thm 1.8).** Every old label other than 0 lies in [d, P(m,d)]. Here ℓ(t) = ⌊log₂ t⌋ and P(m,d) = 4097d(64ℓ(m) + 83).

**Statements.**

- **Thm 1.1 (Linear threshold).** For all n ≥ 1, every H of order n and every a ∈ ℤ_{≥0}^{V(H)}: if N ≥ 10^1500 n, then H(a) is graceful.
- **Cor 1.2.** A nongraceful tree with N edges has more than 10^{−1500} N vertices of degree ≥ 2. The proof takes H to be the induced tree on the internal vertices.
- **Thm 1.3 (Two sites).** If distinct u, v have min(a_u, a_v) ≥ T(n) = 1680n + 2549, then H(a) is graceful, whatever the distance between them. The paper notes that Wu's Prop. 3.2 already gives 1568n + 2.
- **Thm 1.4 (Linear positive span).** Every rooted tree with m edges has a positive seed of span ≤ 10^106 m.
- **Cor 1.5 (Prescribing zero).** If N ≥ 10^106 (n − 1 + L_u), then H(a) has a graceful labelling with 0 at u. Every vertex except the new leaves at u is labelled ≤ 10^106 (n − 1 + L_u).
  - Proof: first attach every leaf that is not at u. Take a seed of that tree rooted at u. Then give every unused label to a new leaf at u. A leaf at 0 with label x has difference x, so it "pays for itself".
- **Thm 1.6 (Dispersed supply).** Suppose some vertex o has a_v ≤ 5000n for all v ≠ o and L_o ≥ 10^1380 n. Then H(a) is graceful.
- **Proof of 1.1 (p. 5).** Choose o with the largest a_o.
  - If another vertex has ≥ 5000n leaves, use Thm 1.3.
  - Otherwise, if L_o is large, use Thm 1.6.
  - Otherwise use Cor 1.5.
- **Thm 1.7 (Quadratic bound).** If N ≥ 37 000 000 n², then H(a) is graceful.
- **Thm 1.8 (Prescribed gap).** Fix u and let L = L_u. Suppose m ≥ n − 1 + min(n − 1, L) and d ≥ max{400(m+4), 2(n − 1 + L) + 1}. If N ≥ P(m,d), there is a graceful f with f(u) = 0 and d ≤ f(v) ≤ P(m,d) at every other old vertex.
- **Cor 1.9.** If L_u = 0, then N ≥ P(n − 1, 400(n+3)) is enough to put 0 at u.
- **Remark after Cor 1.9 (p. 6).** Take a path rooted at an end, with L_u = 0. Any labelling as in Thm 1.8 needs an old label ≥ d(1 + ⌈log₂(n−1)⌉). This is proved in §7.

The paper states no conjectures and no open problems. Section 23.3 (p. 76) only lists limits: the constant is huge, prescribing zero needs a separate argument, the §7 lower bound concerns only labellings with a prescribed gap, and "the unrestricted graceful tree conjecture remains outside the scope".

---

## 2. Proof architecture in plain words

All leaves are attached at the very end, by one matching. The tree is never grown one leaf at a time.

1. **Prepare a core S.** Move some requested leaves into H: one leaf at every site with odd demand, plus small extras. From then on every remaining demand away from the anchors is even, so it comes in **pairs** (end of §3.2, p. 14).
2. **Label the core** with a seed (signed, positive or two-band). The labels are fixed numbers in [0, N], with deliberate gaps.
3. **Matching.** Fill all the unused labels and lengths with the remaining leaves:
   - **Prop 2.1 / Lemma 2.2 (pp. 9–10).** With the core labels f fixed, a graceful completion exists exactly when the 3-uniform hypergraph of triples (r, x, |x − f(p(r))|) has a perfect matching. Here x is an unused label and |x − f(p(r))| an unused difference. This needs no assumption on f.
   - **Lemma 2.2(i).** Each triple (p, x, d) has p + x + d = 2·max(p, x), which is even.
   - **Lemma 2.2(ii)–(iii).** Payments add up. The final check is just coverage of [0, N] and [1, N] plus the request counts.
4. **The tools used to attach leaves at a vertex other than 0.** In every one of them the old labels stay fixed.
   - **Direct pair (Lemma 2.5, p. 11).** At a parent labelled p, two leaves x and p − x give differences p − x and x, so the labels used equal the lengths used.
     - Statement: let B be a forbidden set of b slots. If J pairs are requested at sites labelled between 2(b + 2J) + 1 and N, all of them can be matched on identical sets of labels and differences in [1, N] \ B.
   - **Transfer identity (p. 16, credited to Hrnčiar–Haviar and Superdock).** Suppose two labels x, y sit as leaves at an anchor labelled A and x + y = p + A. Then they can both move to a parent labelled p, because |x − p| = |y − A| and |y − p| = |x − A|.
   - **Reflected columns (Lemma 2.3, p. 10).** A site z labelled H* has K pairs, and other sites labelled p_i have k_i pairs. Suppose:
     - K ≥ k_1 ≥ … ≥ k_t ≥ 1,
     - |B| + K < d,
     - every p_i ≥ d,
     - 2(d + Σ p_i) ≤ H*.

     Then all these pairs can be matched on one common set of labels and differences in [1, H* − 1] \ B. The proof uses cycles x → H* − x → … that alternate a reflection at z with subtracting p_i.
   - **Ordered displacements (Lemma 4.1, p. 16).** Suppose there are k pair requests at sites p_i with |p_i + A − P| ≤ W, and an anchor A ∈ {0, P}. Then a reflection block of depth k + 2W can be filled by those pairs plus 4W leaves at A, provided 2(L + k + 2W) ≤ P and L ≥ 1.
   - **Local seed moves at a nonzero parent labelled P (§3.1, Lemma 3.1, p. 13).** These grow the core, not the leaves:
     - two children y and P − y,
     - a path y, P − y, P − 2y,
     - **one child P/2**, the "forced half".

     Each adds new labels equal to the new differences.
     - Lemma 3.1 keeps reservations so that the forced half is always possible. If a vertex has a pending child, P is even and P/2 is unused. If it has a pending grandchild, 4 divides P and P/4 is unused.
     - **This is the paper's only way to add a single vertex at a nonzero parent.** It needs the label P/2 to be **free**, which is impossible in a gapless (graceful) labelling.
   - **Seven-edge word (6.2), Lemma 6.2 (p. 20).** Subdivide an edge U–V with six new vertices labelled x, V − y, V − y − x, U − x − y, U − x, y. The old length |U − V| survives, and the six new lengths equal the six new labels. Applied recursively, this gives a path of 6k inner vertices with uneven weights. The signed version is Lemma 13.1 (p. 43).
   - **Moving pair (5.2), p. 18.** This is the only step that **changes old labels**. Two high vertices labelled C, C − y below a low vertex y become D, D − y with D = C − 2t − λ. At the same time a pending path x, r, q, e under a low vertex λ gets C − 2t, C − t, t, C. The value C moves to e, and the length y is preserved.
   - **Dispersed case (§§11–22).** The pieces are:
     - a site-selection lemma (11.1),
     - compression of long unary chains to segments of 6k (Lemma 11.3, |R| ≤ 360|S|),
     - restoring the compressed tree (Lemmas 13.1–13.2),
     - "rings" of parent labels sharing a matching (Lemmas 14.1–14.3),
     - cyclic placements using Marshall Hall's theorem (Lemma 15.1: k elements of an abelian group A, k < |A|, have distinct x_i with x_i + e_i distinct) and its interval lift (Lemma 15.2),
     - a Beneš permutation network at the boundary (Lemma 20.1).

     Section 12 (p. 41) puts these together through four lemmas: 12.3 boundary/rim, 12.4 placement, 12.5 restoration/bands, 12.6 middle. I skimmed §§8–22 for statements only.

**Comparison with our moves.**

| Their item | Ours | Verdict |
|---|---|---|
| Completion = perfect matching with fixed core labels f (Prop 2.1) | Stretched-lengths rule for L/D/T | **Special case.** Inserting labels and shifting gives an order-preserving spread of a graceful labelling into [0, N]. Our rule is Prop 2.1 for cores labelled that way: the stretched length is \|f(x) − f(y)\| and the new edges take the missing lengths. Their f can be any injection. |
| Direct pair / transfer identity | D move (two leaves) | **Different mechanism, related arithmetic.** Their pair x, p − x at p pays its own lengths without shifting. A D move also needs the stretched old lengths to stay distinct. |
| Forced half P/2, sibling pair, three-path | L, D, P | **Different.** They need free gaps in the label set, and a graceful labelling has none. |
| Seven-edge word, path restoration | none | **Different** (edge subdivision). |
| Inserting labels into the line and shifting | our core operation | **Absent.** |

---

## 3. Small cases and obstructions

- **No small-leaf statement.**
  - The smallest hypotheses are Thm 1.3's 1680n + 2549 per site and Lemma 3.3's d ≥ 400(m + 4).
  - The only fully explicit small construction is §4 case (d), p. 15. It covers u, w, v where w has degree 2 and every other vertex is a leaf at u or v. The labels are 0, 1, b′+2 at u, v, w; the leaves at v get [2, b′+1] and the leaves at u get [b′+3, N]. This is a double-star-type labelling, nothing new.
  - The toy examples are: an edge 0–4 with one leaf at 0 and two at 4 (p. 9), where a wrong greedy choice blocks completion, and Example 2.4 (p. 11).
- **§7 "growth obstruction" (pp. 23–24). It is only about a *prescribed gap*.**
  - **Thm 7.1.** Suppose f is graceful on H(a) with f(u) = 0 and d ≤ f(v) ≤ M on every other old vertex. Put r = deg_H(u), and let Δ bound the other degrees in H. Then for every k ≥ 0 with M < (k+2)d, n − 1 ≤ rΔ^k + L·Σ_{j≤k} Δ^j.
    - Idea: a new leaf at u realises its own label. Any other positive old label is the length of an old edge whose larger end sits at least d higher. So the "top layers" X_i = N(u) ∪ {v : f(v) > M − (i+1)d} grow by at most a factor Δ, plus L.
  - **Cor 7.2.** For a path rooted at an end with L_u = 0, M ≥ d(1 + ⌈log₂(n−1)⌉).
  - The paper says this "gives no superlinear lower bound for ordinary unprotected one-site extensions". It says nothing about which vertex can carry 0 when there is no gap.
- **Not mentioned anywhere:** Van Bussel, 0-rotatable, 0-ubiquitous, Chung–Hwang, Koh–Rogers–Tan (grep of the full text).
- **One cited lead on prescribing 0, not read.** Dumas [2, Thm 1.1], "Almost all trees are graceful" (aiXiv:2612.03218v2), is cited for "an exponentially small exceptional proportion for gracefulness with **any prescribed zero** among unrooted isomorphism classes". If this is right, it is the closest literature statement to our 0-placement Observation. The proportion is asymptotic, so it allows small exceptions such as D′.
- **Unchecked claim to flag.** §1.4 (p. 7) cites Younso [18], "Every sufficiently large tree is graceful" (Hexagon:2612.01789v4), whose main theorem asserts exactly that. Liu says: "We have not independently verified their proofs." Several cited preprints are on "aiXiv"/"Hexagon" servers, and one (ref. [4]) credits an AI system as author. I have not seen any of them.

---

## 4. Lemmas that might bear on our key sentence

Our key sentence: v is not a leaf and has no leaf neighbour, and some leaf elsewhere can be added last by an L move while 0 stays on v.

1. **Seed reformulation.** This is my inference, not stated in the paper in this form, but immediate from the definition on p. 4.
   - Let T have a graceful labelling with 0 at v, and let T⁻ be T minus the k leaves at v. Then T⁻ has a positive seed of span n − 1 whose k gaps are exactly the labels of those leaves. The converse also holds.
   - For v with no leaf neighbour, k = 0, so the seed is the graceful labelling itself and there is no gap to absorb anything.
   - So in their language the key sentence asks for this: a tree T (with v having no leaf neighbour) and a leaf ℓ with parent q ≠ v, such that T − ℓ has a labelling with 0 at v whose label set is [0, n − 1] minus one value x, and whose lengths are [1, n − 1] minus one value |x − f(q)|.
   - This is a seed-like object with one unmatched label/length pair, routed to q instead of to 0. Writing it this way might make the tournament clearer. It is not a lemma of the paper.
2. **Lemma 2.2(i) parity.** For the last leaf, x + f(q) + (missing length) ≡ 0 (mod 2). This holds automatically once |x − f(q)| equals the missing length, so it gives no new constraint. It only says the parent label is x ± ℓ.
3. **Transfer identity (p. 16).** This is the natural tool for "move a leaf off the 0-vertex". If v had two leaves with labels x, y and some q had f(q) = x + y (with A = 0), both could move to q. But it moves leaves **in pairs**, and our v has no leaves at all. It would help a two-step version: build with leaves at v, then transfer them away. In a gapless labelling this needs x + y = f(q) with x, y the labels of leaves at v. For small trees it is checkable, and plausible in some cases.
4. **Forced half (Lemma 3.1).** It adds one vertex at a parent P via label P/2. That needs P/2 to be a gap, which a graceful labelling lacks. It is usable only after an insertion opens the gap. Our L move already includes that insertion, so the paper's version is the shift-free special case where the inserted label lands at P/2 **and** no old length changes. That cannot happen inside a graceful labelling unless the insertion is above every label.
5. **§7 layer counting.** The structural idea is: "a label high in the line must be realised by an edge from a higher layer". This is the kind of argument that might explain why the middle w of a two-star with a pendant path cannot be the last-leaf anchor. Its hypothesis (all old labels ≥ d > 0 except 0) does not hold in a graceful labelling of a small tree, where 1 is always used. The idea might transfer; the lemma does not.

**Honest view.** No lemma in the paper has hypotheses that small trees can meet, apart from the size-free frame (Prop 2.1, Lemma 2.2, the transfer identity, the seven-edge identity). The asymptotic machinery all spends slack we do not have. What we can take is vocabulary (seeds, gaps, pairs paying their own lengths) and one reformulation (item 1). Nothing here proves or refutes the key sentence.

---

## 5. Open problems stated

None are stated as problems or conjectures. The limits in §23.3 are listed in Section 1 above. Implicitly, the paper asks for smaller constants: it says "no claim of an optimal coefficient", and Wu's 1568n + 2 already beats Thm 1.3.

## 6. Lean formalisation (§23, pp. 75–76)

- **What is formalised.**
  - Lean 4.24.0 and Mathlib v4.24.0. The ancillary files are anc/graceful-lean/ and a standalone file.
  - The paper claims formal proofs of Thms 1.1, 1.3, 1.4, 1.6, 1.7 and 1.8, Cors 1.2 and 1.5, Prop 2.1, Thms 5.1, 6.1 and 7.1, and Cor 7.2. Entry points: `exact_linear_extension`, `exact_linear_internal`, `exact_two_anchors`, `exact_linear_seed`, `linear_zero`, `exact_dispersed`, `quadratic_extension`, `prescribed_zero`, `completion_iff`, `banded_seed`, `logarithmic_seed`, `protected_growth`, `logarithmic_lower`.
  - The statements use `SimpleGraph.IsTree` and give explicit bijections. Allowed axioms are propextensionality, choice and Quot.sound, and the kernel is replayed.
- **What is not claimed.** The formal check covers the Lean statements only. The paper says the correspondence between the text and those statements "remain[s] matter[s] for scholarly review".
- **Authorship.** OpenAI Codex was "used extensively" in the constructions, the estimates, the Lean proofs and the writing (p. 76).
- **Not checked here.** I did not download or run the Lean files.

## Reading coverage

- **Read closely:** §§1–7 and §§12.4 and 23.
- **Statements only:** §§8–11 and 13–15.
- **Skimmed:** §§16–22 (by grep for statement headers).
- **Not checked:** routine calculations.
- **Page numbers** are the paper's printed page numbers, which here equal the PDF page numbers.
