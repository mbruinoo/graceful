# all certificates of section 6 into the directory $1 (P processes)
D=$1; for r in "880 1000" "1000 1500" "1500 2000" "2000 2200" "2200 2500" "2500 2800" "2800 3100" "3100 3400" "3400 3700" "3700 4000" "4000 0"; do set -- $r; python3 gen.py $1 $2 14000 40 $D/$1.gz; done
