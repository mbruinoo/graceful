# round2.sh TL : when chain.sh and tail5.sh are done, go on with every skeleton with 5 inner nodes that is not yet settled for all leaf numbers, two at a time; twice
O=src/skel/out; while pgrep -f 'skel/tail5.sh' >/dev/null || pgrep -f 'skel/chain.sh' >/dev/null; do sleep 2; done
for r in 1 2; do cat $O/up5/*.txt | sort -u > $O/up5all.txt; python3 src/skel/prove.py $O/up5all.txt $O/c5d.txt 20 > $O/pr5d; grep -v ' ALL ' $O/pr5d | grep '^[([]' | cut -d' ' -f1 > $O/open5; echo "round $r open: $(tr '\n' ' ' < $O/open5)"; xargs -P 2 -I{} bash src/skel/retry5.sh $1 {} < $O/open5; done
cat $O/up5/*.txt | sort -u > $O/up5all.txt; python3 src/skel/prove.py $O/up5all.txt $O/c5d.txt 20 | grep -v ' ALL '
