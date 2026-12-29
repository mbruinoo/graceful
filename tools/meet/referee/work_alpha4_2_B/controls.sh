# the walk must refuse when the table is damaged: without the rows that use letter 3, and without every 20th row
grep -v -E '^(B [0-9]+|T S) [^ ]*3' rows.txt > norows3.txt; wc -l < norows3.txt; ./walk norows3.txt walk | grep -E 'REFUSED|walk:' | sed -n '1,2p;$p'
awk 'NR%20' rows.txt > thin.txt; wc -l < thin.txt; ./walk thin.txt walk | grep -E 'REFUSED|walk:' | sed -n '1,2p;$p'
rm norows3.txt thin.txt
