# Dead ideas: dropped on one exception, or because failures grew? (audit, 30 Dec 2026)

**Followed up (helm, 30 Dec):** the lead picked from this list is rows A8 and B4, the two-skip rule and three runs (README §11), passed to the rulebook session. No second pass over the table.

**Read with care (deputy).** Collected by a small model from the text only, not re-checked line by line. "One exception only" means the text **records** one smallest counterexample, not that
only one exists. The rows also include side lemmas, referee gaps and wording claims, not only ideas for a proof, so 69 overstates the number of ideas dropped on one exception. Sort that group by hand before acting on it.

Of the 126 abandoned ideas in the table, for 69 the text records only a single counterexample, 26 failed only a few times without growing, 28 failed more often at larger sizes, and 3 were repaired. The first group is the one to check first: each of its rows names a command that would count further failures, or says "no program".

Verdict key: **one exception only, never looked further** (one smallest counterexample recorded, nothing more); **few and not growing** (a handful, not rising with size); **growing** (counts or families rise with size); **repaired** (the statement was patched and the patch stands). Rows marked "flagged" are the least certain; see the last section.

| # | Idea (plain words) | First failure (nodes) | Failures by size (as recorded) | Verdict | Source | Command (group 1 only) |
|---|---|---|---|---|---|---|
| A1 | Kotzig-type statement restricted to α-labellings, sides of 4 and 4 nodes | 8 | not recorded (52 labellings split into components 48, 2, 2) | one exception only, never looked further | README.md:176; tools/meet/FINDINGS.md:210 (row 200) | no program |
| A2 | Every node of degree 4 or more is an anchor | 24 | one tree (the 24-node tree in the text) | one exception only, never looked further | README.md:374-379; README.md:2692 | `cd src && g++ -O2 -o anchors anchors.cpp && python3 gentrees.py 24 \| ./anchors 24` (script from README §7; the CLAUDE.md example stops at 12, and 24 is a very large run) |
| A3 | One-gap move works with some k for every labelling and node | not stated (m = 4 in the text) | not recorded | one exception only, never looked further | README.md:1615-1620 | `src/attack2/explore/cutrule/` (directory named; no run line recorded) |
| A4 | The charge identity is enough for one chair | not stated (one chair, m = 2, a = 3) | not recorded | one exception only, never looked further | README.md:2068-2072 | no program |
| A5 | Every (m, k) with k ≥ 2m+1 has a top block | not stated (m = 0, k = 2) | one (m = 0, k = 2) | one exception only, never looked further | README.md:2405-2409 | no program |
| A6 | Mixed-parity block bound, k ≥ 2m+1 | not stated (m = 3, k = 6 smallest) | not recorded | one exception only, never looked further | README.md:2454-2459 | no program |
| A7 | A pair transfer keeps buildability | not stated (m = 7 example) | not recorded | one exception only, never looked further | README.md:2576-2578 | no program |
| A8 | Two-skip rule: at most two skipped cells wait to be filled | 22 | exactly one of 5,623,756 trees on 22 nodes | one exception only, never looked further | README.md:665-673 | `cd src && g++ -O2 -o skipmin skipmin.cpp && ./skipmin 14 1` (CLAUDE.md "Commands" example; it stops at 14, the 22-node count is not a command in the text) |
| A9 | At most 6 nodes in the core as a carried class | 14 | one tree at 14 (its seed has 7 nodes) | one exception only, never looked further | README.md:1806-1811 | no program |
| A10 | Anchors of two trees, joined by an edge, give an anchor | 6 | not recorded | one exception only, never looked further | README.md:2846-2849 | no program |
| A11 | Every leaf can be the one hung by the length-1 bracket | 6 (S(2,2,1)) | not recorded | one exception only, never looked further | README.md:2921-2922 | no program |
| A12 | Mirror-symmetric combs are universal | 7 (hub sizes 1,1) | not recorded | one exception only, never looked further | README.md:2948-2949 | no program |
| A13 | Complement, transplant and mirror windows reach every tree on n ≤ 12 | 10 | one at 10 (105 of 106) | one exception only, never looked further | README.md:2962-2964 | no program |
| A14 | Cells 1..2K hold the hubs and one leaf each | not stated ((J, B, M) = (2, 2, 2)) | not recorded | one exception only, never looked further | README.md:3728-3731 | no program |
| A15 | Lemma 21.11 alone proves the Conjecture | 15 elements | not recorded | one exception only, never looked further | README.md:4000-4003 | no program |
| A16 | A gap of 3 in jump multisets | 8 entries | not recorded | one exception only, never looked further | README.md:4012-4015 | no program |
| A17 | Second sentence of (f) | J = 5 | not recorded | one exception only, never looked further | README.md:4608-4610 | no program |
| A18 | A claim said to be wrong as written (sizes 3, 3, 2, 2, 2) | J = 5 | not recorded | one exception only, never looked further | README.md:4799 | no program |
| A19 | Inserting a block cannot raise q | not stated (F(2,2) to F(2,3)) | not recorded | one exception only, never looked further | README.md:4906-4909 | no program |
| A20 | Gaps all 1, or all in {1, 2}, have a solution | J = 10 | one value | one exception only, never looked further | README.md:4969-4971 | no program (solver run; not named) |
| A21 | Some node starts a two-ended build (degree 3 or more) | 36 (spider S(1,3,31)) | not recorded; not checked over all trees | one exception only, never looked further | README.md:5819-5822 | no program |
| A22 | Trading words alone at R = λ/2 | λ = 8, R = 4 | not recorded | one exception only, never looked further | README.md:6047-6048 | no program |
| A23 | "Tips last" order | 9 | not recorded | one exception only, never looked further | README.md:6117-6119; tools/meet/FINDINGS.md:168 | no program |
| A24 | Asking for both is the same as a line of T where y and z each come off alone | 8 (smallest whole row: 11) | not recorded | one exception only, never looked further | README.md:6155-6157 | no program |
| A25 | R* plus a throat (old word) | 6 | not recorded | one exception only, never looked further | README.md:6174-6176; tools/meet/FINDINGS.md:170 | no program |
| A26 | One line ready at every inner node | 7 | not recorded | one exception only, never looked further | README.md:6174-6176 | no program |
| A27 | A ready line from which any other leaf comes off alone | 11 | not recorded | one exception only, never looked further | README.md:6174-6176; tools/meet/FINDINGS.md:170 | no program |
| A28 | A branch with no slot can be reached by gluing | 9 | not recorded | one exception only, never looked further | README.md:6219-6221 | no program |
| A29 | A gap for a spine of one node | 7 | not recorded | one exception only, never looked further | README.md:6262-6264 | no program |
| A30 | Every node can be at distance 0 or 1 from an end (two stars of 9 and 3 leaves) | 15 | not recorded | one exception only, never looked further | README.md:7086-7088; tools/meet/FINDINGS.md:333 (row 323) | no program |
| A31 | Every edge can be the longest in a graceful labelling | 4 (path) | not recorded | one exception only, never looked further | notes/walls_dimensions_26dec.md:116 | no program |
| A32 | Every edge can be the shortest | 4 (path) | not recorded | one exception only, never looked further | notes/walls_dimensions_26dec.md:117 | no program |
| A33 | Every leaf edge can be the longest | 7 | not recorded | one exception only, never looked further | notes/walls_dimensions_26dec.md:118 | no program |
| A34 | Every leaf edge can be the shortest | 6 | not recorded | one exception only, never looked further | notes/walls_dimensions_26dec.md:119 | no program |
| A35 | Two levels: every leaf comes off alone | 7 (spider with three legs of 2) | not recorded | one exception only, never looked further | notes/walls_dimensions_26dec.md:124 | no program |
| A36 | Near-end candidate (a): v within 3 of an end (step) | 9 (spider with four legs of 2) | not recorded | one exception only, never looked further | notes/near_end_28dec.md:56 | no program |
| A37 | Near-end candidate (c): farthest leaf within 3 of the other end | 8 | not recorded | one exception only, never looked further | notes/near_end_28dec.md:58 | no program |
| A38 | Near-end candidate (e): α trees, v within 3 of an end or the gap | 11 | not recorded | one exception only, never looked further | notes/near_end_28dec.md:60 | no program |
| A39 | Near-end candidate (f): v's largest branch on at most two blocks | 12 | not recorded | one exception only, never looked further | notes/near_end_28dec.md:61 | no program |
| A40 | Star slicing: every order of cuts works | 11 (1 tree of 235) | one tree at 11 | one exception only, never looked further | notes/star_cutting_board.md:18 | no program |
| A41 | Star slicing: always cut the most leaves, the fewest, or the joint of least degree | 11 / 14 / 14 | not recorded | one exception only, never looked further | notes/star_cutting_board.md:19 | no program |
| A42 | Star slicing with +1: some order works | 16 (1 tree of 19,320) | one tree at 16 | one exception only, never looked further | notes/star_cutting_board.md:21 | no program |
| A43 | Star states: numbers left in one block | 7 (legs 2, 2, 2) | not recorded | one exception only, never looked further | notes/star_cutting_board.md:54 | `./state N1 7` (named in the row) |
| A44 | Star states: two blocks | 10 (legs 3, 3, 3) | not recorded | one exception only, never looked further | notes/star_cutting_board.md:55 | `./state N2 10` (named in the row) |
| A45 | Star states: three blocks, at most K waiting joints, lengths touch an end | 9 (K = 1), 12 (K = 2), 15 (K = 3) | one each | one exception only, never looked further | notes/star_cutting_board.md:57 | `./state N3EK3 15` (named in the row) |
| A46 | Star states: three blocks, waiting numbers in one block | 11 (legs 2, 2, 2, 2, 2) | not recorded | one exception only, never looked further | notes/star_cutting_board.md:58 | `./state N3EW1 11` (named in the row) |
| A47 | Star states: S+ with three blocks, lengths touching an end | 12 | not recorded | one exception only, never looked further | notes/star_cutting_board.md:61 | `./state N3EP 12` (named in the row) |
| A48 | Spider rules table: one block per insert; two runs per insert; zigzag and spiral walks; similar rules (7 in all, each at its smallest) | per rule, e.g. 13 for "two runs per insert" | one each | one exception only, never looked further | notes/spider_legs.md:28-34 | no program |
| A49 | Three levels: one labelling of each tree serves every node | 6 | not recorded (one tree with 8 labellings) | one exception only, never looked further | notes/three_levels_27dec.md:52 | no program |
| A50 | Hub wall: the most-connected neighbour can take the far wall | 4 (path) | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:15 (row 5) | `python3 src/hubwall.py 11` |
| A51 | Degree-3 candidate for peel gaps | 11 | one example (parent array given) | one exception only, never looked further | tools/meet/FINDINGS.md:41 (row 31) | no run line; scripts named: `src/peelgap/alpha.py`, `src/peelgap/surv.cpp`, `src/peelgap/gen.py` |
| A52 | Universal form of the two-move repair | not stated (m = 5) | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:66 (row 56) | no program |
| A53 | Five brackets in the staircase rule | 7 (spider S(2,2,2)) | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:67 (row 57) | no program |
| A54 | Candidate N-pair rules (ends of a longest path; at most one or two N moves; distance 6 or more) | 15 to 29, one each | one each | one exception only, never looked further | tools/meet/FINDINGS.md:70 (row 60) | no program (`src/pairrule/WRITEUP.md`; no run line) |
| A55 | Conjecture C5: every position of v on a long path has a short cycle-free line | 148 (path) | one family | one exception only, never looked further | tools/meet/FINDINGS.md:115 (row 105) | no program |
| A56 | Slots conjecture (balance rule), "from 19 nodes on" | 19 | one exceptional tree at 19 (besides the tails) | one exception only, never looked further (flagged) | tools/meet/FINDINGS.md:193 (row 183) | no program |
| A57 | Fourteen downhill orders for the re-hang route | 8 (each order) | each killed once at 8 | one exception only, never looked further | tools/meet/FINDINGS.md:209 (row 199); tools/meet/FINDINGS.md:210 (row 200) | no program (`src/rehang`) |
| A58 | The root must stand in the middle of its side | 7 | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:227 (row 217) | no program |
| A59 | Cattell's Theorem 3 as printed (P5, centre, label 2) | 5 (P5) | one | one exception only, never looked further | tools/meet/FINDINGS.md:239 (row 229) | no program |
| A60 | Parameter q ≥ 3 in place of 4 (Tail Lemma) | 17 | one (complete search) | one exception only, never looked further | tools/meet/FINDINGS.md:274 (row 264) | no program |
| A61 | The rest is graceful by itself at every slice | 7 (three legs of 2) | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:458 (row 448) | no program |
| A62 | Star slicing: "length 1 stays" | 16 | one tree at 16 | one exception only, never looked further | tools/meet/FINDINGS.md:458 (row 448); tools/meet/FINDINGS.md:474 (row 464) | no program |
| A63 | Rulebook S+ with length 1 kept | 12 | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:470 (row 460) | no program |
| A64 | Reader B, the gap as written | 5 (middle of a bare path) | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:171 (row 161) | no program |
| A65 | Layer peels: every tree, S of 6 dots | 6 | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:91 (row 81) | no program |
| A66 | "Nothing is lost" (gap statement) | 7 (8 for the pair form) | not recorded | one exception only, never looked further | tools/meet/FINDINGS.md:88 (row 78) | no program |
| A67 | Four lengthening rules for spider deals (lengthen one leg; lengthen every leg; add a leg of 2; add two legs of 2) | per rule, listed in the file | listed in the file | one exception only, never looked further (flagged) | README.md:2553-2558 | no program (smallest failures listed in `src/rules/induct/PROOF.txt`) |
| A68 | Debt of a spider with k legs of 2 equals ⌊k/3⌋ | 37 (k = 18) | one (k = 18) | one exception only, never looked further | README.md:5266-5272 | no program (`src/attack2/explore/spiderdebt/sd.cpp` is named; no run line) |
| A69 | Debt intervals nest; needing debt 2 is inherited when a leaf is added | 7; 11 | one each | one exception only, never looked further | README.md:5282-5284 | no program |
| B1 | Label 1 on a leaf in some growth placement | 10 | 1 at 10, 1 at 12, 1 more at 15 | few and not growing | README.md:369-372 | - |
| B2 | Single inserts inside three levels serve every node | 8 | four trees at 12 have no such labelling | few and not growing | notes/three_levels_27dec.md:53 | - |
| B3 | One wrong leaf is enough (three-level labellings) | 15 (branches 7, 3, 1) | two wrong nodes needed at 19 (9, 5, 1) | few and not growing | notes/three_levels_27dec.md:17; tools/meet/FINDINGS.md:346 (row 336) | - |
| B4 | Conjecture L: no more than two conveyor runs | 18 | 1 at 18, 0 at 19, 1 at 20 needing three runs or more | few and not growing | README.md:1864-1873 | - |
| B5 | Chain form: one single insert as last move | 13 | one tree at each of 13 to 16 | few and not growing | tools/meet/FINDINGS.md:71 (row 61) | - |
| B6 | L move plus a pendant 2-path builds thin trees | 30 | 2 of 16 thin trees impossible | few and not growing | README.md:2629-2631 | - |
| B7 | Every tree shape is drawn by a placement with no legal left slide | 4 | one shape missing at each of 4, 6, 8, 12 | few and not growing | README.md:2662-2664 | - |
| B8 | Two values of J with no solution (puzzle of the consecutive pair) | 8 | 2 values (J = 8, 9) | few and not growing | README.md:4956-4958 | - |
| B9 | Solver puzzle with J ≡ 2, 3 (mod 4) | 7 | 3 values (J = 7, 10, 11) | few and not growing | README.md:4979-4981 | - |
| B10 | Shape with J = 7, 11 | 7 | 2 values | few and not growing | README.md:5076-5078 | - |
| B11 | Debt ≤ 2 for every tree | 19 (9 legs of length 2) | the only such tree at 19 | few and not growing (flagged) | README.md:5259-5262 | - |
| B12 | Parameter q ≥ 3 in the tail lemma | 17 | seven trees, the smallest at 17 | few and not growing | README.md:6404-6406 | - |
| B13 | Degree-order route as a general reason for a tree's failure | 12 | 3 of 4 trees at 12 | few and not growing | tools/meet/FINDINGS.md:58 (row 48) | - |
| B14 | Double-star family: a node with the centres of two stars | 13 | 8 of 364 in the family; none in random trees at 20 and 30 | few and not growing | tools/meet/FINDINGS.md:38 (row 28) | - |
| B15 | Star three blocks, lengths touching an end | 16 | 2 trees at 16 | few and not growing | notes/star_cutting_board.md:56 | - |
| B16 | Shape X, B, M2, (M3), Y in case (b) | 1,500 (pairs) | 18 of 84 at 1,500 nodes, 5 of 84 at 3,000 | few and not growing | tools/meet/FINDINGS.md:272 (row 262) | - |
| B17 | Rule M for class A chains | 29 (S(4,12,12)) | six spiders listed | few and not growing (flagged) | tools/meet/FINDINGS.md:89 (row 79) | - |
| B18 | Universal line with two or three spares | 17 (two spares); 18 (three) | 17, 18, 21, 22 at the sizes listed | few and not growing (flagged) | tools/meet/FINDINGS.md:87 (row 77) | - |
| B19 | Layer peels: a universal line restricts to every tree | 9 (F(2; 1, 2)) | 84 and 161 of 12,485 rooted trees at 15 nodes | few and not growing (flagged) | tools/meet/FINDINGS.md:91 (row 81) | - |
| B20 | Every order of the 22 candidates | 11 | 38 of 77,252 labellings at 11 | few and not growing (flagged) | tools/meet/FINDINGS.md:217 (row 207) | - |
| B21 | Cahit 2002 Theorem 2 (one odd, one even spine) | 10 (t(4,3)) | 42 of 231 cases up to 46 nodes | few and not growing (flagged; no trend recorded) | tools/meet/FINDINGS.md:252 (row 242) | - |
| B22 | At most three edges per node: the line stays connected | 9 | disconnected at 9 (2156, 1, 1), also at 11 and 12 | few and not growing | tools/meet/FINDINGS.md:212 (row 202) | - |
| B23 | Length 2 (or 3) for the new bracket in the nested family | not stated | length 2 fails for 4 of 35 members; length 3 for one | few and not growing | README.md:1998-2001 | - |
| B24 | Near-end candidate (g): v on 0 and x next to the gap | 6 | 2.13% unreached at 15 | few and not growing (flagged) | notes/near_end_28dec.md:62 | - |
| B25 | Tighter vocabularies for the spider statement | 10 (S(3,3,3)) | smallest counterexamples at 10, 14, 18 | few and not growing | README.md:3005-3008 | - |
| B26 | Root of a branch with at most three edges per node reaches every slot | 19 | one exceptional tree at 19 found by two referees; 20 and 21 sampled | few and not growing (flagged) | README.md:6329-6331 | - |
| G1 | Unused labels in one interval (a, b) throughout | 9 | misses a spider at 9; 9% missed at 15; growth rate in data | growing | README.md:344-352 | - |
| G2 | Conjecture S: every spider has a centre-anchored deal | 48 ((44, 2, 1)) | one at 48, then 20 values of L ≤ 490 for (L, 2, 1) and (L, 2, 2) at 99, 159, 324 | growing | README.md:845-860 | - |
| G3 | Spiders with three legs: (L, 3, 1) and (L, 2, 2) | 99 ((L, 2, 2)); 727 ((L, 3, 1)) | (L, 2, 2) fails at 99, 159, 324, 549, 744, 879 | growing | README.md:942-950 | - |
| G4 | Deal level by level | 8 | 3 of 11 at 8; 129 of 288 at 18 | growing | README.md:1041 | - |
| G5 | Deal: first number of every leg first | 8 | 3 of 11 at 8; 26 of 480 at 20 | growing | README.md:1042 | - |
| G6 | Conjecture TB: a top block for every leg set | 36 (N) | one at m = 1; families for every m and every k ≥ 2m+2 | growing | README.md:1311-1334 | - |
| G7 | Trees with no buildable placement lie in a classical family | 12 | 3, 5, 32, 104, 337 at 12 to 16 | growing | README.md:1961-1964 | - |
| G8 | D move alone builds every tree from one edge | 40 (S(6, 13, 20)) | 1 at 40; ten more at 50; one at 100 | growing | README.md:2599-2602 | - |
| G9 | L and D moves from one edge build every tree | 52 (S(5, 20, 26)) | among 138 three-leg spiders: 65 need 1 to 2 L steps, 49 need 3 to 4, 19 need 5 to 8, 5 none found within 8 | growing | README.md:2607-2610; README.md:2622-2623 | - |
| G10 | Gap induction with a bounded step size | not stated (three-leg spiders) | step 1, 2, 3, 2, 2, 5, 3, 6, 6 for legs 1 to 9; no bound for K ≤ 5 | growing | README.md:2681-2692 | - |
| G11 | Bounded distance from a caterpillar | grows with n (spider with legs of 2 needs (n − 5)/2 moves) | one tree at 14 for a related rule | growing | tools/meet/FINDINGS.md:220 (row 210) | - |
| G12 | Corner-sum one-cut induction | 80 | 3.7% with no cut at 80 and at 130 nodes; more as n grows in the worst family | growing | tools/meet/FINDINGS.md:269 (row 259) | - |
| G13 | Two-ended statement A′: three or more bare spine nodes in a row | run length about a fifth of the tree | fails once a run is a fifth of the tree | growing | tools/meet/FINDINGS.md:289 (row 279) | - |
| G14 | Band repair variants and greedy scores | 12 (band at top) | band bottom at 15; up, bottom, width 1 at 14; random 4 of 20 at 30, 1 of 20 at 50, 0 of 10 at 100 | growing | tools/meet/FINDINGS.md:68 (row 58) | - |
| G15 | Every tree gap-buildable from one edge | 12 | 4 of 551 at 12; 11 at 13 (also the "no extra move" count) | growing | tools/meet/FINDINGS.md:43 (row 33); tools/meet/FINDINGS.md:45 (row 35) | - |
| G16 | Greedy build policies | 6 or 7 | best policy 770 of 985 trees on 3 to 12; 2 of 100 random trees at 30 to 50 | growing | tools/meet/FINDINGS.md:50 (row 40) | - |
| G17 | Fixed vertex orders with exact gap search | 15 | 2 of 7,741 at 15; 30 of 30 random at 20 | growing | tools/meet/FINDINGS.md:51 (row 41) | - |
| G18 | Line-aware two-step lookahead (search-free rule) | 30 to 50 (fails as search-free) | 1,284 / 80 / 32 built without repair at 13 / hard family / random | growing (flagged) | tools/meet/FINDINGS.md:52 (row 42) | - |
| G19 | Strict par-universal with two spares | 12 | 1, 2, 3, 7 rooted trees at 12, 13, 14, 15 | growing | tools/meet/FINDINGS.md:90 (row 80) | - |
| G20 | Star with a leaf-line: a line serves every leaf | 4 (star on 4 nodes serves 3 of 4 dots) | failing trees 0, 1, 2, 4, 9, 21 at 3 to 8 (derived from the row's counts) | growing | tools/meet/FINDINGS.md:32 (row 22) | - |
| G21 | Longest-first build with sorted lengths | 10 | misses 0 to 9, then 2, 6, 21, 53 at 10 to 13 | growing | tools/meet/FINDINGS.md:470 (row 460); notes/star_cutting_board.md:23 | - |
| G22 | Balance decides two-node requests (root on place t, node at the outer end) | not stated | infinite families that fail at every size | growing | tools/meet/FINDINGS.md:206 (row 196); tools/meet/FINDINGS.md:208 (row 198) | - |
| G23 | Converse of Dumas's reduction at a degree-2 vertex | 8 | 1, 1, 3, 3, 4, 5 at 8 to 13 | growing | notes/reusable_lemmas.md:59 | - |
| G24 | Star slicing with +1: some order works | 12 | fails at 12; four trees at 13 | growing | notes/star_cutting_board.md:23 | - |
| G25 | Near-end candidate (d): gap with all arcs above it, at most one arc not above | 15 (spider with seven legs of 2) | on spiders with k legs of 2: 1 arc for k = 3 to 6, 2 for k = 7 to 9; "probably not bounded" | growing | notes/near_end_28dec.md:59 | - |
| G26 | Two swaps are enough to repair a game | 6 | 10 of 10 games at 24 and 40 dots need more than 2 | growing (flagged) | tools/meet/FINDINGS.md:18 (row 8) | - |
| G27 | Leaves-only repairs of a game | 16 | 175 of 200 games at 16 dots have none within 12 dots | growing (flagged) | tools/meet/FINDINGS.md:29 (row 19) | - |
| G28 | Least repair bound c for every labelling | 7 | least c = 3, 4, 5, 5, 5, 6, 7 at 7 to 13 nodes | growing (flagged) | tools/meet/FINDINGS.md:217 (row 207) | - |
| D1 | Rosa's parity condition is contained in the balance rule | not stated | not stated (the true statement is the mod 2 form) | repaired | README.md:6350-6352 | - |
| D2 | Every leaf-carrying node of T' can be ready (rule R, with an exception) | 15 | 10 cases with T' ≤ 15 nodes, all with degree 3 at v; R* written with that exception | repaired | README.md:6064-6072 | - |
| D3 | Doubling a leg of 2 in place works for every k ≥ 2 | 6 | counterexample at k = 2; true when the brackets keep their order (the repaired form) | repaired | README.md:6117-6119; tools/meet/FINDINGS.md:171 (row 161, "false as worded") | - |

## Not classified (no counterexample recorded, or a failed method)

These lines say an idea failed, but the text gives no size, no count, or only a failed proof plan, so no verdict word is given:

- README.md:310-313: deleting the last-placed leaf (the naive step).
- README.md:1806-1811: twin insertions alone reach only caterpillars (size not stated).
- README.md:2629-2631: subdividing an edge inside its bracket is never graceful (hand argument, m ≤ 7).
- README.md:1936-1940: dealing the same word to unequal arms; every trial (32 variants, 60 random) failed, with no size trend.
- README.md:6097-6098: "the fifth rule is R* in other words" (a wording claim).
- README.md:6435-6437: an exact-sum demand as the key (a method failure).
- tools/meet/FINDINGS.md:56 (row 46): repair by shifts and swaps leaves failing random trees 5.5 to 6.2 nodes short.
- tools/meet/FINDINGS.md:167 (row 157): a leg of 3 never lowers the ready count (fails at degree 1 and 2; no size).
- tools/meet/FINDINGS.md:201-203 (rows 191, 193): gluing with marks (method fails at 65 to 84 percent).
- tools/meet/FINDINGS.md:255-259 (rows 245, 249): proof plans that fail as proofs.
- tools/meet/FINDINGS.md:277 (row 267): layouts without I, L4 without L2 (no sizes).
- tools/meet/FINDINGS.md:352, 366, 448 (rows 342, 356, 438): method and statement failures without a recorded size.
- tools/meet/FINDINGS.md:40 (row 30): "Fails for the dead ones with the counterexamples stated": the counterexamples are not in the row.
- notes/audit_23dec.md:113: candidates C5, TE and "slots from 19" were killed, with no sizes in the audit line.

## Coverage and uncertainty

- Scope: README.md (every line matched by the Fails grep, including the lines on section 7), tools/meet/FINDINGS.md (every row with Fails, 63 rows, folded into the table or the unclassified list), and the candidate tables in notes/ (near_end_28dec, walls_dimensions_26dec, three_levels_27dec, star_cutting_board, spider_legs, reusable_lemmas). Other notes files matched the grep but were not read line by line.
- Flagged rows are the least certain: A56, A67, B11, B17, B18, B19, B20, B21, B24, B26, G18, G26, G27, G28. For B19 and B20, the counts are at one size; for G26 and G27, the trend is not recorded.
- Group 1 commands: most rows have no program in the text, so "no program" is the honest answer. A2 and A8 use commands from README §7 and CLAUDE.md; they count only up to the sizes those commands reach.
- No computation or search was run; all numbers come from the text quoted at the source lines.

## Added after the audit (30 Dec 2026)

| Idea (plain words) | Reason dropped | Failures by size | Source |
|---|---|---|---|
| Building game, any waiting node in any order: start from the depth-2 note with stems and names and split a description only where it loses | **growth** (closed by the helm) | new splits 1, 4, 32 at 18, 19, 20 nodes, and the kinds change (leaves, child counts, a further level) | notes/star_cutting_board.md, "Refining from the cheaper note"; `src/rulebook/refine.cpp` (`BASE="2 3"`); one program |

The same method from the depth-3 note (new splits 2, 0, 2, 5 at 16 to 19, all stem length) is not covered by this row.
