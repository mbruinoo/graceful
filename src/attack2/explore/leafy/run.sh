#!/bin/sh
# Reproduce every output in this directory (needs g++ and python3 with networkx).
set -e
g++ -O2 -march=native -o grow grow.cpp     && ./grow 17 g > grow.out          # buildable placements and shapes, n <= 17 (~80 s)
g++ -O2 -march=native -o checkc checkc.cpp && ./checkc 3 13 > checkc.out      # lemmas IC END CH AL ST GP RC on every tree placement
python3 check.py 10 > check.out                                               # same lemmas, independent Python code, n <= 10
g++ -O2 -march=native -o ft ft.cpp         && ./ft 15 ft > ft.out             # twin lemma on buildable placements; FT shapes
g++ -O2 -march=native -o recv recv.cpp     && ./recv 13 > recv.out            # who can receive a leaf, by class
g++ -O2 -march=native -o wpath wpath.cpp   && ./wpath 14 > wpath.out          # do the removable-leaf parents lie on a path?
g++ -O2 -march=native -o ends ends.cpp     && ./ends 14 > ends.out            # which vertices sit at label 0 in some buildable placement
g++ -O2 -march=native -o cost cost.cpp     && ./cost 15 c > cost.out          # least number of non-guaranteed insertions per tree
python3 scan2.py 12 17 > scan2.out; python3 scan4.py 12 17 > scan4.out; python3 scan5.py 12 17 > scan5.out
python3 examples.py > examples.out; python3 graft_example.py > graft_example.out
python3 corona.py 8 > corona.out; python3 alr.py 8 > alr.out; python3 alrshape.py 10 > alrshape.out; python3 double.py 9 > double.out
