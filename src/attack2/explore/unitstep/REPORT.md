<!-- Helper hand-back, saved verbatim by the coordinator. -->

Unit step T → T+leaf: never needs a jump for n ≤ 14. What fails at 12 vertices is building from a single edge

**Main findings**

1. **The unit step needs no jumps.** *Observation* (all trees on n ≤ 14 vertices). Take any tree T on n−1 vertices and any tree S made by adding one leaf to T. Some placement of S always has a removable leaf whose removal has shape T. This holds for 286, 719, 1842, 4766 and 12486 pairs at n = 10, 11, 12, 13, 14. So the jump search of task item 3 never ran: there were no failing pairs.
2. **Every tree S on n ≤ 14 vertices has a placement with a removable leaf.** *Observation*. The list of smallest trees with no such placement is empty up to 14.
3. **What first fails at 12 vertices is building the tree from a single edge.** A placement can be built that way exactly when its core is one bracket (Core theorem, JUMP.md §2). Trees with no such placement: 0 up to n = 11, then 4 of 551 at n = 12, 11 of 1301 at n = 13, 37 of 3159 at n = 14 (*Observation*, n ≤ 14). This matches the repo's remark that building by leaf insertion alone first fails at 12 vertices.
   - The unit step still succeeds into these trees. It just has to start from a placement of T that cannot itself be built from a single edge.
   - The obstruction is about the **path** of insertions, not about any single step.
4. **The four smallest trees that cannot be built by insertion alone (n = 12).** Edge lists are graceful labellings; "fork" means two leaves.
   - Two branch vertices 2 apart, one with legs 4 and 3, the other a fork: `3-4 3-5 5-8 2-6 2-7 1-7 1-8 1-9 0-9 0-10 0-11`
   - Two branch vertices 5 apart, one with legs 2 and 2, the other a fork: `4-5 5-7 3-6 3-7 2-7 2-8 1-8 1-9 0-9 0-10 0-11`
   - The spider with legs 5, 3, 3: `5-6 2-4 7-10 3-7 6-11 2-8 1-8 1-9 0-9 0-10 0-11`
   - Two branch vertices 3 apart, each with legs 2 and 2: `3-4 6-8 7-10 2-6 3-8 5-11 1-8 1-9 0-9 0-10 0-11`
   
   None is a caterpillar. They have long diameter (7–8), one or two branch vertices, and 3–4 leaves. At n = 13 the spiders among them are legs (4,2,2,2,2), (5,3,3,1), (5,4,3), (6,3,3) and (8,2,2). At n = 14 they include (6,4,3), (6,3,3,1) and (5,4,3,1).
5. **Insertion plus jumps.** I also measured one step of "insert a leaf, then jump" starting only from buildable placements. For each pair (T, S) with S not buildable, the search starts from every buildable placement on n vertices that has a removable leaf whose removal has shape T. It then searches over single jumps, through tree placements of any shape, until it reaches shape S.

   | n | pairs into non-buildable S | 1 jump | 2 jumps | 3 jumps | 4 jumps | no start (T not buildable) |
   |---|---|---|---|---|---|---|
   | 12 | 8 | 4 | 4 | 0 | 0 | 0 |
   | 13 | 27 | 11 | 7 | 0 | 1 | 8 |
   | 14 | 106 | 36 | 23 | 10 | 0 | 37 |

   - Best over T for each non-buildable S:
     - n = 12: 1 jump for 3 trees, 2 jumps for 1.
     - n = 13: 1 jump for 9, 2 jumps for 2.
     - n = 14: 1 jump for 26, 2 for 8, 3 for 1, and **no buildable T at all for 2 trees**.
   - Those two trees on 14 vertices have every one-leaf deletion non-buildable:
     - legs 5 and 4 at one branch vertex, with a fork 2 away;
     - a leg of 5 at a middle vertex, with a fork 2 away on each side.
   - The 4-jump case at n = 13 is the spider (3,2,2,2,2) → (4,2,2,2,2). The same S is reached in 1 jump from a different T.
   - **Dead end:** a rule of the form "every tree has a leaf whose deletion is buildable" fails at 14 vertices.

**Counts per n** (all *Observation*; every tree placement enumerated)

| n | tree placements | trees S | (T,S) pairs | pairs needing 0 jumps | S with no removable-leaf placement | placements with a removable leaf | buildable placements | trees with no buildable placement | time |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 23,576 | 106 | 286 | 286 | 0 | 16,018 | 2,148 | 0 | 0.2 s |
| 11 | 155,632 | 235 | 719 | 719 | 0 | 96,840 | 6,826 | 0 | 0.7 s |
| 12 | 1,112,032 | 551 | 1,842 | 1,842 | 0 | 643,422 | 21,580 | 4 | 5 s |
| 13 | 8,733,628 | 1,301 | 4,766 | 4,766 | 0 | 4,612,636 | 69,270 | 11 | 42 s |
| 14 | 73,547,332 | 3,159 | 12,486 | 12,486 | 0 | 35,819,154 | 221,404 | 37 | 357 s |

- **Feasibility:** n = 13 was easy, so I went on to n = 14. Pruning with union-find (union-find: a structure that tracks which labels are already connected) during enumeration keeps it fast. At n = 14 memory was about 2.2 GB of resident memory, read from `ps` mid-run. I did not try n = 15.
- **Checks:** at n = 5…9 the code reproduces the known counts: placements 12, 40, 164, 752, 4020; pairs 9, 20, 48, 115 all at 0 jumps (`moves/unitstep.out`); 2910 placements with a removable leaf at n = 9 (4020 − 1110 stuck); 694 buildable placements at n = 9 (JUMP.md §2).

**Expected before the runs, against the result** (written first in `EXPECTED.txt`)
- I expected some pairs to need jumps at n = 12, and 1–3 trees with no removable-leaf placement. **Wrong:** none at any n ≤ 14. The repo's "fails at 12" turned out to be about building from a single edge, with 4 such trees.
- I guessed those trees would be long-diameter and spider- or caterpillar-like. **Partly right:** long diameter and few branch vertices, but no caterpillars.
- I expected failing cases to need mostly 1 jump and never be unreachable. In the buildable-start version, the most needed per tree was 1–3 jumps. Some pairs have no buildable start at all, and at n = 14 two trees have no buildable T.
- I expected n = 13 to be feasible. **Right**, and n = 14 was too.

**Dead ends**
- The jump search of item 3 never ran: no pair failed, so there was nothing to search.
- "Some leaf deletion of S is buildable" fails at n = 14 (2 trees). So a building scheme that uses jumps only at the last step does not reach every tree.

**Next step (not done):** let jumps happen at earlier sizes. Start each size from every placement reached by insertions plus at most k jumps, rather than only the buildable ones, and measure the least k that reaches every tree up to n = 14.

**Commands to reproduce**
```sh
cd src/attack2/explore/unitstep
./run.sh        # g++ -O2 -march=native -o unitstep unitstep.cpp; ./unitstep n u<n> for n = 9..14; describe.py on the non-buildable trees
# or one size at a time:
g++ -O2 -march=native -o unitstep unitstep.cpp && ./unitstep 13 u13
python3 describe.py u13_unbuildable.txt sk      # needs networkx
```

**Files** in `/home/user/graceful/src/attack2/explore/unitstep/`
- `unitstep.cpp` (the enumeration and searches), `describe.py`, `run.sh`, `EXPECTED.txt`
- `u<n>_summary.txt` for n = 9…14
- `u<n>_unbuildable.txt`: the trees with edge lists, and every pair with its jump count and number of starting placements
- `u<n>_unbuildable_described.txt` for n = 12…14
- `u<n>_shapes.txt`: per tree, placements / with a removable leaf / buildable, plus one edge list
- `u<n>_fail.txt` and `u<n>_nofree.txt` are empty, because nothing failed
- `u<n>.log`: run logs

Nothing is committed. The compiled `unitstep` binary is in the directory and should not be committed.
