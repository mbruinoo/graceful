<!-- Helper hand-back, saved verbatim by the coordinator. -->

REFEREE REPORT: top blocks of legs of length 3 (src/attack2/explore/top3/REPORT.md)

Verdicts
- N3 (lower bound k >= 2m+1, and the exact form at k = 2m+1): No gap found. The proof is correct and the enumeration agrees with it. One caveat: I confirmed the count at k = 2m+1 only for m = 1..3, not m = 4.
- F2 (explicit block with k = 2m+2): No gap found.
- HI (hole insertion and the split bound 2k <= 3(T-m)): No gap found. The wording of the split-bound proof is loose (see corrections).

Programs are in /home/user/graceful/src/attack2/referee_top3_ZZ2/. They are common.py, enum.cpp, enumzz.cpp, check1.py, check2.py, f2.py, splits.py and insert.py. All Python sets sys.dont_write_bytecode, and no __pycache__ exists. The enumerator output files are in the scratchpad at /tmp/claude-0/zz/.

Conventions I used
- The enumerator is my own DFS. The largest unused length must be the x1 of a new leg, and each leg is checked from the definition. It counts unordered sets of legs.
- A split T means: for every nontrivial equation along an edge (bigger = smaller + L), the number of summands above T equals the number of results above T. The equation x1 = 0 + L1 is always balanced, because L1 = x1, so counting it or not makes no difference. I ran every split test both ways and the results never differed.

N3: details
- Counts with no block: none for m = 1, k = 1..2; m = 2, k = 1..4; m = 3, k = 1..6; m = 4, k = 1..8.
- Counts at k = 2m+1, by enumeration: 4, 36, 784 for m = 1, 2, 3. These equal (#CP(m,0))^2, where I computed #CP by brute force as 2, 6, 28 (and 244 for m = 4).
- Form check on all 4 + 36 + 784 blocks: no failures.
  - Every leg is a zigzag (x2 < x3 < x1).
  - Second labels are [m+1, 3m+1], third labels are [3m+2, 5m+2], first labels are [5m+3, 7m+3].
  - {L3} is the bottom band and {L2} is the middle band.
  - Extracting sigma(i) = c - 2m - i and tau(i) = a - 4m - 1 - i from each block gives two CP(m,0) solutions.
  - The map (sigma, tau) -> block is a bijection onto the enumerated set for m = 1..3.
- Converse: all (#CP)^2 pairs built by the stated formula were checked from the definition. All are valid blocks. That is 4, 36, 784 and 59536 pairs for m = 1..4, with 0 invalid.
- m = 4, k = 9: my full DFS did not finish (about 45 minutes), so I did not enumerate all blocks there. The "59536" for m = 4 is therefore supported only by the converse (59536 distinct valid blocks) plus the proof, not by an independent exhaustive count.
- Other counts at k = 2m+2: 14 (m=1), 481 (m=2), 47353 (m=3). I also counted 167 at m=1, k=5; 3252 at m=1, k=6; 15355 at m=2, k=7. None of these are in the report.
- The m = 5, k = 10 run did not finish, so I did not independently reproduce that case.

Per-leg inequality (step 2)
- I checked 515,278 legs from every enumerated block with m = 1..3 and k up to 2m+2. That covers the blocks above except the empty cases.
- Leg types in those blocks: du 455095, dd 52473, ud 7475, uu 235.
- On every leg D = x2 + x3 - L2 - L3 equals the per-type formula (uu: x1+x2; ud: x1+2x3-x2; du: 3x2-x1; dd: x2+2x3-x1).
- On every leg D >= 3*min - max, and D >= the per-type lower bound. Sum D = 0 holds in every block.
- Random triples with only L1 > L2 > L3 > 0: 225,935 valid triples, 0 failures.
- All triples with x1 < 40 and x2, x3 < 80 satisfying only L2 > L3 > 0: 116,756 triples, 0 failures.
- So the per-leg inequality is general. It needs only L2 > L3 > 0, not block structure. I also checked the tightness remarks by hand. At k = 2m+1 the up-up, up-down and down-down types cannot be tight, so every leg is a zigzag. The step "{L3} = B because sum B = k^2 is the minimum possible sum" is correct.

F2: details
- Built from the written table and checked from the definition for m = 1..1000. 0 failures.
- For m = 1..300 I checked each set identity as a set:
  - second labels = [m+1, 3m+2];
  - third labels, for P1, P2, P1 union P2, and all;
  - first labels, for P1, P2 and all;
  - the three label sets partition [m+1, 7m+6];
  - L3 sets, per piece;
  - L2 sets for P1, P2 and the S legs;
  - the union of all lengths is [m+1, 7m+6];
  - both order inequalities, L2 = L3 + 1 on the S legs, and b < c < a.
- All hold. My first run showed 2 spurious failures, which were my own off-by-one mistakes in the expected ranges. After correcting them there are 0 failures, and the report's statements are correct as written.

HI: details
- Splits found in the full enumerations (T below the top value m+3k):
  - m=1, k=6 has splits at T = 5 (9 blocks), 6 (36) and 7 (7).
  - No other full-enumeration block has a split below the top, and the top split T = m+3k is always present.
- The bound 2k <= 3(T-m) held for every split of every enumerated block, and for every split block I found by the constrained search. It is tight at m=1, k=6, T=5 and at m=1, k=9, T=7.
- I ran a split-constrained search for m = 1 (k = 7..9) and m = 2 (k = 8, 9); some (k, T) cases timed out and I discarded those files.
- Hole insertion, checked from the definition: 24,882 (block, inserted block) pairs, 0 failures.
  - 24,582 pairs used a nontrivial split T below the top, from 8,194 (block, T) candidates. The other 300 used the top split.
  - The inserted blocks at offset T were F2(T) and random F1-type blocks from random CP(T,0) pairs, with 2T+2 and 2T+1 legs.
  - The merged block had k + j legs and was valid in every case.
- The report's reduction windows are arithmetically right: k_s + 2T = 9m+14 for perfect ladders at h = m+2, and 16m+7 for plain stacking. Both are conditional, as the report says.
- Perfect ladders (zigzag):
  - Confirmed: m=1, h=3 has 262 zigzag blocks. m=2, h=2 and h=3 have none. m=3, h=3 has none.
  - Not reproduced (timeouts): m=1 h=4..6, m=2 h=4..7, m=3 h=4..6, and m=3 h=3 or 4 only partly. I take these as unchecked.
  - The report's table counts zigzag ladders only, but the text does not say so. Non-zigzag perfect ladders exist at m=1, h=2 (k=6, T=5, 9 blocks) and at m=2, h=3 (k=9, T=8, 1346 blocks). The report's "least sum 20 at m=1 (k=6, T=7)" is correct for zigzag blocks. The same blocks at T=5 have k+2T = 16 but are not zigzag.

Corrections (wording only)
1. Split-bound proof: "at most twice as the second label of its leg" is incomplete. A value can also be a summand once as an x1 label (smaller in edge 1) or once as an x3 label. The bound of 3 summand-uses per value is still correct (at most 2 as a label, at most 1 as a length), so the result stands.
2. The summand counts need to say that the 0 in x1 = 0 + L1 is excluded or harmless. Counting it does not change the splits.
3. The perfect-ladder Observation should say "zigzag". Non-zigzag ladders exist at m=1, h=2 and m=2, h=3, as shown above.
4. The N3 count for m = 4 (59536) is not backed by a full enumeration in my run; see N3 details.

What I ran
- Full enumeration with counts: m = 1..3, k up to 2m+2 (plus a few above); m = 4, k = 1..8.
- Form and bijection checks: m = 1..3, full; m = 4, converse only.
- Per-leg inequality: 515,278 legs, plus 225,935 random and 116,756 exhaustive triples.
- F2: definition for m = 1..1000, set identities for m = 1..300.
- Splits and insertion: as above.
