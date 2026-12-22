# the trees that were not reached: other seeds, longer
O=src/skel/out; for n in 30 50; do grep ' no ' $O/c$n.txt | awk '{print $(NF-1)}' > $O/no$n.txt; done; cat $O/no30.txt $O/no50.txt > $O/no.txt; for sd in 21 22; do OMP_NUM_THREADS=1 $O/climb 40 3 $sd < $O/no.txt > $O/cno_$sd.txt & done; wait
