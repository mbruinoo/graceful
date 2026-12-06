# Referee DD: explore/deal23/REPORT.md (see the hand-back message for the full text)
Own code, written from README and the statements: chk.py (tree + growth checker), bases.py (bases, seams, shifts),
deal.py/rows.py (Lemma 21.2 insertion, rows, Thm F, G), thmM.py (Lemma Z, Thm M), a3.py (cores, Lemma 22.17),
jumpenum.cpp (all jump multisets, D<=12), reach.cpp (exact reach), t_*.py (tests).
Rebuild: g++ -O2 -o jumpenum jumpenum.cpp; for d in 1..12: ./jumpenum $d > je_$d.txt; g++ -O2 -o reach reach.cpp.
Findings: no wrong statement; three wording/gap items (Prop 4 at J=4; Table-3 sentence false at J=7; Thm A3 J=7 "all" row not exhibited).
