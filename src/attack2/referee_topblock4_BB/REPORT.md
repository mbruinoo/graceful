<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT (topblock4, claims m=1 for all k>=3, m=2 for all k>=5, lemmas L1-L5)

RESULT: No gap found. Every claim I could test held, and I found no flaw in L1-L5 or in either theorem. I did not re-prove two inputs the report relies on: the offset-0 cap tables of src/rules/len2 (see item 3) and the stored CP-SAT blocks (checked individually, finite). Three small points are listed under "Minor discrepancies".

Code is in /home/user/graceful/src/attack2/referee_topblock4_BB/ (tb.py, fam.py, gen.py, rec.py, even.py, t_*.py). I wrote my own checker from the topblock2 definition: legs (u,v), numbers u and |u-v|, labels and numbers both equal to [m+1, m+2k], and 0<|u-v|<u. I read the helper's JSON files only as data and imported none of its code. I ran everything with `python3 -B`, so there are no __pycache__ files or binaries. I edited no other file and wrote no REPORT.md.

Stored data: I checked all 69 stored blocks in bases_unified.json and bases_even.json against the definition. Every class block also has its claimed split T and excess e, and T = -e (mod 3). I found 0 failures.

1. L2 (merge), implemented from its statement only
- I took valid blocks B and H with splits T and S and built lift(B above T by S-T) plus lift(H above S by t_B).
- B came from three sources: brute-force enumeration (gen.py) at offsets 0 to 3 with k<=7, the stored blocks, and all splits of each.
- H came from brute-force blocks at offsets 1 to 3, plus H_2, H_5 and H_8 at T=1..24, with all of their splits. The case S = top of H (hole insertion) was included.
- All 3438 merges were valid blocks with k_B+j legs. Each had split S+t_B and excess 2(j-S)-e exactly as claimed.
- Negative controls:
  - T not a split of B: 45,082 merges, 0 valid results.
  - S not a split of H: 28,616 merges, 0 valid results.
  - I first got false "valid" results from cases with T = top of B, where t_B = 0 and H is simply stacked on top. That is legitimate stacking and not a failure of the lemma, so I excluded it from the control.
- By hand: a difference leg with high outer has high inner and low x, because x<u. So x<u survives the shift. Both label sets tile.

2. H_8, implemented from the REPORT text only
- For every T = 1..300 the block is valid and has 2T+8 legs and split 2T+7. I also checked T up to 1000 and the sample T = 1500, 2000, 2999. 0 failures.
- It is valid even for T=1..6, so the text formula alone covers small T and nothing is underspecified there.
- H_2 (ladder) and H_5 (cap_5 with the high part moved down by T) also pass for T=1..300 and the large sample.
- I also re-did the hand proof of H_8 for T>=7. Degrees, the two backbone sum progressions plus the 8 end sums tiling [3T+11, 5T+16], the difference leg (T+2, 2T+3) with x=T+1, and the low/high pattern of every equation all check out.

3. Rebuilding blocks with my own recursion
- m=1: my own recursion T -> 3T+s+e gives a valid block for every k=3..6000. Each class block has its claimed split, and at every step exactly one s is available. 0 failures.
- m=2: the rule is described well enough, and I rebuilt k=5..6000 with 0 failures and every C(n) block has split n.
  - I used the caps of src/rules/len2 transcribed from its REPORT.txt text, not from rule.py. My cap_c(n) is standalone valid for c=2,3,5,6 at all n<=400, and for c=8,9 at all n<=400 except n=1,2,4,5, which the rule never uses. These are the same results the helper reported.
  - The "for all n" statement for the caps rests on the len2 n-free argument (README line 1185 cites that rule). I did not re-prove it. My evidence is the finite check to n=400.
- The m=2 recursion in unified.py (the first rule) is indeed incomplete for m=2, as the report says. My coverage run shows missing T at e=2 (T=37, 40, 43) and for all of e=4 beyond the base. The m=2 theorem needs only even.py plus the caps, and that combination is complete.

4. L4 arithmetic
- The three values (T-s-e')/3 for s=1,4,7 are consecutive integers, so exactly one is in the required residue class mod 3. The images cover s-2e (mod 9).
- For m odd, each k falls in exactly one class of {1,-1,3}. For m even, each k falls in exactly one class of {0,2,-2}.
- I found no T with no predecessor and no T with two valid s. In the m=1 classes, every T >= L_e up to 3,000,000 is derivable.
- Class starts and induction margins for m=1:

| e | L_e | stored | range [L_e, 3·L_partner+12] |
|---|---|---|---|
| 1 | 8 | T = 8..23 | [8, 36] |
| -1 | 10 | T = 10 | [10, 21] |
| 3 | 3 | T = 3..27 | [3, 42] |

- Every class T in each range has a block, by storage or by one recursion step. This closes the strong induction.
- The "+12" margin is sufficient: Tp >= (T-7-e')/3 >= L_partner once T >= 3L_partner+10.

5. L1 and L5, read line by line
- L1: correct. A sum leg with high inner has exactly one high outer role. A difference leg with high outer has high inner and low x. Counting gives h_I=2h_O, so the labels above T number 3h_O. I found no violations over all splits of all stored blocks.
- L5: correct. The argument is compressed in the report. Here is the missing step. A top label cannot be a summand, so it cannot be an outer, because every outer also occurs as some x. So all new top labels are inner, all equations are gap+gap=top, and all new legs are sum legs. Equating the sums of both sides gives c=1-2e.
- L5 checks:
  - The 3-cycle is valid on 64 blocks at e=-1 (m=1), and the loop is valid on 95 blocks at e=0 (m=2).
  - In both cases the only split left is the trivial top split. So the loop case also destroys the split, which the report said it had not checked.
  - I found no 1 to 5 leg cap at e=1 in a permutation search for T=8..57.

Minor discrepancies (none affect the theorems)
- The report says "18 stored blocks" for m=1. The files hold 19: 6 for E_1, 1 for E_-1, 9 for E_3, plus 3 direct blocks for k=3, 5, 6.
- L5's argument is only asserted in the report, not shown.
- Both theorems depend on the reviewed-status of the len2 caps (cap_5 for H_5 at m=1, and caps 2,3,5,6,8,9 for m=2). Neither is a hole in the topblock4 argument itself.
