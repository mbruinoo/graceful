# Is the "mod 2 to mod 4" lift known? (literature search, 30 December 2026)

Statement searched: the Conjecture of [`src/gracious/LADDER.md`](../src/gracious/LADDER.md). On a tree with n = 3 (mod 4) nodes, every 2-gracious labelling lifts to a 4-gracious one (same remainders mod 2).

## Result

**Not found**, in this short search: neither the statement, nor the four parity equations or the odd-degree obstruction, nor any result on lifting a k-gracious (or cordial, or equitable) labelling of a tree from mod k to mod 2k.

**Known, nearby** (none of these prescribes the remainders mod 2):

* Every tree is k-gracious for k = 2, 3, 4, 5 (Grannell, Griggs, Holroyd 2001). So every tree has *some* 4-gracious labelling; the conjecture asks for one above *each* 2-gracious one. By our reading notes their method is induction on detached pieces for each k, not a passage from k to 2k.
* Every tree is k-cordial for k = 3, 4, 5 (Hovey), with further k = 6, 7 (Driscoll and others). Cordial labellings count edge sums or unsigned differences, not upper minus lower.
* Younso's doubling preprint lifts graceful labellings from a smaller tree to one on about twice the nodes. It changes the tree size, not the modulus.

## Sources

"Read" means read by this project earlier (its notes), unless said otherwise; this search did not re-open those papers.

| source | what was seen | mark |
|---|---|---|
| Grannell, Griggs, Holroyd, *Modular gracious labellings of trees*, Discrete Math. 231 (2001) 199–219, [doi](https://doi.org/10.1016/S0012-365X(00)00318-6) | k = 2 to 5; no lift in [our notes](papers_read_9_gracious.md) (the paper itself not searched again for one) | read |
| [Younso, hexagon 2612.01814v1](https://hexagonmath.org/2612.01814v1), doubling | halving question; lifting across sizes | read |
| El-Zanati, Kenig, Vanden Eynden, near α-labelings ([notes](papers_read_10_near_alpha.md)); Bell, Cummins, graceful pairings ([notes](papers_read_12_graceful_pairings.md)) | no mod 4 or lifting statement in the notes | read |
| [Public work survey](public_work_survey_26dec.md), `papers_read_*` | searched by keyword (lift, parity, gracious, cordial): no hit on this | notes searched |
| Hovey, *A-cordial graphs*, Discrete Math. 93 (1991) | known only through later papers and search summaries | snippet |
| [Erickson and others, Klein cordial trees](https://arxiv.org/abs/2211.10044) | leaf-extension lemma for groups; no lift from Z_2 to Z_4 seen (passages read earlier) | snippet (this search) |
| [Driscoll, seven-cordial](https://arxiv.org/abs/1909.12351) | Hovey's leaf lemma | snippet (this search) |
| Coles, Huszar, Miller, Szaniszlo, 4-equitable trees ([Valpo](https://scholar.valpo.edu/cgi/viewcontent.cgi?article=1052&context=math_stat_fac_pubs)) | special families, direct construction | snippet |
| [Gallian, DS6](https://www.combinatorics.org/files/Surveys/ds6/ds6v25-2022.pdf) | only as returned by search | snippet |

Web queries: k-gracious / modular gracious with "lift"; follow-ups to Grannell, Griggs, Holroyd; 2-equitable to 4-equitable and cordial mod 2k; Z_4-cordial extension; parity lifting of graceful labellings; Z_k to Z_2k with rho-labellings. They returned nothing on the lift.

**Not done:** no list of the papers citing Grannell, Griggs, Holroyd was obtained; `oro.open.ac.uk` is blocked from this session; Hovey 1991 unread. No outside code was run.
