# Fresh reader: "almost every tree is graceful" (31 Dec 2026)

[Brief](../briefs/2026-12-31_almost_all_fresh.md) · page read: [`almost_all_B_31dec.md`](almost_all_B_31dec.md) · own checks [`check_almost_all_fresh/`](check_almost_all_fresh/) ([output](check_almost_all_fresh/output.txt)) · status: not set here

## Verdict: **stands with slips**

I tried to refute the page and found no gap. Every step can be carried out as written, except for the five slips below. All five are wording or a missing "except"; none needs a new argument, and no constant changes. Theorem 2 follows from Theorem 1 by §7.

*Order of reading.* The page and its three base pages (Front, Base, Switches) first; §§1–4 of this report were written and committed before either referee's report was opened. One exception to "alone": I had seen the page's own `table_B.py` before I wrote my table check. My check was written from the statements T1–T7, but it is not blind to that file.

*What rests on others.* Ehard–Glock–Joos and Montgomery's lemma are used as quoted in Switches. I did not open either paper.

## 1. Slips, with the corrected words

| no. | place | what is wrong | corrected words |
|---|---|---|---|
| 1 | §4.3, core tests | "For all x ∈ X … and g ≠ g′". For x = g the test F_x(g) has the factor ι(\|g−•\|) twice, so the rule leaves out *every* term: the value is 0, not 1. The same for F_x(g, g′) with x = g or g′. Base §5 excludes it ("not equal to x"); here it was lost. | "… and g ≠ g′ numbers of S, **both different from x in F_x**." Nothing uses the lost cases: a node with a child in the piece is itself in the piece, so its number is not g; and F_y(g) in §4.6 is needed only for unused y. (K_x with x = g *is* used, for hooks at S, and is fine.) |
| 2 | §3.7, "What it costs" | "parents are moved past at most 40 cells" is false for step (0): thin numbers (cells 0–10) are moved to high cells 39–80. Also, for blocks up to about cell 125, R_k plus the residuals in transit could count t_k twice. | "For blocks up to cell 125, Φ_B/U is a sum of some of the residuals counted in t_k, plus at most O(ε+log n/U), so at most t_k+C(ε+log n/U) directly. Further in, everything from the table's part has passed B, parents in transit are within 40 cells, and Φ_B/U = ∓R_k+O(ε+log n/U)." The bound stated stays the same. |
| 3 | §6, "Values t" test | "for each (a, y, z) in these ranges with even sum". If a₁ = y, or a₁ = a, all terms are left out and the value is 0. | add "**and a₁ ≠ a, a₁ ≠ y**". The pairs test already leaves these triples out. |
| 4 | §8, below the law table | "The flux goes down like U/N, as Lemma 3 says." Lemma 3 also has the term log n/U, and it shows: at U = 27 the flux is 0.104 for N/U = 10,000 and still 0.058 for 50,000. | "goes down like U/N until it meets the term log n/U". |
| 5 | §5, header of Theorem 3 | (S1) is not restated, although it is used with P_F. | add "(S1): as in Switches, with P_F". |

## 2. Section by section

| section | verdict | what I did |
|---|---|---|
| 0.3 constants | stands | §3 below |
| 1 parts and counts | stands | recomputed; by program on four small trees |
| 2 table | stands (machine) | §4 below |
| 3.2, 3.3 | stands | (3.1) recomputed: at most 6·3^K/m ≤ 12ε. G at places and numbers, also at N/2. x\* gets total 2(s_I+s₁+s₂) = 2. G(x, x\*) ≠ 0 for low x < 50U, but there 1−φ = 0 |
| 3.4 fixed point | stands | see below |
| 3.5, 3.6 Lemma 3 | stands | see below |
| 3.7 repair | stands, slip 2 | see below |
| 3.8, (L3)–(L5) | stands | all rows of (L5) recomputed; pair by pair in both programs |
| 4.1, 4.2 | stands | S, "at most two edges to S", B ≥ J(ℓ) ≥ κ₀ |
| 4.3 tests | stands, slip 1 | every ideal value recomputed from (L1), (L2) |
| 4.4–4.7 | stands | see below |
| 4.8 spares, parity | stands | see below |
| 5 finish | stands, slip 5 | every row of the table opened in Switches |
| 6 conditions | stands, slip 3 | every range and coincidence, by hand and program |
| 7 random trees | stands | means, second moment, 4.7·10^(−15), Prüfer bound recomputed |

**3.4.** The only place where the map could jump is q₀. It is (m/2−Σ_{x≤0.49N}c)/Σ_{0.49N<x<0.51N}c, and the denominator is at least 0.2·0.02N·(1−o(1)) on 𝒞. So q₀, then H, φ, ΣE (near 1) and D are continuous in c. h₀ and m are fixed numbers. The bounds (i)–(iii) use only c ≤ 1 through (3.1), so C₁ can be chosen after them and ε₀ after C₁. In (iii) all places are above N−171U, so φ ≤ C·ε there; C is about 800, which only makes ε₀ small.

**3.6.** I redid the sign count: for offset d the d cell pairs give −1, 0 on triangle 0 and +1, 0 on triangle 1 (d odd, even), and T6 gives the odd offsets total 1 on both, so the sum is 0. Wanted: λS_L+(1−λ)S_H−2(X−21) = 4.5−h(X). The table itself has Σ(j−i)·(part 1) = 4.500000 and Σ(i−j)·(part 2) = 4.499996, so f₁ = 4.5 can also be read off directly.

**3.7.** Checked one by one: two partner blocks never share a number, so x = y cannot occur; |x+y−N| ≤ 35U gives |i−j| ≤ 35, so (3.3) applies also when both blocks lie at one end; the innermost block and its neighbour have a common interval of 66U numbers whose blocks are all partners in sense (1) or (2); the order (0), (i), (ii), (iii) never spoils what an earlier step repaired; Σb = 0 after (i). A pair gets each of (i), (ii) once and (iii) twice in each direction.

**4.4–4.7.** *"As in Base 6.x" opened:*

| used here | does it hold with hooks, u and v at 0 and N, no random start? |
|---|---|
| Base 6.1(b) | Yes. Base lists the exceptions as one node touching S. The new case, hook place and length of one hook, gives 4 values of the parent and P²/n². |
| Base 6.2 | Yes. It needs only W symmetric with row sums 2c·ι·F. Hooks are leaves, so they never change the law of an inner node. |
| Base 6.3, lengths g and M−g left out | Not needed here. In Base they come from fold pairs at the start. Here all factors are 1 at the start, and number y and length y are different elements. |
| Base 6.4, factor V | Yes, linear in the number of leaves at a node. V jumps by at most n^(c₁), inside P. |
| Base 6.4, whole test | Yes with 90 factors and V ≤ P: two changes cost (b), and the rule of §4.3 removes the terms (b) does not cover. |
| Base 6.5 | Yes. Exponent −2/5+1/2+γ = 1/5 at γ = 1/10. |
| Base 6.6, parity by the last piece | Not used; replaced by the last spare pair. |

No piece touches u or v: their inner neighbours are in S, hooks are not their neighbours, and their other leaves count as inner. So every g is in [N/4, 3N/4]. K₁ sees 1/β only through q_C, because ι(e) sits inside K^ℓ and K^e; that keeps the order of constants straight.

**4.8.** The open places need spares near them. V\* has the factor m/h\*, so a test value of constant size means a constant share of h\* ≥ n^(1−c₂/2) spares, against at most O(n^(1−c₂+c₁)) spoiled. After the last piece no factor of (S1)–(S4′) is a hook place, so 1/β is gone, and (4.1) holds with 90c₁ ≤ 90c₂/12000. The neighbour of the last pair is fixed by the tree, so the parity of q alone decides, as the page says.

**5.** (F-a), (F-b), (F-c) and the pattern ask of long lengths only what (S2′), (S3′) give. In Lemma 2 the long lengths enter after the other six constants are settled, and the display gives 6P_F²𝓠+12C·P_F⁶𝓠, as claimed.

**Property list and the front together** (item 5 of the brief). The stars have 13 neighbours and the pairs' nodes q have 2, so they are different nodes; their leaves are different; two of them are neighbours only in a tree of these nodes alone. The front takes at most 12.5εn+11 ≤ δn/16+11 leaves, spares o(n), and (1/3+δ)n are there. All five properties hold together because each holds with probability 1−o(1).

## 3. The constants as inequalities

One choice meets all, in this order: δ; ε ≤ min(δ/200, ε₀); η = ε³; κ₀(ε); K₁(κ₀); K₂ (a fixed list of exponents); c₂; c; c₁; n₀.

| needed at | inequality | met by |
|---|---|---|
| §1 | 12.5ε < δ; 1.5εn+o(n) < δn | ε ≤ δ/200 |
| §3.2, §6 | 21U ≤ 0.01N; 31U ≤ N/32; 231U < 0.48N | U ≤ εn/3, ε ≤ 5·10^(−5) |
| §3.6 | ηN/U ≤ 9η/ε small | η = ε³ |
| §3.7 | 0.65μ+Cε₀+(O(ε) of (3.3)) < μ | ε₀, absolute |
| §4.4 | n^(−1/2+γ)·P ≤ n^(−1/3) | K₂c₂ ≤ γ/8 = 0.0125 |
| §4.7 core | −γ+K₂c₂+2K₁c₂ ≤ −3γ/4 | (2K₁+2K₂)c₂ ≤ γ/4 |
| §4.7 follower | K₂c₂−3γ/4 < −γ/2 | K₂c₂ ≤ γ/8 |
| §4.8 | c₂/2−90c₁ > c₂/3; c₁ < c₂/2 | c₁ ≤ c₂/12000 |
| §6, (S1) | 10c < min(γ/2, c₂/3) | c ≤ c₂/60 |
| §6, counts | 90c₁ < c/2; n^(c₁)+12 ≤ P_F | c₁ = c/200 |
| §5 | 12c < κ = 1/4000; (1−c)/900 > 0.0011 | c ≤ 10^(−6) |

No constant depends on a later one.

## 4. By program

**The table: what the machine proves.** That one list of 12,453 whole numbers satisfies a finite list of linear equalities and inequalities (T1–T7): rows and places have the wanted totals up to a few millionths, every entry on the partner pairs is at least 0.00215, and neighbouring blocks have 19 partners in common. That these finitely many statements suffice for every U is argued by hand in §2, and I agree. The page does not claim more than this.

* The three checks ([`almost_law_check.py`](../../src/blurred/almost_law_check.py), [`lemma1.py`](../../tools/meet/referee/work_almost_A1/lemma1.py), [`table_B.py`](check_almost_all_B/table_B.py)) were run and pass; the page's whole `run.sh` gives its stored output again.
* [`table_fresh.py`](check_almost_all_fresh/table_fresh.py) (mine): T1–T7 hold. Repair cost seen 0.20μ, against 0.62μ allowed for on the page.

**The law with the chain repair**, [`law_fresh.cpp`](check_almost_all_fresh/law_fresh.cpp), written from §3 without opening `law.cpp`, for three N nobody used. After the repair (L1) and (L2) are added up again at **every** number and **every** length:

| K, N | N/U | error in (L1); (L2) | largest flux/U | least J×U / J_I×U, ends | the same from cell 90 on, with the middle |
|---|---|---|---|---|---|
| 4; 270,004 | 10,000 | 5·10^(−11); 3·10^(−14) | 0.104 | 0.00079 / 0.00109 | 0.00079 / 0.00109 |
| 5; 810,011 | 10,000 | 2·10^(−11); 4·10^(−14) | 0.094 | 0.00169 / 0.00171 | 0.00086 / 0.00156 |
| 4; 1,350,007 | 50,000 | 2·10^(−10); 3·10^(−14) | 0.058 | 0.00079 / 0.00109 | 0.00154 / 0.00138 |

All entries stay positive; the least number of common partner blocks is 19, also across the middle. At the ends the least entry depends on U only (0.0008 at U = 27, 0.0017 at 81; the page has 0.0020 at 243), as the error term log n/U says.

**Counts and §6**, [`finish_fresh.py`](check_almost_all_fresh/finish_fresh.py), for (U, N) = (3; 3,100), (3; 4,001), (9; 9,501), (9; 20,000): the front uses 42U−1 numbers and 37.5U−½ lengths. About 160,000 random draws per case from the rows of (S3′), half of them with u, u′ next to the front or among the longest and shortest lengths, all of (S2′) for long lengths, and about 30,000 switches per case for (S4′): everything new is free, has the right parity, is usable where it must be, and every edge is allowed by (L4). Coincidences are rare and fall as N grows. One small tree in each case, numbered from front to spares: |A| = |Y| = |𝔻| (1070, 1371, 3120, 6620), and exactly one parity of the last q makes the sum even. (There the nodes are placed at random without the law, so this tests the counting only.)

*Not done:* no run of the whole construction; the quoted theorems not checked; no search of the literature (the brief asks for none).

## 5. Comparison with the two referees (opened after §§1–4 were committed)

Reports: [A1](../../tools/meet/referee/almost_all_A1.md) (table and law), [A2](../../tools/meet/referee/almost_all_A2.md) (placing, finish, random trees).

* **All their repairs are built into the page**, and I agree with each: A1's second far law G and the row for N−6 (§§3.2, 3.3), the thin numbers done separately (step 0), "zero up to 10^(−5)" for the centre of the far law; A2's error for hooks without the factor P (§4.6), the rule for left-out terms and ordered pairs (§4.3), the parity test for the other spares (§4.3), t bounded on both sides, q in [N/16, N/8], and P⁶ (§§5, 6).
* **None of my five slips is in their reports.** Slip 1 comes from the page's own list of tests, slip 3 from its table form of §6, slip 2 from the repaired step (0); those were written after them. A1 measured the constant in Lemma 3 as large; slip 4 is the other half of that remark.
* **No disagreement.** A1's repair was least squares; the page's chain is now confirmed by two separate programs for six values of N. A2's program needed random samples for the shares in (S3′); mine tests the page's rows themselves.
* My verdict did not change after reading them.
