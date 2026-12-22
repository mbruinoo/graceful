# reduce the big pools to lines that fill the box, then let z3 look at ALL leaf numbers.  open6.sh a|b
O=src/skel/out; cp $O/w6$1.txt $O/u6$1.txt; $O/dirs 6 < $O/u6$1.txt > $O/ud6$1.txt; GREEDY=1 $O/holes ${TOP:-14} 0 < $O/ud6$1.txt | grep '^use' | cut -c5- > $O/g6$1.txt; wc -l $O/g6$1.txt; python3 src/skel/prove.py $O/g6$1.txt $O/cg6$1.txt 20
