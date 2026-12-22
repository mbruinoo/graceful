#!/bin/sh
# the tables of WRITEUP.md: the same random trees for both builders (greedy: about a minute, all3: about five)
if [ "$1" = greedy ]; then for n in 30 50 100; do python3 census.py rnd $n 60 12 60 tl=3 > tables/greedy_$n.txt; done; python3 census.py rnd 200 30 12 60 tl=3 > tables/greedy_200.txt; fi
python3 census.py all 14 8 30 all3 > tables/all14_cap8.txt; python3 census.py all 14 12 30 all3 > tables/all14_cap12.txt
for n in 30 50 100; do python3 census.py rnd $n 60 12 150 tl=4 all3 > tables/final_$n.txt; done; python3 census.py rnd 200 30 12 150 tl=4 all3 > tables/final_200.txt
