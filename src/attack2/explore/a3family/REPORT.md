<!-- Helper hand-back, saved verbatim by the coordinator. -->

RESULT. I found explicit A = 3 core data in closed form, except for one remaining piece: a Skolem sequence whose set of left ends is prescribed. A computer search finds that Skolem sequence at every size tried, and I have no closed form for it. Every core was checked by an independent checker built directly from the tree definition.

The construction gives two cores at once: the q=1 all-top core and the q=2 core (one top leaf and one bottom leaf per hub). It works for J ≡ 0 (mod 16). Checked cases:

- J = 32, 48, 64, 80, 96, 112, 128, 144, 160, 192, 224.
- Each J passes for the q=1 core with M = 1..20 and for the q=2 core with M = 2..20.
- Status: Observation, for those eleven values of J only. That a completion exists for every k is a Conjecture.
- The written argument that the formulas give a valid core has not been refereed. It is given below.

1. REDUCTION (argument written, not refereed)

Problem Q, for given J: find p_d, h_d, f_d for d = 1..J with:

- (a) {p_d} ∪ {p_d + d} = [0, 2J−1], i.e. a Skolem sequence;
- (b) {h_d + d} = [2J, 3J−1];
- (c) {p} ∪ {h} ∪ {f} = [0, 3J−1];
- (d) {|h_d − f_d|} = [1, J];
- (e) p_d < h_d.

A solution gives a q=1 all-top core: stem (c1, c2, c3) = (p_d, d, h_d), top leaf f_d, δ_d = J + d. Each hypothesis follows:

- T: the top coordinates are {p, h, f} = [0, 3J−1], so T = 3J.
- B: the bottom coordinates are {d} = [1, J].
- S: the small lengths are {|h − f|} = [1, J], so s = J.
- K: the co-lengths are {p, p + d, h + d} = [0, 3J−1] = [0, K−1], with K = 4J − J.
- P: δ ∈ [J+1, 2J] = [s+1, s+J], and the slots c3 + δ = h + d + J fill [3J, 4J−1] = [T, T+J−1].
- O: c3 > c1 is (e).

For q=2, add the bottom leaf J + d to each stem:

- B: the bottom coordinates become [1, 2J].
- The new co-lengths c3 + J + d = h + d + J fill [3J, 4J−1], so the co-lengths are [0, 4J−1] with K = 5J − J.
- The leaf satisfies J + d > c2 = d.
- T, S and P are unchanged.

Q forces J ≡ 0, 1 (mod 8): (a) needs J ≡ 0, 1 (mod 4), and the sum identity Σp = 3J(J−1)/4 does the rest.

2. EXPLICIT HUBS (argument written, not refereed). Take J = 8k.

- h_d = 20k − 1 + d for 1 ≤ d ≤ 2k. These hubs fill [20k, 22k−1], and h + d runs over the odd numbers in [20k+1, 24k−1].
- h_d = 12k − 2 + d for 2k < d ≤ 6k. These hubs fill [14k−1, 18k−2], and h + d runs over the even numbers in [16k, 24k−2].
- h_d = 4k − 1 + d for 6k < d ≤ 8k. These hubs fill [10k, 12k−1], and h + d runs over the odd numbers in [16k+1, 20k−1].

Together the three blocks tile [16k, 24k−1], which is (b).

(e) holds automatically, because p_d ≤ 2J − 1 − d. In the third block h − (16k − 1 − d) = 2d − 12k > 0. In the second block it is 2d − 4k − 1 > 0. In the first block h ≥ 20k.

3. EXPLICIT LEAVES (k even), written as hub → leaf, with |difference|:

- H1: 22k − 1 − j → 22k + j for j < 2k (the odd differences 1..4k−1).
- H2 top: 18k − 4 − 2j → 18k + 2j (difference 4j + 4), and 18k − 3 − 2j → 18k − 1 + 2j (difference 4j + 2), for j < k. Together these give the even differences 2..4k.
- 15k − 1 → 20k − 1 (5k).
- H3: 10k + j → 6k − 1 − j for j < 2k (the odd differences 4k+1..8k−1).
- 18k − 2 → 10k − 2 (8k).
- The remaining 2k − 2 hubs [14k−1, 16k−3] \ {15k−1} take the remaining even differences [4k+2, 8k−2] \ {5k}. They are mostly paired by reflection, h → 24k − 4 − h, with a few exceptions. There are two versions:
  - (A) design.py: fully explicit, with two hooks: 14.5k − 2 → 7.5k − 6 and 15.5k → 9.5k − 2. The forced left-end set is P(k) = [0, 4k−1] ∪ [6k, 7.5k−7] ∪ [7.5k−5, 8k−2] ∪ {8.5k−4, 9k−3, 10k−1} ∪ [12k, 14k−2]. Validity is checked by code for k = 6..16.
  - (B) py_pair.py: a cleaner left-end set, P_y(k) = [0, 4k−1] ∪ ([6k, 8k−1] \ {13k/2}) ∪ {17k/2, 10k−1} ∪ [12k, 14k−2]. The free leaves are [8k, 10k−3] \ {17k/2} ∪ {13k/2}. The pairing of these 2k − 2 hubs was found by CP-SAT for k = 4..28 (step 4); it has no closed form yet.

4. SKOLEM COMPLETION (by computer only)

The open piece is a Skolem sequence of order 8k on [0, 16k−1] whose set of left ends is exactly P(k) or P_y(k).

For P_y, about half of it is explicit (py_plan.py fixedS):

- (14k − 2 − i, 14k − 2 + i) for i = 1..2k−2 (even differences 2..4k−4);
- (2k − 1 − j, 4k + j) for j < 2k (odd differences 2k+1..6k−1);
- 14k − 2 → 16k − 3;
- 10k − 1 → 16k − 1;
- 17k/2 → 16k − 2.

The rest was found by Boolean CP-SAT.

5. CHECKED RANGES

check_tree.py is independent and shares no code with the searches. It checks hypotheses T, B, S, K, P and O. It then builds the Lemma 22.1 labelling and checks the tree definition directly: the shape S(J, 3, M), labels 0..m each used once, edge lengths 1..m each used once, centre labelled 0, and lengths strictly decreasing along every path away from 0.

- Version A: J = 48, 64, 80, 96, 112, 144, i.e. k = 6, 8, 10, 12, 14, 18. Certificates are in certs_J16.jsonl.
- Version B: J = 32, 64, 96, 128, 160, 192, 224, i.e. k = 4, 8, ..., 28. Certificates (the q=2 core) are in certs_Py.jsonl.
- All pass for q=1 with M = 1..20 and for q=2 with M = 2..20.
- Version A was UNKNOWN within 90 s for k = 16, 20, 22, 24. Version B solved k = 16..28 easily.
- I did not try version B for k ≡ 2 (mod 4).
- Not reached: the target of several hundred J, J ≡ 8 (mod 16), and J ≡ 1 (mod 8). No q=2 family outside the layered form was found.

6. DEAD ENDS (kept)

- Interval hub set: impossible by a sum argument.
- Two-interval P: occurs only at J = 9 and 16 (J = 25 was UNKNOWN).
- Order-preserving insertion recursion (J → J + 8): impossible (sketch argument only).
- The g1 ansatz and uh = 3J − 2d: infeasible (CP-SAT).
- Affine block templates for Q and for the Skolem part: infeasible or timed out.
- Fixing the Skolem piece (4k − 2 − j, 4k + j) together with plan4's leaves: infeasible by a sum argument (at k = 8, block B needs differences summing to 608, but the minimum possible is 697).
- A pure four-block reflection leaf grammar (leafgrammar.py): fails.
- A variant with H1/H3 fixed by reflection: infeasible at k = 3.
- An integer AllDifferent Skolem model stalls where the Boolean exact-cover model solves the same instances in seconds.

7. NEXT STEPS

- Find a closed form for the Skolem completion of P_y(k). The fixed half suggests a Langford/Skolem hook family is plausible.
- Find a closed form for the 2k − 2 free H2 pairings in version B.
- Treat J ≡ 8 (mod 16) and J ≡ 1 (mod 8).

FILES (all in /home/user/graceful/src/attack2/explore/a3family/; no binaries, nothing committed, nothing outside this folder touched)

- check_tree.py: independent checker.
- explore7.py: hubs(J, a).
- plan4.py: fixed leaves.
- design.py: version A.
- build.py with skbool.py: assembles and checks version A.
- py_plan.py and py_pair.py: version B.
- certs_J16.jsonl, certs_Py.jsonl, skolem_k*.json: certificates.
- explore*/plan*/tmplQ*/skrest*/leafgrammar.py and the others: the experiments behind the dead ends.
