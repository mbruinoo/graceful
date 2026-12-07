<!-- Helper hand-back, saved verbatim by the coordinator. -->

the closure arithmetic, the stored blocks and the merge step all hold up under my own independent checks.

NOT independently confirmed: the infinite families H_2, H_5, H_8 for every T. I did not re-prove H_2 (topblock2 B2) or H_5 (referee AA), nor re-derive the H_8 hand proof. The recursion needs these at unbounded T, so Proved rests on those cited proofs. I tested the families only for T <= 120 (valid, correct leg count 2T+c, split at 2T+c-1). The CP-SAT/LP claims about L_e minima are not needed for existence and I did not check them.

CORRECTIONS (cosmetic only)
- Source lemma: T' >= 3L_p+p-1 gives t >= L_p-8/3, so t >= L_p-2, and the next class value below L_p is L_p-3, so the source is >= L_p. Correct. "Source < T'" is also correct.
- The m=3 e=-1 "(>= 10, hence >= 12)" and e=3 "(>= 20, hence >= 22)" lines are correct but loose lower bounds.
- The code never uses L1; it uses only the T = -e (mod 3) arithmetic, which the data and the merge satisfy. L4 is L2 plus that count.
- Process: CLAUDE.md requires two independent referees before a multi-agent result is Proved; this is one referee's verdict.

1. CLOSURE ARITHMETIC (my own program, not using tb5.source)
For m in {3,5}, e in {1,-1,3}, p = 2-e, every T' = -e (mod 3) from L_e to 300,000 is either stored or has exactly one s in {1,4,7} giving an integer T = -p (mod 3) with L_p <= T < T'. Zero failures. A closure over the real stored sets leaves no missing class value.
L values: m=3: L_1=17, L_-1=22, L_3=12. m=5: L_1=29, L_-1=34, L_3=24.
k coverage, with no k reached by two classes and no direct k also class-covered:
- m=3: class 3 gives k = 0 (mod 3), k >= 12. Class 1 gives k = 1 (mod 3), k >= 16. Class -1 gives k = 2 (mod 3), k >= 20. Direct k: 7, 8, 9, 10, 11, 13, 14, 17.
- m=5: class 3 gives k = 2 (mod 3), k >= 23. Class 1 gives k = 0 (mod 3), k >= 27. Class -1 gives k = 1 (mod 3), k >= 31. Direct k: 11-22, 24, 25, 28.
Every k from 2m+1 up to about 299,997 is covered. The only uncovered values near the end (m=3: 299999; m=5: 299998 and 300000) are an artifact of my T <= 300,000 cap.

2. SOURCE LEMMA
The threshold 3L_p+p-1 is right: for every target from it upward (3,000 values per case) the source is >= L_p. The claim that the stored range covers [L_e, 3L_p+p-2] is true in all six (m, e) cases, and in each the stored maximum equals exactly 3L_p+p-2 (m=3: 50, 37, 63 for e = 1, -1, 3; m=5: 86, 73, 99). The first non-stored class value follows immediately after. The strong induction closes.

3. BLOCKS
My own definition checker and split test verified all 119 stored blocks (44 for m=3, 75 for m=5): valid, correct leg count (k equals the key for direct blocks; k = T+(e-m)/2 for class blocks), a split at T, and top label 2T+e. 0 bad.
tb5.build rebuilt every k from 7 to 3000 for m=3 (2,994 values) and from 11 to 3000 for m=5 (2,990 values). All were valid under my checker with the correct leg count.

4. MERGE
I wrote my own merge from the L2 statement (shift B's labels above T by S-T, and H's labels above S by top_B-T). I ran 4,000 random merges at m=3 and m=5, with s in {1,4,7}, sources both stored and recursively rebuilt, T up to about 700. Every result was valid and identical to tb5.merge. Each had split T' = 3T+s+e, top label 2T'+(2-e) and leg count T'+((2-e)-m)/2. 0 failures. The excess algebra re-derives: top' = 6T+e+2c and T' = 3T+s+e give excess 2-e. The code relies exactly on the lemma's hypotheses: B has a split at T with top 2T+e, and H sits at offset T with 2T+c legs and split 2T+s. That H hypothesis is machine-verified only for T <= 120, and by the cited proofs beyond.

WHAT I RAN
Programs are ref.py and ref2.py in /home/user/graceful/src/attack2/referee_topblock5_XX2/. ref2.py imports ref.py, so running it repeats part 1. I set sys.dont_write_bytecode and deleted every __pycache__.
