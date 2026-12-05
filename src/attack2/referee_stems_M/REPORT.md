<!-- Helper hand-back, saved verbatim by the coordinator. -->

## Referee M on stems3/REPORT.md §1 (Core Lemma) and Prop. 2

**Verdicts in short**
- **Core Lemma:** no gap found. The statement and proof hold for every J, A ≥ 1, q ≥ 0, M ≥ q, including R = 0, A = 1, A = 2, the k = 1 step and the edge from the centre to w₁. Some wording fixes are needed (listed below).
- **Prop. 2:** every sum identity is correct and the mod-8 conclusion follows. But the Prop only covers cores where every leaf is on top (τ = 3). The report's summary and Open item 2 read it as a statement about all A = 3, q = 1 cores, and that is wrong. Mixed cores (some leaves on top, some at the bottom) satisfy every hypothesis of the Lemma and exist for J = 4, 5, 6, 7, 10, 11, none of which is ≡ 0, 1 (mod 8). They also exist for J = 8 and 9.
- **Certificate gap outside §1:** `certs_A4.jsonl` has no certificate for J = 23. `certs_A4.log` says "4 23 not found". So the claim "A = 4: J = 3..24 and 26" should read J = 3..22, 24, 26. The lifted claim "K = 4..25 and 27" becomes K = 4..23, 25, 27. Also, the report says the files contain repeated entries for some J; the current files have none (34 lines with 34 distinct J for A = 3, 22 lines with 22 distinct J for A = 4).

### 1. Core Lemma: the argument in full

Write T = τJ, Bc = βJ, s = σJ (number of same-side leaves) and K = κJ = J(A+q) − s. Then m = J(A+M), R = M − q, and T + Bc = J(A+q).

- **Edges.** Every path edge w_{k−1}w_k joins a top vertex to a bottom one, because sides alternate and w₀ (the centre, bottom coordinate 0) has k = 0. This includes the edge from the centre to w₁, whose co-length is c₁. Opposite-side leaves are also top–bottom edges. Same-side core leaves and progression leaves are same-side edges. That is all the edges: J·A path edges, J·q − s opposite leaves, s same-side leaves and RJ progression leaves, J(A+M) = m in total.
- **Labels.**
  - Top coordinates [0, T−1] become labels [m−T+1, m]. Bottom coordinates [1, Bc] stay [1, Bc]. The centre is 0.
  - Hub on top: the slots c_A + δ are coordinates [T, T+J−1]. Adding Jt for t = 0..R−1 gives coordinates [T, T+RJ−1], which are labels [m−T−RJ+1, m−T] = [Bc+1, m−T].
  - Hub at the bottom: the progression covers [Bc+1, Bc+RJ] = [Bc+1, m−T].
  - So the three pieces are disjoint and cover 0..m in both cases. When R = 0 the middle is empty, because m − T = Bc.
- **Lengths.**
  - The labelling is u ↦ m − u on top and b ↦ b at the bottom, slope ±1 within each side. So a same-side edge has length equal to its coordinate difference: |c_A − c_f| for a core leaf, δ + Jt for a progression leaf.
  - A top–bottom edge has length m − (u + b). This is ≥ 1 because co-lengths are ≤ K − 1 ≤ J(A+q) − 1 < m.
  - (S) gives the lengths [1, s]. (P) gives [s+1, s+RJ]. (K) gives m − [0, K−1] = [s+RJ+1, m], since m − K = s + RJ.
- **Decrease (Theorem 7, rooted at label 0).**
  - On the path, edge k+1 is shorter than edge k exactly when c_{k−1} < c_{k+1}.
  - For k = 1 this is c₀ = 0 < c₂, which always holds because c₂ ≥ 1 is a bottom coordinate. For 2 ≤ k ≤ A−1 it is (O). With A = 1 or 2 there is little or nothing to check.
  - The hub's parent edge (the centre edge when A = 1) has co-length ≤ K − 1, so its length is ≥ s + RJ + 1. That exceeds every same-side and progression leaf length (all ≤ s + RJ).
  - An opposite-side leaf needs c_A + c_f > c_{A−1} + c_A, that is c_f > c_{A−1}, which is (O). When A = 1 this is automatic (c₀ = 0, c_f ≥ 1).
  - Leaves have no children, so nothing more is needed for them.
- **(P) in the two cases.** The two forms of (P) agree: each names the first J coordinates after the core on the hub's side. They look different only because top coordinates start at 0 and bottom coordinates at 1.
- **Which hypotheses are needed.**
  - (O) is exactly equivalent to growth, given the other hypotheses.
  - At M = q (R = 0) the δ's are never used, so (P) is unnecessary for that single M. It is needed as soon as some M > q is wanted.
  - Exhaustive search (below) found no data, of the construction's shape, that gives a valid placement without (P) and (O).

**Wording fixes for §1**
1. Data: replace "τ, β with τ + β = A + q" by the integer counts τJ and βJ. τ, β and σ need not be integers, and the number of same-side leaves may differ from stem to stem (the mixed cores have τ = 11/4 at J = 4). The proof never uses integrality.
2. (O): "same-side path coordinates increase" should read "c_k > c_{k−2} for 2 ≤ k ≤ A". The case k = 2 holds automatically.
3. Lengths step: say that every path edge is top–bottom (alternation starting from the bottom centre), and that m − co-length is positive.
4. Decrease step: say "the co-length of edge k+1 exceeds that of edge k iff c_{k−1} < c_{k+1}". Note that k = 1 is automatic and that for A = 1 the hub's parent edge is the centre edge.
5. Core forms: the A = 4 form omits (P) and (O). They are δ ∈ [J+1, 2J] with b_h + δ = [3J+1, 4J], and u₃ > u₁, b_h > b₂.
6. Worked J = 4 certificate: re-checked by hand and by code (slots, small lengths, co-lengths, and the M = 2 stems as printed). It is correct.

### 2. Prop. 2

Each identity was re-derived. The setting is J stems, labels per stem u₁, b₂, u_h on the path and one top leaf u_f, so the co-lengths are {u₁, u₁+b₂, b₂+u_h}. Note that b₂ appears twice.
- (P): Σu_h = Σ[3J, 4J−1] − Σ[J+1, 2J] = 2J² − J. ✓
- (K): 2Σu₁ + 2Σb₂ + Σu_h = (9J² − 3J)/2 with Σb₂ = J(J+1)/2, which gives Σu₁ = 3J(J−1)/4. ✓
- (T): Σu_f = (9J² − 3J)/2 − Σu₁ − Σu_h = (7J² + J)/4. ✓
- D: Σ(u_f − u_h) = (5J − J²)/4, so D = (J(J+1)/2 − (5J − J²)/4)/2 = 3J(J−1)/8. ✓ This must be an integer, and since gcd(J, J−1) = 1 that forces J ≡ 0, 1 (mod 8).

**Wording fixes**
- "Leaves lying below their hub" means u_f < u_h in co-label coordinates. In labels these leaves lie above the hub. Say which.
- Say why D must be an integer: it is a sum of integers.
- Integrality of Σu₁ alone already gives J ≡ 0, 1 (mod 4).

**Scope gap.** τ = 3 is the case where all J leaves are on top. With q = 1 the Lemma also allows s top leaves and J − s bottom leaves, with τJ = 2J + s. My CP-SAT model of exactly the Lemma's hypotheses found such cores. Every one passes my hypothesis checker and my direct tree check for M = 1..20:

| J | s found |
|---|---|
| 4 | 3 |
| 5 | 4 |
| 6 | 4, 5 |
| 7 | 5, 6 |
| 8 | 6, 7, 8 |
| 9 | 7, 8, 9 |
| 10 | 8 |
| 11 | 9, 10 |

At J = 2 and 3 every s is infeasible; this is a CP-SAT proof, and for J = 3 my exhaustive enumeration agrees. So S(J,3,M) has a centre-0 growth placement for every M ≥ 1 at J = 4..11, including M = 1. That contradicts report summary item 2 ("needs J ≡ 0,1 (mod 8)") and the framing of Open item 2.

An explicit example: S(4,3,1) with stems 0–16–5–10–8, 0–12–2–6–7, 0–13–4–11–14 and 0–15–1–9–3. The lengths are 1..16 once each and decrease along every path.

### 3. Machine checks (my own code, written from the report text only)

The code is in `/home/user/graceful/src/attack2/referee_stems_M/`:
- `lemma.py`: the hypothesis checker, the construction, and a direct checker. The direct checker tests the S(J,A,M) shape, labels 0..m, lengths 1..m, the longest-first build from {0, m}, and the heap form.
- `run_certs.py`: runs every stored certificate.
- `negctl.py`: negative control.
- `exhaust.py`: exhaustive small-case search.
- `a3q1_mixed.py`: CP-SAT search for mixed A = 3, q = 1 cores.
- `certs_A3q1_mixed.jsonl`: the 15 mixed cores found.

Nothing was committed and no caches or binaries were left.

**What was covered**
- **All stored certificates:** every hypothesis holds, and the construction passes the direct check for M = q..100. Coverage is A = 3, q = 2 at J = 4..37; A = 4 at J = 3..22, 24, 26; and A = 3, q = 1 at J = 8, 9, 16, 17. The report's own run of the A = 3, q = 1 set went only to M = 50.
- **Negative control:** 5338 random label transpositions, skipping swaps of two leaves on the same hub, at M ∈ {q, q+1, q+3}. All 5338 were rejected.
- **Exhaustive search.** For each (J, A, q) below I enumerated all core data satisfying (T), (B), (S), (K), up to permuting stems, with every per-stem split of leaves between the two sides. For each core I compared (O) against the direct check at M = q. Then, for every assignment of the first middle row to the stems, I compared "all hypotheses hold" against the direct check at M = q+1..q+3.
  - **Result:** 0 disagreements, 0 soundness failures, and 0 valid placements without the hypotheses.
  - **Cases run (J A q):** 1 1 0; 1 2 1; 2 1 0; 2 1 1; 2 2 0; 2 2 1; 2 2 2; 2 3 0; 2 3 1; 2 3 2; 2 4 0; 2 4 1; 2 4 2; 2 5 1; 2 5 2; 2 6 1; 3 1 0; 3 1 1; 3 1 2; 3 2 0; 3 2 1; 3 2 2; 3 3 0; 3 3 1; 3 3 2; 3 4 0; 3 4 1; 4 1 1; 4 1 2; 4 2 0; 4 2 1; 4 3 1; 5 1 1; 5 2 1.
  - **Where the soundness direction was actually exercised** (cores satisfying all hypotheses, with their counts):

    | Case (J A q) | Cores |
    |---|---|
    | 5 2 1 | 244 |
    | 4 2 1 | 44 |
    | 3 2 2 | 16 |
    | 4 3 1 | 10 |
    | 3 3 2 | 6 |
    | 4 1 2 | 6 |
    | 3 4 1 | 2 |
    | 1 2 1 | 2 |
    | 3 2 1 | 2 |
    | 1 1 0 | 1 |
    | 2 1 1 | 1 |

    Most other cases have no full core.
