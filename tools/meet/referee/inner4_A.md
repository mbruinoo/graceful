# Referee A on INNER4.md: Conjecture H for n ≥ 14,000

*The verdict on reader B's final text is [at the end](#the-final-text-inner_25decmd-follow-up-25-dec-2026): it holds, with small repairs.*

**Verdict (25 Dec 2026): stands with repairs.** The claim of [INNER4.md](../../../src/catpos/INNER4.md) survived every attack, and I rebuilt its three computed parts with other programs: the layouts, the finite lemmas and the size certificate. **Four places in the printed argument are wrong or incomplete.** Each has a repair, given below, and none changes the number 14,000. The status stays **Conjecture** until reader B has written the clean text with these repairs and passed it.

Neither condition that ends the attempt was met: no pair (word, node, place) with n ≥ 14,000 was missed, and every leaf of my size certificate is valid in exact arithmetic.

## 1. Lines to fix

| # | Line | What is wrong | Repair |
|---|---|---|---|
| 1 | §3, (P2) | **False as printed.** (a) M = 1^k 0 with its end decided by c, and a further bare step inside Y: M still allows one parity of β only. (b) Last long piece 1^k 0 0, then Y = 1^j 0, endings (d), (p). (c) In L4 (near case) and L6 with D ∈ {0,1}: 1^k, then 0 0 1^m, then 1^j 0 | State (P2) for the bare inner step **nearest to B**. Exception: the right side reads 1…1 0 0 1…1 0. See §2 below for the new last paragraph |
| 2 | §4, Lemma 3, "for all t ≥ 13 at once" | [`lemma3.cpp`](../../../src/catpos/inner4/lemma3.cpp) in mode `inf` runs t = 13 only. κ can fall for larger t: for 001011111, v the fifth step (spine node), right side all leafed up to a last 0, κ is 12 at t = 13 and there is none at t = 14 | Lemma 3 is used for t < 900 only. Run each t: **14 to 899 all close** (the writer's program with c ≤ 13). Say "for each t = 13, …, 899" |
| 3 | §6, one side short, t ≥ 28 | The two failing inequalities (l = R and l = O) are added as if Y were one piece. The cut between M and Y, and possibly B, differs with l | Take Y\* = the word after the **later** of the two cuts; it lies in both. Then \|Y\*\| ≤ 2μ + 2 + a + 36, a = nodes before v's step. This gives **n ≥ 13,969** in place of 13,965; with \|M\| ≤ 3(t − 7) + 1 (true, as c ≥ 7) it gives 13,866 |
| 4 | §5, leaves | Bounds from floating-point dual solutions. R has no upper bound for t ≥ 4,000, so a reduced cost of −10⁻¹⁴ is not harmless in principle | Use a certificate with exact multipliers; mine closes (§3 below) |
| 5 | §2 table, rows L2, L4, L6, L7 | D is written with x_q, b_q, m₂_q. These nodes are on the **other** side, that of M₂'s last step (q̄) | Write q̄. The programs have it right |
| 6 | §5, "tight spot", §9, §10 item 2 | to be brought in line with 2 to 4 | |

Small: `lemma3.cpp` does not test μ + 1 ≤ m_q − 2 for M of 17 or 18 nodes. Harmless: Lemma 3 also closes with at least 7 nodes of M on each side (t = 0 to 62, second program).

## 2. Parity (§3 of the text)

[`parity.py`](inner4_A/parity.py) evaluates the parity rule from its definition for the pieces on one side of B. Bare steps stand at the first two, last two and one middle position, with both parities of every length and of every size at a joint: 408,160 cases.

* **(P1) holds** in all of them.
* **(P2) as printed fails** in 50 patterns. With "nearest to B" 11 remain, all of the forms (b) and (c).

**The last paragraph, repaired.** B not free, both its ends leafed.
* *No bare inner step outside B.* Theorem U₂.
* *Layouts other than I, a bare inner step left of B.* The left gives both parities of α for every c. (P1) on the right gives one β, and B has a combination.
* *Layouts other than I, bare inner steps only right of B.* Fix the nearest one. For at most one of the two good c it is the last step of M; for the other both parities of β are allowed. In the exception 1…1 0 0 1…1 0 the bare inner steps are v at most and two neighbours on opposite sides: Theorem U₂.
* *Layout I.* The same with the sides exchanged. There the right side is Y alone and the left never shows the exception.

The other steps of §3 hold: two good c among four; the choice among z, z + 2, z + 4; "at most one missing" for B free.

## 3. Sizes (§5 and §6)

[`cert.py`](inner4_A/cert.py) shares no code with `sizes.py`. The conditions were derived again from the joining rule. A leaf counts **only** if rational multipliers ≥ 0 combine the hypotheses and the failed conditions into "a sum of terms ≤ 0 with a negative constant"; this is checked with exact fractions.

| t from | to | programs | leaves, all exact | | t from | to | programs | leaves, all exact |
|---|---|---|---|---|---|---|---|---|
| 880 | 1,000 | 234 | 189 | | 2,500 | 2,800 | 15,225 | 13,309 |
| 1,000 | 1,500 | 927 | 785 | | 2,800 | 3,100 | 61,631 | 52,811 |
| 1,500 | 2,000 | 8,884 | 7,713 | | 3,100 | 3,400 | 51,757 | 43,895 |
| 2,000 | 2,200 | 16,517 | 14,376 | | 3,400 | 3,700 | 53,533 | 40,031 |
| 2,200 | 2,500 | 15,651 | 13,633 | | 3,700 | 4,000 | 49,378 | 37,648 |
| 4,000 | no end | 45,689 | 35,063 | | | | | |

All closed at n ≥ 14,000. The writer's re-bounding is sound except for item 4; his two forms "fails" and "holds", one run serving all larger t, are right.

* *Are the conditions enough?* [`cond_test.py`](inner4_A/cond_test.py): 1.6 million cases with concrete sizes where the conditions hold, both parities asked at every free end: all joints solvable.
* *Are the joints right?* [`stack.py`](inner4_A/stack.py): eleven layouts, 1.5 million random stacks, about 7,600 real labellings, 0 disagreements with the definition.
* [`sizes_small.py`](inner4_A/sizes_small.py): the count of §6.

## 4. The finite lemmas

| Lemma | Result with a second program |
|---|---|
| 1, uses A, B, D, E, F | **closed** at 14, 14, 14, 18, 17 letters, with B **limited to the box** of the table in §5 ([`lemma1A.cpp`](inner4_A/lemma1A.cpp)) |
| 2, each t = 0 to 27 | **closed** at 14 letters, B ≤ 26 nodes ([`lem2_A.cpp`](inner4_A/lem2_A.cpp)) |
| 2, t ≥ 28 | **closed** at 18 letters, B limited to 11 / 18 steps and 15 / 21 nodes |
| 3, t = 0 to 12 | **closed** within 9 letters, B limited to 34 nodes ([`lem3_A.cpp`](inner4_A/lem3_A.cpp)) |
| 3, layout I alone | **closed** for each t = 13 to 60 with the second program; t = 61 to 899 with the writer's program only |

These programs use the tables of the earlier referee ([`base.h`](inner3_A/base.h)), not `pieces.h`. A helper session wrote those for Lemmas 2 and 3; I reran them, except Lemma 2 for t ≤ 27, whose output I read. One idea in Lemma 2 (use only the places that every possible X offers) is taken from the text.

## 5. Following the text on hard words

[`follow_route.cpp`](inner4_A/follow_route.cpp) allows only what the proof promises: a window of Lemma 1 for its use, c = 7 to 10, the printed end values. t ≥ 28.

| Words | nodes | pairs | left |
|---|---|---|---|
| stretches rich in one side, all leafed, mixed ([`hard.py`](inner4_A/hard.py)) | 14,015 to 39,760 | 700 | 0 |
| the same, t ≤ 899 | 14,004 to 15,998 | 300 | 0 |
| nearly all leafed, bare steps on the critical cuts ([`hardpar.py`](inner4_A/hardpar.py)) | 14,051 to 39,949 | 400 | 0 |
| the same, t ≤ 899 | 14,001 to 15,999 | 500 | 0 |
| the earlier referee's worst curves, t = 3,200, 3,600, 8,000 | 14,050 to 45,045 | 168 | 0 |
| stretches | 303 to 2,997 | 1,683 (1,317 more not run: time) | 0 |
| nearly all leafed | 399 to 2,997 | 3,000 | 1 |

The one left has 437 nodes and t = 56, far below the claim; other windows reach it (R2). Lemmas 2 and 3 were also tested on 1.25 million sampled pairs at 143 to 700 nodes, 0 left ([`lem3_direct.cpp`](inner4_A/lem3_direct.cpp), run by the helper).

## 6. Own lead: a smaller number

**12,500 nodes are enough**, by the same argument with the repairs of §1. `cert.py` closes for t from 800 to 4,000 at n ≥ 12,500 (18 ranges, all leaves exact); the run for t ≥ 4,000 uses no condition on n. For t < 800 the repaired count of §6 asks for n ≥ 12,445. This has one program for the sizes, so it is a remark for the writer, not a second result.

At n ≥ 11,000 my run for t = 700 to 900 had not finished after two minutes and I stopped it: open, not a failure. Below that, §6 is the limit: it needs about 15.2 t nodes, so each hundred nodes saved in t saves 1,500 in n. Reading the short side more sharply there would help more than a finer certificate.

## 7. What was not checked

* A′-26, Statement N, Theorem U₂: taken as Proved.
* `base.h` was not audited again. A slip there would touch both referees' lemmas, not the writer's.
* Lemma 3 for t = 61 to 899 has one program.
* No labelling with thousands of nodes was built; at those sizes the joints, sizes and parity were checked.
* The hard families are samples.
* The writer's `sizes.py` was read, not rerun.

**Tables.** None kept; nothing is in the scratch store.

**Slips of my own, corrected.** `cond_test.py` first confused place and depth of the ends of B in I, L0 and L6 and showed false failures. An early `cert.py` ran out of time between 2,200 and 2,500.

## Words

| Handle | Plain meaning | Example |
|---|---|---|
| letters 1, 0; 1^k | a spine node with a leaf, a bare one; k leafed ones in a row | 1^3 0: four spine nodes, three leaves |
| X, B, M, Y, layouts, α, β, c, μ, κ | as in INNER4.md | |
| box | the largest B the size part allows for a layout (steps on each side of v's step, nodes on each side) | L1: 13 / 13 steps, 15 / 23 nodes |
| good c | a place c of v in B for which the cut decided by t falls on the wanted side | |
| leaf (of the certificate) | a list of conditions that cannot all fail together | |
| exact multipliers | fractions ≥ 0 that turn such a list into a visible contradiction | |

## Commands

```sh
cd tools/meet/referee/inner4_A; pip install numpy scipy highspy python-flint
python3 parity.py; python3 parity.py near                         # §2
for r in "880 1000" "1000 1500" "1500 2000" "2000 2200" "2200 2500" "2500 2800" "2800 3100" "3100 3400" "3400 3700" "3700 4000" "4000 0"; do P=4 python3 cert.py $r 14000 40; done
# n >= 12,500: the same loop with 12500 in place of 14000 and t split at 800 850 900 1100 1300 ... 3700 3850 4000
python3 stack.py 1 30000; python3 stack.py 2 200000 6; python3 cond_test.py 1 40; python3 sizes_small.py
for p in lemma1A lem2_A lem3_A lem3_period lem3_direct lem3_slip follow_route; do g++ -O2 -march=native -fopenmp -o /tmp/$p $p.cpp; done
for u in D A B E F; do /tmp/lemma1A $u 6 18 3000; done
/tmp/lem2_A 0 27 20 3000; BIG=1 SL=11 SR=18 BR=15 BO=21 /tmp/lem2_A 28 28 24 3000
/tmp/lem3_A 0 12 3 14 200; UMAX=-1 /tmp/lem3_A 13 60 3 14 200; /tmp/lem3_slip
sed 's/CX=inf?13:max(10,T1)/CX=13/' ../../../../src/catpos/inner4/lemma3.cpp > /tmp/l3.cpp; g++ -O2 -march=native -fopenmp -I../../../../src/catpos/inner4 -o /tmp/l3 /tmp/l3.cpp; /tmp/l3 14 899 12 30   # item 2
python3 hard.py 14000 40000 700 11 | /tmp/follow_route 60; python3 hardpar.py 14000 40000 400 5 | /tmp/follow_route 60; TMAX=899 python3 hard.py 14000 16000 300 21 | /tmp/follow_route 60
```

---

# The final text, `inner_25dec.md` (follow-up, 25 Dec 2026)

**Verdict: holds with these repairs.** I attacked what reader B wrote new in [`inner_25dec.md`](../../../notes/proofs/inner_25dec.md): the Stacking Lemma, the parity section, Lemma 3 by hand for t ≥ 49, the count for a short side, the coverage, and the verifier. **No line of the mathematics is false, and every (t, n) with n ≥ 14,000 is covered.** The repairs concern one missing test in the verifier, which no certificate uses, and the wording of two rows of §8.

## Repairs

| # | Place | What | Repair |
|---|---|---|---|
| 1 | `verify.py`, `hypothesis`, row type `x` | It does not test that the two cuts lie on the **same side of v**. "Sizes" says nothing about two cuts on different sides, but the program accepts such a row (example: `G1` against `H1`). A hole in the verifier, **not in the proof**: with the test added ([`strict.py`](inner4_A/strict.py)) all eleven certificates pass | Add `assert a[0]==b[0]!='v'` |
| 2 | §8, row Lemma 2, t ≤ 27 | The text asks M_l ≥ μ(M) + 3. My run "B up to 26 nodes" did not ask it. | Cite the run with `MINS=7`: closed for t = 0 to 27, B up to **29** nodes |
| 3 | §8, row Lemma 3 | The same. With `MINS=7`, t = 0 to 13 close with U allowed to 13, and t = 14 to 48 with I alone, all within 10 letters. For t = 13 with I alone and `MINS=7` the run had not closed at 10 letters when I stopped it; this agrees with reader B's item 8 | Cite these runs in place of "t = 13 to 48 with I alone" |

Optional: `verify.py` tests that the regions cover everything inside one range of t. That the eleven ranges join up (880, 1,000, …, 4,000, no end) is seen only in the list in `certs.sh`. I read the list; it has no gap.

## Point by point

1. **Stacking Lemma: right.** Rederived: the sum of the cut edge is N_i − 1. For the eleven layouts, [`levels.py`](inner4_A/levels.py) derives the joints from the printed order and levels alone; **11 of 11** agree with the joints I had tested from the definition of an α-labelling (`stack.py`).
2. **Parity: right.** The table of pieces that are not free, corrected facts included, against the rule from its definition ([`partable.py`](inner4_A/partable.py); 18 to 21 steps, at most 5 bare): 2,229,280 demands, 0 wrong. (P1), (P2) with the exception, Lemma P and the last paragraph read line by line. The rule for z does not look at c, so choosing z first is allowed in L2, W and R2.
3. **Lemma 3 by hand: right.** Both inequalities rederived; together they cover every whole number P from t ≥ 48⅓ on, so 49 is right and there is no gap to the programs at t ≤ 48.
4. **Short side: right.** 13,866 rederived at t = 899 (\|M\| = 2,677, μ = 693, L = 4,865).
5. **Coverage: right.** t < 900 by the count for all n ≥ 13,866; t ≥ 880 by Claim S with no upper end; the two overlap from 880 to 899. Both pieces short of 0.95 t cannot happen, since R ≥ 2t + 1.
6. **The verifier: sound apart from repair 1.** It uses its own conditions, exact fractions, and asks a branch for every condition that can fail. Its conditions agree with those I derived for `cert.py`. I rebuilt all eleven certificates and ran it, with and without the extra test: accepted. A second suspicion came to nothing: a cut that keeps ⌊κt⌋ nodes might not exist. It exists in every region where a certificate uses it.
7. **Two programs for each computed fact: yes**, after repairs 2 and 3. No program of `check_inner` includes a file of `inner4/` or of mine, except `gen.py`, which is not trusted. For Lemma 1 the text asks at least one step of B on each side of v's step; my first run did not. With `MING=1` it closes at the same numbers of letters.
8. **Three small gaps, nine unclear places:** the text has no separate list of them, so I could not go through them one by one. I read all hand parts as they now stand and found no gap.

## Not checked

* A′-26, Statement N and Theorem U₂ are taken as **Proved**. The base of N has one program.
* I did not audit reader B's `lemma1.cpp`, `lemma2.cpp`, `lemma3.cpp` line by line, nor the tables (`base.h`) under my own.
* The certificates were found by one search, mine. Two checkers with separately derived conditions accept them.
* The remark on 12,500 nodes (§11): I did not run reader B's verifier there. My own program had closed those ranges.

```sh
cd tools/meet/referee/inner4_A; pip install gmpy2
python3 levels.py; python3 partable.py
mkdir -p /tmp/crt; (cd ../../../../notes/proofs/check_inner; sh certs.sh /tmp/crt; python3 verify.py /tmp/crt/*.gz); python3 strict.py /tmp/crt/*.gz
g++ -O2 -march=native -fopenmp -o /tmp/lemma1B lemma1A.cpp; for u in D A B F E; do MING=1 /tmp/lemma1B $u 6 18 3000; done
MINS=7 /tmp/lem2_A 0 27 22 3000; MINS=7 UMAX=13 /tmp/lem3_A 0 13 3 14 400; MINS=7 UMAX=-1 /tmp/lem3_A 14 48 3 14 400
```
