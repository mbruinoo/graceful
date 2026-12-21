#!/bin/bash
# miss30.sh: decide the undecided 30-dot benchmark trees exactly where memory and time allow (lines per size capped)
while pgrep -f 'formg.sh' > /dev/null; do sleep 5; done
cut -d' ' -f1 out/miss30b.txt | CAPL=12000000 timeout 900 ./fam32 > out/miss30b.res; echo done
