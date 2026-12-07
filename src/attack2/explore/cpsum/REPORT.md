<!-- Helper hand-back, saved verbatim by the coordinator. -->

CP(h,s) — EXPLICIT SOLUTION FOR EVERY h ≥ 1 AND 0 ≤ s ≤ h+1 (cpsum)

## Result
Every case CP(h,s) with h ≥ 1 and 0 ≤ s ≤ h+1 now has an explicit solution, built from three rules:
- **Identity** for s ≥ h.
- **R7**, a family of seven translation pieces, for the "small s" region 3s ≤ h+1 (q even) or 3s ≤ h+4 (q odd), about s ≲ h/3.
- **The slide construction**: two end patches with a periodic two-block slide between them, for everything else.

Status: **Proved**. The complete written arguments are below. Under CLAUDE.md, a multi-agent result also needs two independent referees, and that check has not been run yet.

Why it matters: by the topblock3 duality theorem, this gives explicit top blocks for every k in [2m+2, 4m+2] and every m. The lines 2m+4..3m−1 and 3m+4..4m−1 are no longer limited to the solver range m ≤ 60.

Novelty is not checked. I did no literature search. The problem is "n non-attacking semi-queens on prescribed anti-diagonals", which is Skolem-like.

**Checks** (Observation, computed):
- Rule-by-rule check: cpsum.solve output was checked against topblock3/frame.is_cp (independent code) for every h ≤ 300 and every 0 ≤ s ≤ h+1. That is 45,750 instances, 0 failures.
- R7 for every admissible L: all 1,147,524 instances on 2q−1 ≤ n ≤ 5Q−1+4e with q < 300, 0 failures.
- Slide for every choice: every (u, t, m ≥ 0) combination for n ≤ 150, 22,430 instances, 0 failures.
- Slide, one choice per case: h ≤ 300 via check_slide.py, 30,000 instances, 0 failures.

**Coverage map for h ≤ 100:** no case is uncovered. The rule-by-rule map is in map_h100.txt (I = identity, R = R7, S = slide).

## Notation (the (n,q) form of the brief)
- n = 2h+1−s, q = h+1−s = 2Q+e with e ∈ {0,1}.
- r = 2Q−1+2e (this is the BQ difference), p = Q+r = 3Q−1+2e, g = r−Q.
- Target T = E ∪ W ∪ W̄, where:
  - E = {2y : Q+1 ≤ y ≤ n−Q};
  - W = {2Q+1+2e, 2Q+3+2e, …, 4Q−1+2e} (Q odd numbers);
  - W̄ = 2n+2−W.
  - This is exactly the brief's form: the smallest even ≥ q+1 is 2Q+2, the largest even ≤ 2n+1−q is 2n−2Q, and the odds in [q+1, 2q] are exactly W.
- A piece "[a,b]+d" means σ(i) = i+d for a ≤ i ≤ b. Pieces may be empty.
- An even shift d gives "mids" (i+σ(i))/2 = [a+d/2, b+d/2], i.e. even sums 2·mid.
- To prove a rule it is enough to show three things:
  1. the domains tile [1,n];
  2. the images tile [1,n];
  3. the mids of the even pieces tile [Q+1, n−Q], and the sums of the odd pieces tile W ∪ W̄.

## Rule 1: identity (q ≤ 1, i.e. s ∈ {h, h+1})
Q = 0, so the target is {2i}. This was already known.

## Rule 2: R7 (Proved)
**Statement.** Let Q ≥ 1. Take any integer L ≥ 0 such that all seven lengths below are ≥ 0. The default is L = ⌈(n−3Q)/2⌉. Then σ is:

| Piece | Domain | Shift |
|---|---|---|
| P0 | [1, n−2Q−2L] | +(2Q+2L) |
| P1 | [n−2Q−2L+1, Q] | +2L |
| P2 | [Q+1, n+1−2e−2Q−L] | +(2e−1) |
| P3 | [n+2−2e−2Q−L, 2n+1−2e−5Q−2L] | +(6Q+2L−2n−2+4e) |
| P4 | [2n+2−2e−5Q−2L, 2n+1−2e−4Q−2L] (length Q) | +(6Q+4L−2n−1+2e) |
| P5 | [2n+2−2e−4Q−2L, n−L] | +(4Q+2L−2n−1+2e) |
| P6 | [n−L+1, n] | −2Q |

**Proof.** Each line below is direct substitution.

- **Domains** are consecutive by construction: P0, P1, …, P6 tile [1,n].
- **Images** are consecutive in the order P5, P3, P2, P6, P1, P4, P0:
  - P5 → [1, 4Q+L−n−1+2e]
  - P3 → [4Q+L−n+2e, Q−1+2e]
  - P2 → [Q+2e, n−2Q−L]
  - P6 → [n−2Q−L+1, n−2Q]
  - P1 → [n−2Q+1, Q+2L]
  - P4 → [Q+2L+1, 2Q+2L]
  - P0 → [2Q+2L+1, n]
- **Mids of the even pieces** are consecutive in the order P3, P1, P0, P6:
  - P3: [Q+1, n−2Q−L]
  - P1: [n−2Q−L+1, Q+L]
  - P0: [Q+L+1, n−Q−L]
  - P6: [n−Q−L+1, n−Q]
  - Together they give exactly E.
- **Odd sums:**
  - P2 gives 2Q+1+2e, …, 2n+1−2e−4Q−2L.
  - P5 gives 2n+3−2e−4Q−2L, …, 4Q−1+2e.
  - So P2 ∪ P5 = W.
  - P4 gives 2n+3−2e−4Q, …, 2n+1−2e−2Q, which is W̄. ∎

**Range.** With L = ⌈(n−3Q)/2⌉ the lengths are ≥ 0 exactly when two conditions hold:
- n−3Q ≥ 0 (or ≥ 2 if e = 1);
- n ≤ 5Q−1+4e (from l5 ≥ 0: ⌊(n−3Q)/2⌋ ≤ Q−1+2e).

This contains every CP case with 2q−1 ≤ n ≤ 5Q−1+4e. In (h,s) that is 3s ≤ h+1 when q is even, and 3s ≤ h+4 when q is odd. (With L = max(⌈(n−3Q)/2⌉, n+1−2e−4Q), R7 extends up to n ≤ 6Q−2+4e.)

## Rule 3: slide construction (Proved)
σ has three parts:
- a low patch on [1, J1];
- the slide S on m ≥ 0 full periods [J1+1, n−J2];
- a reflected top patch on [n−J2+1, n]. If π is the patch in reflected coordinates x = n+1−i, then σ(n+1−x) = n+1−π(x).

**Slide S.** Let a_k = J1+kp. Then:
- U_k = [a_k+1, a_k+Q] gets shift +2r;
- D_k = [a_k+Q+1, a_{k+1}] gets shift −2Q.

**Low patches.** Each solves P'(J1): a bijection [1, J1] → [1, J1−Q] ∪ [J1+g+1, J1+r] with sums W ∪ {2y : Q+1 ≤ y ≤ J1}.
- F(u), 0 ≤ u ≤ Q, with J1 = p+u: [1,u]+r, [u+1, Q+u]+2r, [Q+u+1, 2Q]+(2e−1), [2Q+1, p+u]−2Q.
- G, with J1 = p+2Q−1+2e:
  - e = 0: [1,Q]+r, [Q+1, 2Q−1]+0, [2Q, 3Q−1]+2r, [3Q, 4Q−2]+0, [4Q−1, 5Q−2]−2r.
  - e = 1: [1, Q+1]+2Q, [Q+2, 2Q+1]−1, [2Q+2, 3Q+1]+2r, [3Q+2, 4Q+2]+0, [4Q+3, 5Q+2]−2r.

**Top patches.** Each solves P(J2): a bijection [1, J2] → [1, J2−r] ∪ [J2−r+Q+1, J2+Q] with sums W ∪ {2y : Q+1 ≤ y ≤ J2}.
- T(t), −1 ≤ t ≤ Q−1, with J2 = r+1+t: [1, Q−1−t]+(r+2+2t), [Q−t, r]+(2+2t), [r+1, r+1+t]−r.

**Patch lemmas.** Each patch is checked by listing images, mids and odd sums, exactly as for R7. For example, F(u):
- images: D → [1, Q−1+2e+u], C → [Q+u+2e, 2Q−1+2e], A → [r+1, r+u], whose union is [1, J1−Q]; and B → [2r+u+1, 2r+u+Q];
- mids: D → [Q+1, r+u], B → [r+u+1, J1];
- odd sums: A → 2Q+1+2e, …, 2Q−1+2e+2u, and C → 2Q+2u+1+2e, …, 4Q−1+2e.

The full piece-by-piece lists for G and T(t) are in the slide.py docstring and in my derivation. Each is three or four consecutive-interval checks of the same kind.

**Gluing.**
- Mids of period k: U_k gives [a_{k+1}−Q+1, a_{k+1}] and D_k gives [a_k+1, a_{k+1}−Q]. So the slide covers exactly the evens 2y for y ∈ [J1+1, n−J2].
- Images: D_k → [a_k−Q+1, a_k+g] and U_{k−1} → [a_k+g+1, a_k+r]. The whole of [1,n] is then tiled, in order, by:
  1. low patch [1, J1−Q]
  2. D_0
  3. low patch [J1+g+1, J1+r]
  4. the chain U_{k−1} ∪ D_k = [a_1−Q+1, a_m−Q]
  5. top patch [n−J2−Q+1, n−J2+g] (reflected)
  6. U_{m−1}
  7. top patch [n−J2+r+1, n]
- For m = 0 the two patches' image sets meet directly.
- The low patch covers E up to J1 plus W. The reflected top patch covers E from n−J2+1 plus W̄.

**Residues.**
- J1−p ∈ [0, Q] ∪ {2Q−1+2e} and J2−r ∈ [0, Q].
- So J1+J2−p−r takes every value in [0, 2Q] ∪ [2Q−1+2e, 3Q−1+2e], which is [0, p].
- Hence every n ≥ p+r equals J1+J2+mp with m ≥ 0.

**Range.** n ≥ 5Q−2+4e. In (h,s) that is 3s ≥ h−1 when q is even, and 3s ≥ h+2 when q is odd. Together with R7 and the identity this covers every (h,s).

## Dead ends (kept)
- **Mixed-difference zigzags.** Classes mod Q with differences Q and 3Q, for Q odd, give the odd window exactly, but they force n ≡ (Q−1)/2 mod 3Q. Zigzag-only designs force the reflection pairing a + a' ≡ n+1 (mod r) on the end intervals, so each design covers only one residue class.
- **S1.** The slide with one fixed pair of end patches covers only n ≡ 0 mod p (1,114 cases checked, 0 failures; s1.py). This led to the one-sided patch problems P and P', which I solved by CP-SAT (pj.py, toppatch.py) and then fitted by hand.
- **Other slides.** For a general two-block slide, the balance of the one-sided patch forces uw = Qr. So no slide has a period much shorter than about 3Q, and the slide alone cannot reach the region s ≲ h/3.
- **Class decomposition mod r.** It maps CP to local CP-like problems whose windows are not exact CP windows, so it is not a recursion.
- **Templates.** Most 5–6-piece translation templates found by the minimum-piece solver (minpieces.py) cover only thin wedges in (n,q) (tplcov.py). The 7-piece template taken from (n,q) = (31,13) covered the whole region n < p+r for n ≤ 70 (conecov.py). Solving it symbolically (tsym.py) showed one free length, L, and gave R7.
- **Fewest displacements.** Solutions with the fewest distinct values of σ(i)−i (mind.py) showed periodic "p−1 up by 2, 1 down" chains for small q. This was the hint for the slide.

## Picture
pictures.svg shows rook diagrams of R7 at h = 24, s = 7 and of the slide at h = 40, s = 25, with the pieces coloured. It has not been added to the web bench (I was told not to edit other folders).

## Files
All in /home/user/graceful/src/attack2/explore/cpsum/. There are no binaries, __pycache__ is removed, and all my processes have finished.

**Key files:**
- cpsum.py: solve(h,s), R7 and the checks above.
- slide.py: the slide construction.
- check_slide.py
- rulemap.py and map_h100.txt
- draw.py and pictures.svg

**Exploration files:**
- mind.py, minpieces.py, mp_sel.py
- template.py, tplscan.py, tplcov.py, conecov.py, tsym.py, t7.py
- s1.py, toppatch.py, pj.py, slidecheck.py

I made no commits. README.md, CLAUDE.md, INTUITION.md, LOG.md and the other folders are untouched. The modified topblock5 files in git status are not mine.
