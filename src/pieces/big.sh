# big.sh: section 5 of the write-up; 8 trees a kind at 30 dots, 20 s a tree; 4 trees at 50
for md in c d; do for k in random lobster spider; do python3 layer.py $k 30 8 21 $md > out/L_$k$md.txt; TAIL=14 SW=30 STALE=25 ./bigL 150 20 40 < out/L_$k$md.txt > out/L_$k$md.res; python3 chkL.py out/L_$k$md.txt out/L_$k$md.res; done
python3 layer.py random 50 4 22 $md > out/L_50$md.txt; TAIL=100 SW=60 STALE=1000 ./bigL 150 40 30 < out/L_50$md.txt > out/L_50$md.res; python3 chkL.py out/L_50$md.txt out/L_50$md.res; done
