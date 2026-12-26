# Written before any run (26 Dec 2026)

1. Identity in `identity.py`: 0 failures (it is algebra).
2. Blind random greedy from v on k, alpha form: sticks at 75 to 85% of the nodes at every size, no k matters.
   Guided greedy (each child near the mirror place of its parent): 85 to 92%.
3. Switching (exchange two numbers, v fixed), 2 seconds: the cyclic hosts finish at 30 and 50 nodes nearly always,
   half at 80, none at 200. The line, alpha form: 90% at 30, half at 50, none from 100 on.
4. Which k: on the line k near the ends of its side is harder than k in the middle, for nodes with 1 edge near an
   end or 3 edges in the middle; no k is excluded at 30 to 50 nodes beyond the balance rule. On the cycle k is
   irrelevant.
5. A switch of Dumas's kind (two hanging 2-paths trade) does not exist in alpha form; one with three leaves does.

Second round, written before its runs (after seeing: line alpha 34/36, 5/30, 0/30 at 30, 50, 80 nodes, all misses at 1 or 2
missing lengths; cyclic with free sides 30/30 at 80 and 23/24 at 200).
6. "Balance first" (the search also pays for being off the balance rule): with the rule met exactly, ONE missing length is
   impossible, so the trap at 1 goes away. Expect about ten times faster: most of 50, some of 80.
7. Spare numbers on the line (s extra per side, all n-1 lengths still wanted): 5% spare makes 80 to 120 nodes easy.
8. k: no real dependence except the end numbers.
