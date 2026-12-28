# bash loop.sh P0 EXITS MAXL ROWS MORE_FILES...  : grow the stuck words one letter at a time, asking blocks.cpp for every missing
# block from P0 to a place in EXITS; new rows are appended to MORE (the last file).  Needs ./stuck and ./blocks built.
p=$1; S=$2; D=$3; shift 3; files="$*"; more="${@: -1}"; W=$(dirname "$more")
for d in $(seq 1 $D); do
  n=$(./stuck $p $S $d 3000000 $W/st_${p}_$S.txt $files | tail -1); echo "$n"
  set -- $n; cnt=${!#}; [ "$cnt" = 0 ] && break
  if [ $d -ge ${FROM:-4} ]; then
    [ $cnt -gt ${MAXASK:-20000} ] && { echo "too many stuck to ask"; break; }
    awk -v S=$S -v p=$p '{for(i=1;i<=length(S);i++){c=substr(S,i,1); print $1, index("0123456789abcde",c)-1, p}}' $W/st_${p}_$S.txt > $W/ask_${p}_$S.txt
    DEMAND=$W/ask_${p}_$S.txt VERD=/dev/null timeout ${TMO:-400} ./blocks 0 0 0 ${LIM:-200000} - 1 >> $more
    n=$(./stuck $p $S $d 3000000 $W/st_${p}_$S.txt $files | tail -1); echo "  after search: $n"
    set -- $n; [ "${!#}" = 0 ] && break
  fi
done
