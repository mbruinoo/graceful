#!/bin/bash
# chain3.sh: the form "some leaf on slot 0" at 30, 50, 100 nodes, four trees of each kind
for n in 30 50 100; do awk 'c[$2]++<4' out/f$n > out/u$n; python3 ul.py out/u$n 2 10 > out/u$n.r 2> out/u$n.log; done
