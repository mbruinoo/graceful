# Referee report: branchy blocks

No gap found in any proof; four wording fixes. Code written from the definition: `check.py`, `forks.py` here.

**Verdicts.** NO GAP FOUND: Lemma G, Reduction, Q, Q1 (with even-k parity), S (odd and even k), L translation, F2, B1, C1. WORDING: Q1 (1), F2 (2), B1 (3), C1 (4).

## Hand checks

- **G, Reduction, Q.** Roots and leaves cancel between labels and lengths. Σ label·q = Σ nonroot lengths − Σ nonroot labels = 0, Σq = −(N−r), and label = m+ρ gives m(N−r). The m−f remark is right.
- **Q1.** Fork charges are right, giving k+P entries of −2. g(P+1)−g(P) = 2(N−k−2P−1) ≥ 2(a+1) for P ≤ k−1. g(k) = k²+2ka−k gives k+2a ≥ 2m+1. For even k, k+2a is even, so ≥ 2m+2.
- **S.** p is a permutation. i+p(i) covers [j,3j] (odd k) and [j,3j+2]∖{2j+1} (even k). Lowest root − highest child = m+1−j (odd) or m−j (even), so ≥ 1 exactly in range. The top root equals m+N. Leaf count m−j (even k: m−j−1 gap cells plus the hole).
- **L.** Fork (x+y;x,y) has lengths {x+y,y,x} = its labels. The hooked case has leaf m+3k and N = 3k+1. Skolem-type b−a = i, d = m+1, shift d+k−1; the hook maps to m+3k.
- **F2.** Small k uses S, large k uses L (a = 0 perfect, a = 1 hooked); the residue sets partition all k.
  - k = 2m+1 is always covered by S (a = 0), so never a gap.
  - k = 2m+2: m odd is perfect; m even is hooked, so always in the gap.
  - The gap count for m ≤ 7, k ≤ 2m+12 is 48, as stated.
- **B1.** x=s1 gives ρ = 4s1. x=s2 gives 6s1 (alternative s2−s1 = s2 impossible). x=s3 gives s3 = s1+s2, ρ ≥ 4m+6.
- **C1.** By which label |x−y| equals:
  - (a) x = 2y. Pairing |ρ−x| = x gives z = x, contradiction, so ρ = x+z ≥ 3m+4.
  - (b) y = 2x. One pairing needs z = 3x/2 > x, contradicting ρ = x−z. The other gives (2u,4u,3u,6u), top 6⌈(m+1)/2⌉.
  - (c) One pairing has no solution. The other gives (z,2z,3z,4z).
  - So a_min = 2m−1 (m odd) or 2m (m even).

## Wording fixes

1. Q1: add "for P ≤ k−1"; write the parity step as "k+2a is even".
2. F2 header: "Proved outside the gap; inside it Conjecture F2′". Item 1's "one residue class" is two residues mod 4 depending on the parity of m. State that k = 2m+1 is covered by S.
3. B1: "x is the middle vertex" clashes with "s2 is the middle label"; say "inner vertex". Write out the rejected alternatives.
4. C1(a): 3m+4 is not attained at m = 0 (y = 1 forces z = 2 = 2y); the m = 0 minimum comes from (c). Write out the excluded pairings.

## Own code

- **S:** 484 blocks, m ≤ 10, c = 1..4, every allowed k, plus extra top leaves. Labels and lengths = [m+1,m+N]; all pass.
- **G:** glued to zigzag paths (m ≤ 8) with a second block stacked; all graceful.
- **Worked examples:** Lemma G, S (m=3, c=3, k=5), the m=1, k=4 fork, hooked m=1, k=5 and the gap 4-cycle all verify.
- **Single broom (exhaustive, m ≤ 6):** a_min = 3m.
- **Single chair (exhaustive, m ≤ 6):** a_min = 0, 1, 4, 5, 8, 9, 12, matching C1.
- **Leafless forks (independent search, m ≤ 2, k ≤ 5):** matches Q1, including gap cases m=0, k=2, 3.
- **Count:** 40,344 = 3·8·41².
