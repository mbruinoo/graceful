for k in 19 23 27; do TYPES=mir,one timeout 1000 python3 cover.py $k 40 900 > covmir_$k.out; done
