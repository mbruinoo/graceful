#!/bin/bash
# seeds.sh FILE SEC NSEEDS : repeat finder + onestep on what is still "none", with new seeds
f=$1; cp $f $f.todo; tot=$(wc -l < $f)
for s in $(seq 1 $3); do src/w3/out/w3beam $2 $s < $f.todo > $f.r; python3 src/ready/onestep.py -o < $f.r > $f.o; echo "seed $s of $tot: $(head -1 $f.o)"; tail -n +2 $f.o | awk '{print $2}' > $f.todo; [ -s $f.todo ] || break; done; echo "left: $(wc -l < $f.todo)"; head -5 $f.todo
