# more positions and sibling sets for the model: sh gendata.sh scratch
S=$1
for n in 10 11 12 13 14 15 16; do
  (python3 sample.py $n 14000 $S/q$n.pkl && mkdir -p $S/q && cp $S/q$n.pkl $S/q/p$n.pkl && python3 sib.py $S/q $S/sib$n.pkl $n 20000 && S=$S python3 net.py data $S/d$n.pt $S/sib$n.pkl && rm $S/q$n.pkl $S/q/p$n.pkl && echo done $n) &
  [ $n = 13 ] && wait
done
wait
