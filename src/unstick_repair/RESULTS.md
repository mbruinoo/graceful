# Second move for stuck seeds: re-line moves between peels (unstick.cpp, slide.py)
Lines = bracket sets on slots 0..m-1 (distinct lengths, tree); all of them enumerated (m=12: 1,112,032; m=13: 8,733,628; tree counts 1,1,2,3,6,11,23,47,106,235,551,1301 reproduced).
M-moves allowed at every size between peels; "reducible" = reaches one edge by peels and M-moves. Closure by union-find over all lines of each size.
Build/run: g++ -O2 -o unstick unstick.cpp; ./unstick 13 msfhb v   (letters: m mirror, s swap, f flip of block length>=3, F flip incl. adjacent swap, h shift = move one dot, b exchange of two adjacent blocks)
Trees with no reducible line (true failures), all trees on m dots:
| M | m=12 | m=13 |
| none | 4 | 11 |
| mirror | 4 | 11 |
| swap | 2 | 7 |
| flip | 2 | 8 |
| shift | 0 | 1 |
| block exchange | 0 | 0 |
| all five | 0 | 0 |
Status: Observation for m <= 13 (exhaustive). Nothing is claimed for larger m.
(e) slide.py: bracket slide (one bracket mirrored about one endpoint, same length) of stuck lines to reducible lines of another tree, m<=10.
