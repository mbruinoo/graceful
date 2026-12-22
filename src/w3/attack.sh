#!/bin/sh
# attack.sh NAME inner|leaf|all SEC EXACTSEC < TREES : finder on every y, then exact on what is left.  Writes out/NAME.{y,r,x}; prints totals and the non-YES
python3 yall.py $2 | sort -u > out/$1.y; ./out/w3beam $3 < out/$1.y > out/$1.r; python3 chk.py -o < out/$1.r > out/$1.o; python3 yex.py $4 < out/$1.o > out/$1.x
awk '{print $3}' out/$1.x | sort | uniq -c
