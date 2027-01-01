# Long's 10^550000 at its own numbers (1 January 2027 UTC)

**Answer.** We found no inequality in the live version of the argument that fails at n = 10^550000 in a way that breaks it,
and **no repair list that asks for six ordinary designations**: the most any list asks is five, which is what the numbers
can bear ([Five or six](#five-or-six), below). 185 comparisons were rewritten and evaluated at H = n/2 and H = n
(`src/longcheck/run.sh`, seconds); the same ones pass at n = 10^600000, 10^10000000 and 10^1000000000. This is a check of
the numbers and of one count, not a verdict on the proof, and not a claim that no inequality was missed. The theorem is
Long's claim (AI-generated, unrefereed).

**Five rows print "fails".** None of them is a live requirement as the argument is amended.

| row | what it is | repair |
|---|---|---|
| P2.0 | Part P asks omega_f H < xi m/100; false by a power of ten of about 3567 at the final values | already replaced by Part A section 3 (rows A3.1, A3.2 hold) |
| S2.T, S2.nH | Part S sentences T/H < 1e-71000 and n/H-1 < 1e-30000, written for older values | replaced by Part A section 6.1 (rows A6.fresh, S1.grid2 hold) |
| P24.sep-as-written | Part P section 2.4: at the smallest scale the indicator allows (s about 8e15 U) one term is about 3.9 times kappa s/10 | no larger n helps (n does not enter). The sum of errors is still below kappa s; and the labels concerned start near 1e31 U, where the stated bound holds (P24.sep-true) |
| A4.5b | what would happen if a list needed six ordinary designations | none does (below) |

**How tight is 550000.** In log10 H:
* 545456 is the largest least value over all rows that can be repaired by a larger n. It comes from rounded intermediate
  claims of Part A section 6.3 (1e1800 < H^.0033, and M_j <= H^(1+.034(j-1))). The whole table, apart from the rows above,
  holds from about n = 10^545457.
* 533262 is the largest once those rounded exponents are dropped: the condition W/b0 < 1e-3 of the matching theorem.
* So the stated threshold has under 1 percent of room against its own rounded exponents and about 3 percent against the
  real condition.

Other tight but passing rows (room in powers of ten): P2.V .57, P2.cut 1.46, P2.T 0, A6.inv1 0, A6.gap 1, P3.gapc 1,
V5.grid2 1, V5.gap 1. None of these moves with n.

**Correction to this page's first draft:** it said two bounds of Part A section 6.3 (I0 < H^1.495, J0 < H^.541) were false by
a hair. That was our arithmetic slip (a factor p0 in C1 counted once instead of twice). Both hold.

## Five or six

**Five.** No list that has to be satisfied at once asks for more than five ordinary designations. Part A section 4.4 says so;
we counted the lists of Folz sections 4.3 to 4.5 ourselves and get the same. The sentences "at most six" in Parts P section 3,
S sections 4.1 and 7, V5 section 3.2 and O are allowances (the probability bound they state holds for any six or fewer); none
of them points to a list that has six. So rho is not changed and row A4.5b never applies.

![one list with its roles, and the count for each list](../figures/long_five_or_six.png)

A window is a leaf with its neighbour (three kinds of entry: the anchor, one number, one length) or a path of 4 nodes (six:
the anchor pair a, b counted once, the numbers x, y, three lengths). A list fixes one entry and asks the others to be ready,
each on its own intact row.

| list (Folz section 4; as Long uses it) | which entry is fixed | ordinary designations | which | packet ports |
|---|---|---|---|---|
| repair step through an uncovered entry, path window (4.5, rule of 4.3) | any one of the six | **5** | the other five; the anchor pair is one | none |
| repair step, leaf window; or the join of three intervals | any one of three | 2 | the other two | none |
| preparing an uncovered path anchor with arbitrary ends (4.5) | the pair (a, b) | **5** | x, y near .40M and .60M, three lengths | none |
| parity correction on paths | the broken row's | 1 | one positive length of the other parity | none |
| sign correction, one piece | none | 2 | two lengths r and v - r | none |
| central step (terminal within K), path / leaf or join | one | 0 | none | 5 / 2 |
| padding, one fresh row (paths / leaves / joins) | none | 0 | none | 6 / 3 / 3, by Long's separate box count (A section 4.1) |
| rotation (Folz Lemma 3.1; Long's new one, A section 4) | none | 0 | none | up to 24 in Folz; Long counts these by the box argument, not by this supply |

Long's own additions to the lists, all smaller:

| list | ordinary designations |
|---|---|
| P section 3, long path test, first list (two supplied numbers) | 2 |
| P section 3, second list (anchor, two lengths) | 3 |
| greedy placement, up to three earlier neighbours (V6 section 8; P keeps 1e-6900) | 4 |
| long leaf test; forest below T | 2 |
| supplier opening, one offer | 1 |

* V6 section 8 writes the long path test as one list (x, y, anchor, two lengths: five). Part P splits it in two. Still at most five.
* Head shifts, gates and forest colours (S section 7, V5 section 3.1) remove candidates or lower the probability per designation;
  they add no entry. The anchor pair stays one designation (its two ends are offered at square-root rates).
* Fresh ports are a different supply. Five of them, at 4^-84 q each, still beat the exclusions (row A4.12). Six counted that way
  would not; the one six-port list, padding a path row, is handled by the box count, as Part A says.
* Limits: this rests on the text of Folz's section 4, not on his Lean files, which we did not open. It counts entries; it does
  not re-prove the probability per designation (1e-1718), the 1e-100 H^j candidates, or the repair procedure.

## The live values used

H is the working order, n/2 <= H <= n; D = log10 H. eta 1e-1501, E 1e-1510, tau 1e-1540, q 1e-1650, p1 1e-1750, p 1e-3500,
xi 1e-3600, rho 1e-9250, delta 1e-9450, zeta 1e-9550, z 1e-19400, k0 1e18500, omega_f 1e-13881, U 1e600, sigma 1e-12,
kappa 1e-13, eps 1e-7. m = 1e-13850 H, T = 1e4216 m, s0 = 1e-5300 m (dyadic rounding down, at most a factor 2).
Suppliers: Lc 1e4, Gc 1e10, Ll 2e30/p, Gl 1e35, F_i = 1e35 G_i L_i/p1 (F = Fl), C = 1e120 F/E, B = 1e-100 E/F.
alpha_s = 1e-40 delta/C (copies) or 1e-50 delta (seven nodes); omega_s = 1e-25 alpha_s p1/L_i; alpha_f = 1e-160 delta E/Fc.
Matching (Part A section 6.3): K 1e9700, a = 1/K, d = H^-.124, s = H^-.465, b0 = zH/100, q0 = 200, p0 = 1e-1800, p* = H^-.218,
A = H^.036, Delta = 1e200(b+1), block b = H^.171. Forest seed: E* = E/F, c* = 1e-2100 E*, Z = 1e22000.
V5 section 1 (long stretches) has its own constants, listed in the program.

## What was read

* Version 4 of the hexagon paper 2612.09063, as text, with a few pages viewed as images: the guide; all of Parts A, P, S,
  L, O; V6 sections 4, 5, 6 (to line about 2354 of the extracted text), parts of 7, 8, 9; V5 sections 1, 2, 3, 4, 7.
* Added for the second question: V6 sections 1 to 3 and 7.1 to 7.3 (all replaced by later Parts: V5 section 1, P section 4,
  S section 7 and P Theorem 2), so they add no rows; Folz sections 2 to 4 in the manuscript of 21 December 2026 that Long cites
  (commit d964fbc5d27e; the same text as on the repository's main branch today), and our own pages that use it, by search.
* **Not read:** most of V6 Appendix A (its rounding lemma is still used by V5 section 1.1); V5 sections 5 and 6 (replaced by
  Part L sections 1 and 2); version 2 except the opening of its section 7 (about 100 lines); Folz outside sections 2 to 4 and
  short spans; Younso, Liu; either author's program files (not opened, not run).
* **Where the live text leans on version 2:** the guide says the opening degree tests and the short-length procedure use
  version 2 sections 7 and 15. The degree thresholds now used are those of Part P section 3, which are in the table.
  V6 section 3 and version 2's own constants in sections 7, 12 and 15 were not checked; section 15 was not read.
* **Rows not recomputed:** the outputs the interval lemma of V5 section 1.1 takes from its rounding lemma (R < 1e62,
  trace < 421, d > 1e-182, p > 1e-376); the counting arguments themselves. The table holds comparisons of sizes only.
* The three boundary shapes' slope margins (Part P section 2.2) were recomputed by our own program and hold (floating
  point; the 160,160,1 shape has margin .000037, equal to the claim to the digits shown).

## The table

"set by" is the Part whose value or statement is the live one. Row names: A = Part A (A2..A4 sections 2..4; A5, A6, A62, A64
sections 5, 6, 6.2, 6.4; A7 formula 7), P2, P24, P3 = Part P, S = Part S, V5 = Part V5 section 1, V68 = V6 section 8,
O4 = Part O section 4 at Part P values, L14 = Part L section 1.4, T1 = the failure bound of Part P Theorem 2.
Margin = log10 of right side over left side, the smaller of H = n/2 and H = n. "least log10 H" = from where on the row holds
("any": already below 20000; "never": does not depend on n and fails).

| row | set by | comparison (our words) | at n=1e550000 | margin, power of ten | least log10 H | note |
|---|---|---|---|---|---|---|
| A2.1 | A | 1e100 F Fc delta < E | holds | 691 | any |  |
| A2.2 | A | F <= k0 | holds | 1.31e+04 | any |  |
| A2.3 | A | F <= xi T | holds | 5.31e+05 | any |  |
| A2.4 | A | 1000 xi T < alpha_f H | holds | 312 | any |  |
| A2.5 | A | 1000 s0 < alpha_f H / F | holds | 878 | any |  |
| A2.6 | A | 40 s0 < xi T | holds | 5.91e+03 | any |  |
| A2.7 | A | 1e10(Sseed+H^.276+n/k0) < 1e-90 En/(F Fc) | holds | 9.74e+03 | any |  |
| A2.8 | A | 200 xi T Fc/(1e-73 E n) < 1e-85 delta (omitted pieces) | holds | 315 | any |  |
| A2.9 | A | Fc*1e-80 delta n < 1e-70 En/(4F) (lost candidates) | holds | 800 | any |  |
| A2.10 | A | 9(100 xi T+2) < 1e-80 delta n | holds | 3.7e+03 | any |  |
| A2.11 | A | 200*1e2 xi T Q/(1e-70 En) < 1e-84 delta, Q<=2Fc+2 | holds | 316 | any |  |
| A2.12 | A | three shapes: 321*15^21 leaves per component < 1e28 | holds | 0.796 | any |  |
| A2.13 | A | dyadic classes of leaf counts below F are < 1e5 | holds | 0.75 | any |  |
| A2.14 | A | small shapes: 128*3e-50 < 1e-47 | holds | 0.416 | any |  |
| A3.1 | A | R = omega_f H <= 1e-30 m | holds | 1 | any |  |
| A3.2 | A | 1e9(delta T + R) <= xi T | holds | 638 | any |  |
| P2.0 | P, replaced by A3 | omega_f H < xi m/100 | **fails** | -3.57e+03 | never | superseded; false at live values |
| A4.1-paths | A | K a^nu >= 1e130 log H | holds | 5.42e+05 | any |  |
| A4.2-paths | A | 1e-130 K a^nu > 1e-8420 H | holds | 6.94 | any |  |
| A4.3-paths | A | requests 1e320 rho H < 1e-8420 H | holds | 510 | any |  |
| A4.1-leaves | A | K a^nu >= 1e130 log H | holds | 5.45e+05 | any |  |
| A4.2-leaves | A | 1e-130 K a^nu > 1e-8420 H | holds | 3.24e+03 | any |  |
| A4.3-leaves | A | requests 1e320 rho H < 1e-8420 H | holds | 510 | any |  |
| A4.4 | A | 1e-100-5*1718 >= deviations z, 10x | holds | 1.07e+04 | any | depends on Folz 4.5: five designations, not six |
| A4.5 | A | exclusions 1e6*1e320 rho < 1e-8700 (five designations) | holds | 224 | any | same |
| A4.5b | A | exclusions 1e326 rho < 1e-100-6*1718 | **fails** | -1.48e+03 | never | what six designations would give |
| A4.12 | A | exclusions 1e6*1e320 rho < 1e-100 (4^-84 q)^5 | holds | 321 | any | central list: five fresh packets, counted in notes (Five or six) |
| A4.6 | A | 1e16 rho (M/K)^13/0.09 < 1e282 rho | holds | 0.954 | any |  |
| A4.7 | A | 25*1e282 < 1e320 (positions touched) | holds | 36.6 | any |  |
| A4.8 | A | 2(.944^13+.077^13) < .95 | holds | 0.00206 | any |  |
| A4.9 | A | b+3c+bc < 5.007 | holds | 8.65e-05 | any |  |
| A4.10 | A | 16(4e6+1)^7 < 1e48 | holds | 0.581 | any |  |
| A4.11 | A | 1e17 delta < rho | holds | 183 | any |  |
| A6.grid-copies | A/P3 | 1e10 G/k0 < omega_s | holds | 231 | any |  |
| A6.gap-copies | P3 | 1e4 G alpha_s/F < 1e-5 omega_s | holds | 1 | any | text from an earlier Part, put at A values |
| A6.alloc-copies | A | alpha_s n > 1e6 F | holds | 5.32e+05 | any |  |
| S1.shift-copies | S1/P3 | 1000 G*7 alpha_s/F < omega_s/200 | holds | 3.85 | any | text from an earlier Part, put at A values |
| A6.fresh-copies | A | 1e6(omega_s+alpha_s) < 1e-30 delta | holds | 6.98e+03 | any |  |
| S1.grid2-copies | A | n/H-1 < 1e-9400 (alpha_s) | holds | 7.07e+03 | any |  |
| A6.grid-seven | A/P3 | 1e10 G/k0 < omega_s | holds | 3.65e+03 | any |  |
| A6.gap-seven | P3 | 1e4 G alpha_s/F < 1e-5 omega_s | holds | 1 | any | text from an earlier Part, put at A values |
| A6.alloc-seven | A | alpha_s n > 1e6 F | holds | 5.35e+05 | any |  |
| S1.shift-seven | S1/P3 | 1000 G*7 alpha_s/F < omega_s/200 | holds | 3.85 | any | text from an earlier Part, put at A values |
| A6.fresh-seven | A | 1e6(omega_s+alpha_s) < 1e-30 delta | holds | 14 | any |  |
| S1.grid2-seven | A | n/H-1 < 1e-9400 (alpha_s) | holds | 100 | any |  |
| A6.fresh-forest | A | 1e6(omega_f+alpha_f+T/H) < 1e-30 delta | holds | 148 | any |  |
| A6.grid-forest | A | 1e10 G/k0 < omega_f | holds | 4.57e+03 | any |  |
| P3.gap7 | P3 | 7 Gl... gap: h/L>720 at h>=F/7 | holds | 1.82e+03 | any | text from an earlier Part, put at A values |
| P3.gapc | P3/S1 | copies: G >= 1e5 L | holds | 1 | any | text from an earlier Part, put at A values |
| A6.H1 | A | 2Z+1000G(H^.132+Sseed+2) < H^.133 | holds | 512 | 165417 |  |
| A6.H2 | A | 2Z+1000G(H^.305(b+1)+Sseed+2) < H^.478 | holds | 1.06e+03 | 46027 |  |
| A6.H3 | A | 1e10 F H^.825 < B n | holds | 8.39e+04 | 70404 |  |
| A6.H4 | A | H^.042 > 1e12 L | holds | 1.96e+04 | 84341 |  |
| A6.H5 | A | 1e10 H^.478 < omega H (smallest omega) | holds | 2.69e+05 | 34980 |  |
| A6.H6 | A | H^.522-scale: heavy shift H^.478 <= H^.52/(6e5 L) | holds | 1.96e+04 | 84193 |  |
| A6.Z | A | 10 Z^2 < s0/3 | holds | 4.87e+05 | 63152 |  |
| A7.2 | A | M2 <= 1e15 H k0^1 <= H^{1+.034(1)} | holds | 185 | 544560 |  |
| A7.3 | A | M3 <= 1e15 H k0^2 <= H^{1+.034(2)} | holds | 385 | 544339 |  |
| A7.4 | A | M4 <= 1e15 H k0^3 <= H^{1+.034(3)} | holds | 585 | 544265 |  |
| A6.supply | A | 144 M2/B^2 < 1/2, B=1e-1520 H | holds | 5.28e+05 | 21558 |  |
| A6.inv1 | A | F s0/H <= 2e-13800 | holds | 0 | any |  |
| A6.s0 | A | z H/s0 < 1e-249 | holds | 0.699 | any |  |
| A6.mean | P3/A | zeta T + 100 z H < xi T | holds | 5.95e+03 | any | text from an earlier Part, put at A values |
| A2.4arms | A2.4 | 1e8 F^2 xi T/(sigma s0) < z H | holds | 5.14e+05 | 36038 |  |
| A2.4mom | A2.4 | 11 xi T 27 <= 1e3 H (main star moments) | holds | 1.32e+04 | any |  |
| A5.A1 | A | 1e30/omega <= A=H^.036 (smallest omega) | holds | 1.52e+03 | 507759 |  |
| A5.A2 | A | 1e6 H/(sigma s0) < A | holds | 632 | 532454 |  |
| A6.D | A | Delta = 1e200(b+1) < H^.172 | holds | 350 | 200001 |  |
| A6.p0 | A | 1e1800 < H^.0033 | holds | 15 | 545456 | stated exponent |
| A6.K | A | K=1e9700 < H^.018 | holds | 200 | 538890 | stated exponent |
| A6.RK | A | K/p0 < H^.0213 | holds | 215 | 539907 | stated exponent |
| A6.mu | A | mu = 1e3626 H^-.132 < H^-.125 | holds | 224 | 518001 |  |
| P2.mu | P thm | mu <= d/4 | holds | 773 | 453326 | text from an earlier Part, put at A values |
| P2.q0 | P thm | q0 mu <= 1, q0=200 | holds | 6.9e+04 | 27488 | text from an earlier Part, put at A values |
| P2.Kd | P thm | K d <= 1 | holds | 5.85e+04 | 78227 | text from an earlier Part, put at A values |
| A6.acc | A | 4a+1/K <= zeta (a=1/K) | holds | 149 | any |  |
| A6.screen1 | A | rows with 2 head contacts: M4^1/4 (5H^.132)^3/4 < H^.4 | holds | 1.42e+04 | 272143 |  |
| A6.screen2 | A | block crossing: 100(H/b+1)(1+H^.133)M1/H < zH/100/4 | holds | 1.49e+03 | 510806 |  |
| A6.screen3 | A | rare tokens: M4^1/4 (1e8 H^1.132 p*)^3/4 < zH/100/4 | holds | 2.19e+03 | 516084 |  |
| A6.screen4 | A | related marked pairs: M4^1/3 (1e190 H^.868)^2/3 < zH/100/4 | holds | 1.04e+04 | 432208 |  |
| A6.screen5 | A | related unmarked pairs < zH/100/4 | holds | 1.79e+05 | 120936 |  |
| A6.rep | A | 1e25 M3/(H (omega tau)^4) < zH/100 | holds | 4.14e+05 | 135600 |  |
| A6.I0 | A6 | I0 < H^1.495 | holds | 1.27e+03 | 531858 | stated exponent |
| A6.J0 | A6 | J0 < H^0.541 | holds | 1.37e+03 | 532876 | stated exponent |
| A6.J* | A6 | J* < H^0.456 | holds | 1.72e+03 | 539639 | stated exponent |
| A6.lam | A | lambda < H^-.728 | holds | 1.05e+03 | 533847 | stated exponent |
| A6.V | A | V < H^-.252 | holds | 562 | 533799 | stated exponent |
| A6.nuM3 | A | nu M3 < H^.963 | holds | 1.13e+03 | 537005 | stated exponent |
| A6.Js | A | J*/s < H^.921 | holds | 1.72e+03 | 539639 | stated exponent |
| A6.sq | A | square root in W < H^.930 | holds | 1.7e+03 | 527464 | stated exponent |
| A6.W | A | W < H^.9635 | holds | 1.41e+03 | 533936 | stated exponent |
| A6.b0 | A | H^.964 < b0 | holds | 398 | 538945 | stated exponent |
| T1.mom | A/P thm | N0 (4q0/a)^q0 (q0 mu)^(q0/2) < 1e-3 | holds | 4.33e+06 | 190871 |  |
| T1.exp1 | A/P thm | N exp(-a^2/(4t*(2Kd+s+V))) < 1e-3 | holds | huge | 234767 |  |
| T1.exp2 | A/P thm | N^2 exp(-d^2/(8t*V)) < 1e-3 | holds | huge | 478878 |  |
| T1.W | A/P thm | W/b0 < 1e-3 | holds | 2.08e+03 | 533262 |  |
| T1.I | A/P thm | (I0+3t*M4) l^2 families/b0^2 < 1e-3 | holds | 2.4e+05 | 132266 |  |
| A6.conc | A | list counts: z^2 H^{2j}/(1e6 H (1e100(b+1)^2 H^{j-1})^2) > H^.24 | holds | 2.79e+03 | 513238 |  |
| A6.heads | A | 103 H^.132 < 1e-100 H (free leaf line) | holds | 4.77e+05 | any |  |
| A64.zr-copies | A | z H < 1e-10 p r* | holds | 1.16e+03 | any |  |
| A64.om-copies | A | omega_s H/(p r*) <= 2e-21 | holds | 1.73e-12 | any | equality by construction |
| A64.zr-seven | A | z H < 1e-10 p r* | holds | 4.61e+03 | any |  |
| A64.om-seven | A | omega_s H/(p r*) <= 2e-21 | holds | -8.53e-14 | any | equality by construction |
| A64.zm | A | z H < 1e-10 p m | holds | 2.04e+03 | any |  |
| A64.zh | A | zH/h < 1e-248 for h >= s0/3 | holds | 1.22 | any |  |
| A64.zh2 | A | zH/h < 1e-5548 for h >= m/10 | holds | 1 | any |  |
| A64.early | A | 4e10 xi h + ... < p h/10 (m/10<=h<=T) | holds | 88.1 | any |  |
| A64.s0m | A | 4 kappa s0 < p m/200 | holds | 1.81e+03 | any |  |
| A64.xiT | A | omega_f H/T < 1e-4245 | holds | 2 | any |  |
| A64.long | A | 1e15(delta+xi+1/L) < p/10 (seven) | holds | 14.3 | any |  |
| A64.long2 | A | 1e15 omega_f H/T < p/10 | holds | 731 | any |  |
| A64.list2 | A/P3 | 1e17 delta < 1e-5170 | holds | 4.26e+03 | any |  |
| A64.z2 | A/P3 | z < 1e-5180 | holds | 1.42e+04 | any |  |
| P3.joint2 | P3 | p <= 1e-2*1718 | holds | 64 | any | text from an earlier Part, put at A values |
| P3.joint1 | P3 | p1 <= 1e-1718 | holds | 32 | any | text from an earlier Part, put at A values |
| S7.four | S7/P | 1e-6900 <= 1e-4*1718 | holds | 28 | any | text from an earlier Part, put at A values |
| A64.greedy | A | 1e15 delta < 1e-6900 | holds | 2.54e+03 | any |  |
| S63.win | S6.3 | 1e12 delta < 1e-1710/100 (pending windows) | holds | 7.73e+03 | any | text from an earlier Part, put at A values |
| S63.mu | S2/V5 | anchors 1e6 q <= tau (fit in the windows) | holds | 104 | any | text from an earlier Part, put at A values |
| P2.a | P2 | m >= 1e14 U | holds | 5.36e+05 | any | text from an earlier Part, put at A values |
| P2.b | P2 | 1e16 s0 < m | holds | 5.28e+03 | any | text from an earlier Part, put at A values |
| P2.c | P2 | T < 1e-10 H | holds | 9.62e+03 | any | text from an earlier Part, put at A values |
| P2.d | P2 | delta <= xi <= 1e-10 | holds | 5.85e+03 | any | text from an earlier Part, put at A values |
| P2.T | P2/A | 1e16 xi^-7/6 <= 1e4216 | holds | 0 | any | text from an earlier Part, put at A values |
| P2.V | P2.3 | (1e13 m/T)^6/7 < xi/100 | holds | 0.571 | any | tight: 0.57 orders |
| P2.cut | P2.3 | (2e14 m/T)^6/7 < xi | holds | 1.46 | any | tight: 1.4 orders |
| P2.floor | P2.3 | 1e28/(sigma^2 U) < 1e-9 | holds | 539 | any | text from an earlier Part, put at A values |
| P2.mass | P2.3 | 321*10*1e13/(sigma^2 U) < 1e-12 | holds | 547 | any | text from an earlier Part, put at A values |
| P2.labels | P2.3 | .999965+1e-5 <= .99998 | holds | 2.17e-06 | any | text from an earlier Part, put at A values |
| P2.em | P2.3 | 1.004017*.99562+1e-6+1e-4 < .9999 | holds | 7.8e-05 | any | text from an earlier Part, put at A values |
| P2.flat | P2.3 | 5e13 s0 < m/10 | holds | 5.29e+03 | any | text from an earlier Part, put at A values |
| A3.err | A3/V5 | 16e-7+1.2e5e-12+4e-22 < 1e-5 | holds | 0.764 | any |  |
| P24.col | P2.4 | 321*1e15*1e-35 < .001 kappa | holds | 1.49 | any | text from an earlier Part, put at A values |
| P24.var1 | P2.4 | 1e6 a^2 b^3 s^-.35 < s^-.05 at s=U | holds | 50 | any | text from an earlier Part, put at A values |
| P24.var2 | P2.4 | 1e6 a b s^-.20 < s^-.05 | holds | 31 | any | text from an earlier Part, put at A values |
| P24.pair | P2.4 | 1e16k s^-(k-1)/2 < A_k/4, k=2 | holds | 57.4 | any | text from an earlier Part, put at A values |
| P24.pair644 | P2.4 | same, k=644 | holds | 1.05e+05 | any | text from an earlier Part, put at A values |
| P24.tok | P2.4 | 644+644^2 <= 1e6 and 645*321 < 1e6 | holds | 0.382 | any | text from an earlier Part, put at A values |
| P24.rep | P2.4 | 2*644^2*321/sigma < 1e22 | holds | 1.57 | any | text from an earlier Part, put at A values |
| P24.sep-as-written | P2.4 | 321(U+1)/s < kappa/10 at s=1e30 U/1.2e14 | **fails** | -0.586 | never | as written: total still < kappa |
| P24.sep-true | P2.4/L2.1 | 321(U+1)/s < kappa/10 at s=(h*-U)/2e13 | holds | 1.19 | any | repair: labels start at h*-U ~ 1e31 U |
| P24.total | P2.4 | per-scale errors .3+.001+.4 < 1 (of kappa s) | holds | 0.154 | any | text from an earlier Part, put at A values |
| P24.G | P2.4 | 321*1e15/1e35 < kappa/30 | holds | 3.02 | any | text from an earlier Part, put at A values |
| L14.s | L1.4 | U >= max(1e600, kappa^-40) | holds | 80 | any | text from an earlier Part, put at A values |
| A62.indiv | A6.2 | 642e-30 < 1e-26 | holds | 1.19 | any |  |
| O4.1 | P4.1 | c* n > 1e2600 (here: 1e2600/c* < 1e549999) | holds | 5.38e+05 | any | text from an earlier Part, put at A values |
| O4.2 | P4.1 | log2(1/c*) < 1e6 | holds | 1.53 | any | text from an earlier Part, put at A values |
| O4.3 | P4.1 | 4 Sseed^2 < Z/(3G) | holds | 1.24e+03 | any | text from an earlier Part, put at A values |
| O4.4 | P4.1 | Sseed < 1e10361 | holds | 0.699 | any | text from an earlier Part, put at A values |
| O4.5 | P4.1 | 10 Z < n | holds | 5.28e+05 | any | text from an earlier Part, put at A values |
| O4.6 | O4 | packing: (J+2)p+2h^{J/2}(c*n+h(J+2)p) < E* n/(3h), J=1006, h=1e4 | holds | 26.2 | any | needs E* only through c* |
| O4.7 | O4 | 500*floor(.9*2) > 94*2+92 | holds | 0.25 | any | text from an earlier Part, put at A values |
| O4.8 | O4 | 500*90 > 250*100+93*100+92 | holds | 0.117 | any | text from an earlier Part, put at A values |
| O4.9 | O4 | 250*101+93*100+1 < 450*100-500/U | holds | 0.115 | any | text from an earlier Part, put at A values |
| O4.10 | O4 | 502*301 < 9999*100/4 (star scan) | holds | 0.219 | any | text from an earlier Part, put at A values |
| S2.trade | S2/A | 1600 tau/1e-1520 < 1e-15 (trade density) | holds | 1.8 | any | text from an earlier Part, put at A values |
| S2.group | A6.1 | 1e-1620+delta+5000 tau+1e-1515 < E/20 | holds | 3.7 | any | needs precision: compared as slacks |
| S2.marks | S2 | mark probability 1e6 q+q < 1e-1640 | holds | 4 | any | text from an earlier Part, put at A values |
| S2.k0 | A | component order k0 << thinning group 1e-1520 H | holds | 5.3e+05 | 20023 |  |
| V68.early | V6.8/P | 2(1e-12+6e-13) h < 1e-10 h | holds | 1.49 | any | text from an earlier Part, put at A values |
| V5.h0 | V5.1 | (h0^2+h0 B0 m)/N <= 1e-10+1e-12 < gamma | holds | 3 | any |  |
| V5.grid1 | V5.1 | 1e3 g(Q+L+1)+2 < B0^2/(2LQ) | holds | 443 | any |  |
| V5.grid2 | V5.1 | 1e4 g(K+Q+1) < E | holds | 1 | any |  |
| V5.B | V5.1 | B0 > gamma K | holds | 297 | any |  |
| V5.h1 | V5.1 | 1e12 B0 < h/100 | holds | 568 | any |  |
| V5.d0 | V5.1 | 40 B0/h < 1 | holds | 580 | any |  |
| V5.start | V5.1 | 1e30(E/B0^2+1/h) < xi | holds | 204 | any |  |
| V5.band | V5.1 | K E/B0 <= 1e-3 | holds | 0 | any |  |
| V5.f11 | V5.1 | 1e27 J/B0 < xi/10 | holds | 24 | any |  |
| V5.f12 | V5.1 | 1e100(1/B0+1/h) < nu | holds | 52 | any |  |
| V5.dens | V5.1 | 40/g + small < xi/10 | holds | 1.4 | any |  |
| V5.J | V5.1 | J > 300 J0, J0=1e100 | holds | 3.52 | any |  |
| V5.Jnu | V5.1 | 200 J0 nu < theta/100 | holds | 8.7 | any |  |
| V5.gap | V5.1 | (1+2/h)KE/B0+E/(B0 h)+(J+40)/h < c* | holds | 1 | any |  |
| V5.starts | V5.1 | 1e60 B0(1+log h) < h | holds | 519 | any |  |
| V5.tight | V5.1 | 1e10 B0^2/h < xi | holds | 4 | any | fixes h |
| V5.layer | V5.1 | 200 xi+200/w+theta^4 < theta^2/100 | holds | 4.7 | any |  |
| V5.omit | V5.1 | 1e3 sqrt(40 theta) < 1e-44 | holds | 1.2 | any |  |
| V5.tr | V5.1 | 4 delta_join < 1e-44 | holds | 1.4 | any |  |
| V5.Kpass | V5.1 | (M'+3)H'+2M'D/delta_join < K | holds | 0.699 | any |  |
| V5.passes | V5.1 | 4H'h/(2M')+100/delta_join < h/20 | holds | 3.1 | any |  |
| V5.supply | V5.1 | losses 1e11 eps*100 < 1e-29 (interval lemma) | holds | 2 | any |  |
| S2.T | S2, replaced by A6.1 | T/H < 1e-71000 | **fails** | -6.14e+04 | never | superseded; false at live values |
| S2.nH | S2, replaced by A6.1 | n/H-1 < 1e-30000 (seven-node start) | **fails** | -2.05e+04 | never | superseded; false at live values |
| S2.exc | S2/V5.4 | exceptional mobile edges 4e1520 tau + 10*1e-1518 < 1e-12 | holds | 7.4 | any | text from an earlier Part, put at A values |
